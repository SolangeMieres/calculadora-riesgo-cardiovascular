# 🩺 Calculadora de Riesgo Cardiovascular en Python

Una aplicación interactiva desarrollada en Python para estimar el riesgo de enfermedad cardiovascular a 10 años, utilizando una adaptación del modelo de Framingham ajustado por factores de estilo de vida.

## 📖 Acerca del Proyecto
Este proyecto fue desarrollado inicialmente como una aplicación para una presentación académica universitaria. El objetivo principal es demostrar el uso de lógica de programación, validación de datos de entrada y cálculos matemáticos complejos basados en modelos de salud reales.

## ✨ Características Principales
* **Validación de Datos:** Cuenta con un sistema robusto que valida que los inputs del usuario (edad, presión, colesterol, etc.) estén dentro de rangos médicos lógicos y evita errores de tipeo.
* **Cálculo de IMC:** Calcula automáticamente el Índice de Masa Corporal (IMC).
* **Modelo Framingham:** Aplica las fórmulas de supervivencia ajustadas por género.
* **Ajuste por Estilo de Vida:** Modifica la puntuación base según los hábitos del usuario (actividad física, consumo de alcohol, obesidad).
* **Clasificación de Riesgo:** Devuelve un nivel de riesgo claro (Bajo, Intermedio, Intermedio-Alto, Alto).

## 🚀 Cómo ejecutar el proyecto

Podés probar este código de forma local o directamente en tu navegador.

### Opción 1: En tu navegador (Google Colab)
1. Copiá el contenido del archivo `calculadora.py`.
2. Abrí [Google Colab](https://colab.research.google.com/).
3. Creá un nuevo Notebook y pegá el código en una celda.
4. Ejecutá la celda y respondé a las preguntas interactuando con la consola.

### Opción 2: Localmente (Terminal)
Si tenés Python instalado en tu computadora:
1. Cloná este repositorio o descargá el archivo `calculadora.py`.
2. Abrí tu terminal y navegá hasta la carpeta del archivo.
3. Ejecutá el siguiente comando:
   ```bash
   python calculadora.py
