markdown
# Compresor de Archivos PDF y Word (.docx) 🚀

[![Python Version](https://img.shields.io/badge/python-3.x-blue.svg)](https://www.python.org/)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)

Script automatizado en Python diseñado para reducir drásticamente el tamaño de archivos **PDF** y documentos de **Word (`.docx`)**, optimizando las imágenes internas y streams de contenido sin perder la legibilidad del documento.

Para los archivos PDF, utiliza el potente motor de **Ghostscript**, logrando reducciones extremas ideales para enviar documentos pesados por correo electrónico o subirlos a plataformas web con límite de espacio.

## ✨ Características Principales

- **Compresión inteligente** de PDFs usando Ghostscript
- **Optimización de imágenes** en documentos Word
- **Reducción significativa** del tamaño de archivos (hasta 70-90%)
- **Mantiene la calidad** legible para documentos digitales
- **Fácil de usar** desde la línea de comandos
- **Soporte multiplataforma** (Windows, Linux, macOS)

## 📋 Tabla de Contenidos

- [Requisitos Previos](#-requisitos-previos)
- [Instalación](#-instalación)
- [Cómo Usar el Programa](#-cómo-usar-el-programa)
- [Cómo Funciona](#-cómo-funciona-internamente)
- [Ejemplos de Uso](#-ejemplos-de-uso)
- [Solución de Problemas](#-solución-de-problemas)
- [Contribuciones](#-contribuciones)
- [Licencia](#-licencia)

## 🛠️ Requisitos Previos

Antes de ejecutar el script, asegurate de tener instalado lo siguiente en tu sistema:

### 1. Python 3.x
Descargalo desde [python.org](https://www.python.org/downloads/)

### 2. Librerías de Python
Instalalas ejecutando el siguiente comando en tu terminal o PowerShell:
```powershell
pip install pypdf Pillow
3. Ghostscript (Requerido para la compresión avanzada de PDF)
Windows: Descargalo e instalalo desde Ghostscript Downloads

Linux: sudo apt-get install ghostscript (Ubuntu/Debian) o sudo yum install ghostscript (RHEL/CentOS)

macOS: brew install ghostscript (si tienes Homebrew)

Nota: El script está configurado para detectar automáticamente las rutas por defecto de instalación en Windows (64-bit).

📦 Instalación
Clona el repositorio:

bash
git clone https://github.com/tu-usuario/compresor.git
cd compresor
Instala las dependencias:

bash
pip install -r requirements.txt
Verifica la instalación:

bash
python achicador.py --help
🚀 Cómo Usar el Programa
Colocá el archivo pesado que desees achicar dentro de la misma carpeta del script.

Abrí la consola de PowerShell en la ruta de la carpeta.

Ejecutá el script pasando como argumentos el archivo original y el nombre del archivo de salida:

Para compresión de PDFs:
powershell
python achicador.py documento.pdf documento_comprimido.pdf
Para compresión de Documentos Word:
powershell
python achicador.py contrato.docx contrato_comprimido.docx
⚙️ Cómo Funciona Internamente
📄 Para archivos PDF
Invoca a Ghostscript utilizando los parámetros de configuración /ebook

Recalcula las imágenes de alta resolución a ~150 DPI (óptimo para lectura en pantallas digitales)

Elimina metadatos redundantes y optimiza la estructura del documento

Comprime streams de contenido sin pérdida de legibilidad

📝 Para archivos DOCX
Descomprime el archivo como un contenedor ZIP

Localiza las imágenes internas en word/media/

Reduce su calidad de compresión JPEG al 30% (balance ideal entre tamaño y calidad)

Reempaqueta el documento con las imágenes optimizadas

📊 Ejemplos de Uso
Ejemplo 1: Comprimir un PDF pesado
powershell
# Antes: 25 MB
python achicador.py informe_anual.pdf informe_optimizado.pdf
# Después: ~4 MB (reducción del 84%)
Ejemplo 2: Optimizar un documento Word con imágenes
powershell
# Antes: 15 MB
python achicador.py presentacion.docx presentacion_optimizada.docx
# Después: ~2.5 MB (reducción del 83%)
🔧 Solución de Problemas
Error: "Ghostscript no encontrado"
Solución: Verifica que Ghostscript esté instalado y agregado al PATH del sistema

En Windows, asegúrate de instalar la versión de 64-bit

Error: "No se puede leer el archivo"
Solución: Verifica que el archivo no esté abierto en otro programa

Asegúrate de tener permisos de lectura/escritura

El archivo comprimido no se abre
Solución: Prueba con un nivel de compresión diferente

Verifica que el archivo original no esté dañado

🤝 Contribuciones
¡Las contribuciones son bienvenidas! Si deseas mejorar este proyecto:

Fork el repositorio

Crea tu feature branch: git checkout -b feature/nueva-caracteristica

Commit tus cambios: git commit -m "Agrega nueva característica"

Push a la branch: git push origin feature/nueva-caracteristica

Abre un Pull Request

📝 Notas de Git
El repositorio incluye un archivo .gitignore configurado para evitar que tus documentos .pdf o .docx personales de prueba se suban accidentalmente a la nube.

📄 Licencia
Este proyecto está bajo la Licencia MIT - ver el archivo LICENSE para más detalles.

👨‍💻 Autor
Stefano Bourlot - https://github.com/stefanobourlot-collab

🙏 Agradecimientos
Ghostscript por su potente motor de compresión

PyPDF y Pillow por sus excelentes librerías

⭐ ¡No olvides darle una estrella al repositorio si te fue útil! ⭐



