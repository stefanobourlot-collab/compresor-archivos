import sys
import os
import subprocess
import zipfile
import io
from PIL import Image

def comprimir_pdf_con_ghostscript(origen, destino):
    try:
        print("Iniciando compresión avanzada con Ghostscript...")
        
        # Rutas comunes donde se instala Ghostscript en Windows de 64 bits
        # Si instalaste una versión distinta, revisá si el número 'gs10.03.1' cambia.
        gs_posibles_rutas = [
            r"C:\Program Files\gs\gs10.03.1\bin\gswin64c.exe",
            r"C:\Program Files\gs\gs10.03.0\bin\gswin64c.exe",
            r"C:\Program Files\gs\gs10.02.1\bin\gswin64c.exe",
            r"C:\Program Files\gs\gs10.02.0\bin\gswin64c.exe",
        ]
        
        gs_executable = None
        for ruta in gs_posibles_rutas:
            if os.path.exists(ruta):
                gs_executable = ruta
                break
        
        if not gs_executable:
            # Intentamos buscar cualquier versión en la carpeta por si cambió el número
            base_dir = r"C:\Program Files\gs"
            if os.path.exists(base_dir):
                for folder in os.listdir(base_dir):
                    bin_path = os.path.join(base_dir, folder, "bin", "gswin64c.exe")
                    if os.path.exists(bin_path):
                        gs_executable = bin_path
                        break

        if not gs_executable:
            print("Error: No se encontró Ghostscript instalado en C:\\Program Files\\gs\\")
            print("Por favor, instalalo desde https://ghostscript.com/")
            return

        # Parámetros de Ghostscript para compresión óptima de oficina/pantalla (/ebook o /screen)
        # /ebook suele dejarlo en ~150 DPI, ideal para que pese poco pero se lea perfecto.
        args = [
            gs_executable,
            "-sDEVICE=pdfwrite",
            "-dCompatibilityLevel=1.4",
            "-dPDFSETTINGS=/ebook", 
            "-dNOPAUSE",
            "-dQUIET",
            "-dBATCH",
            f"-sOutputFile={destino}",
            origen
        ]
        
        # Ejecutamos el comando
        subprocess.run(args, check=True)
        
        tam_final = os.path.getsize(destino) / (1024 * 1024)
        print(f"--> ¡PDF destruido en tamaño con éxito! Tamaño final: {tam_final:.2f} MB")
        
    except Exception as e:
        print(f"Error al procesar con Ghostscript: {e}")

def comprimir_docx(origen, destino):
    try:
        with zipfile.ZipFile(origen, 'r') as zip_in:
            with zipfile.ZipFile(destino, 'w', zipfile.ZIP_DEFLATED) as zip_out:
                for item in zip_in.infolist():
                    data = zip_in.read(item.filename)
                    if item.filename.startswith('word/media/') and item.filename.lower().endswith(('png', 'jpeg', 'jpg')):
                        try:
                            img = Image.open(io.BytesIO(data))
                            if img.mode in ("RGBA", "P"):
                                img = img.convert("RGB")
                            out_buffer = io.BytesIO()
                            img.save(out_buffer, format='JPEG', quality=30)
                            data = out_buffer.getvalue()
                        except Exception:
                            pass
                    zip_out.writestr(item, data)
        print(f"--> Word achicado con éxito en: {destino}")
    except Exception as e:
        print(f"Error al procesar el Word: {e}")

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Uso correcto: python achicador.py archivo_original.ext archivo_salida.ext")
        sys.exit(1)

    archivo_original = sys.argv[1]
    archivo_salida = sys.argv[2]
    extension = os.path.splitext(archivo_original)[1].lower()

    if not os.path.exists(archivo_original):
        print(f"Error: El archivo '{archivo_original}' no existe.")
        sys.exit(1)

    if extension == '.pdf':
        comprimir_pdf_con_ghostscript(archivo_original, archivo_salida)
    elif extension in ['.docx', '.doc']:
        comprimir_docx(archivo_original, archivo_salida)
    else:
        print("Formato no soportado. Usá un .pdf o un .docx")