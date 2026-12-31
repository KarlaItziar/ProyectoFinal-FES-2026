# 🗜️ ProyectoFinal-FES-2026

> Proyecto final de **Fundamentos de Ingeniería del Software (FES)**: programa de compresión y descompresión de archivos.

## ⬇️ Descarga

[![Descargar aplicación](https://img.shields.io/badge/⬇_Descargar-aplicación_para_Windows-2ea44f?style=for-the-badge)](https://github.com/MiquelPorlan/ProyectoFinal-FES-2026/releases/latest/download/CompresorMKI.zip)

También puedes ver todas las versiones en la página de [Releases](https://github.com/MiquelPorlan/ProyectoFinal-FES-2026/releases).

> ⚠️ **Aviso:** Windows SmartScreen o algunos antivirus pueden marcar el ejecutable como sospechoso. Es un falso positivo habitual en programas empaquetados con PyInstaller. Si lo prefieres, puedes ejecutar el código fuente (ver [Uso](#️-uso)).

## 📖 Descripción

Este proyecto implementa un programa capaz de **comprimir** archivos para reducir su tamaño y **descomprimirlos** recuperando el contenido original.

## ✨ Características

- Compresión de archivos.
- Descompresión de archivos recuperando el original.
- Soporta todo tipo de archivos, lo que puede generar archivos cuyo resultado no disminuya el tamaño del archivo, como al 'comprimir' formatos ya comprimidos como .jpg
- Interfaz grafica
- Archivos de prueba y código de pruebas incluidos para validar el funcionamiento.

## ▶️ Uso
Instala la version mas reciente o ejecuta el programa principal:
```bash
python mainV2.py  
```
Seleccionar el archivo con el que se desea operar y la carpeta de desino donde se guardara el resultado, después selecciona la operación que se quiere ejecutar

## 🧪 Pruebas
Se pueden probar algunas funciones de forma aislada en la carpeta  [`codigo de prueba`](./codigo%20de%20pruebas)

## 📊 Resultados
El resultado final varia según el tipo de archivo que se vaya a comprimir ya que algunos formatos son mas eficientes que otros a la hora de guardar la información, y algunos ya vienen comprimidos.

|      Archivo      | Original | Comprimido | Ratio |
|-------------------|----------|------------|-------|
| archivo_texto.txt |  4.94 MB |  2.69 MB   | 54.45%|
|    Memoria.pdf    |  4.93 MB |  4.92 MB   | 99%   |

## 📚 Fuentes y referencias
Las fuentes consultadas para el desarrollo están recogidas en [`Fuentes projecto final.txt`](./Fuentes%20projecto%20final.txt).
## 👥 Autores
Proyecto desarrollado para la asignatura de Fundamentos de Ingeniería del Software (2026) por:

- [MiquelPorlan](https://github.com/MiquelPorlan)
- [Izan Delgado](https://github.com/Izan2903)
- [Karla Suquia](https://github.com/KarlaItziar)

## ⚠️ Inteligencia Artificial
Este proyecto ha usado inteligencia artificial como herramienta de apoyo en la programación y aprendizaje, mas el código que se ha escrito es el resultado de lo aprendido gracias a ella.
