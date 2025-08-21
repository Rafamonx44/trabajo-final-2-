# Prácticas de Análisis de Señales con DFT

Este repositorio contiene implementaciones en Python para analizar señales discretas utilizando la Transformada de Fourier Discreta (DFT), implementada desde cero.

## Objetivos Generales

- Implementar el algoritmo de la DFT sin depender de librerías de alto nivel como `scipy.fft`.
- Aplicar la DFT para analizar el contenido frecuencial de diferentes tipos de señales.
- Entender el impacto del ruido en el espectro de frecuencia.
- Utilizar conceptos clave como frecuencia de muestreo ($f?$), número de muestras ($N$) y resolución en frecuencia ($?f$).

## Estructura del Repositorio
+-- main.py
+-- requirements.txt
+-- README.md
+-- src
+-- examen_p1.py
+-- examen_p2.py
+-- utils
+-- grapher.py

- **`main.py`**: Punto de entrada que permite ejecutar las diferentes prácticas.
- **`src/`**: Contiene los módulos con la lógica de cada práctica.
- **`src/utils/grapher.py`**: Módulo con funciones para graficar.

## ??? Dependencias

- **numpy**
- **matplotlib**

## ?? Cómo Ejecutar

1.  **Clonar el repositorio y navegar al directorio:**
    ```bash
    git clone <URL_DE_TU_REPOSITORIO>
    cd <NOMBRE_DEL_DIRECTORIO>
    ```

2.  **Crear un entorno virtual e instalar dependencias:**
    ```bash
    python -m venv venv
    source venv/bin/activate  # En Windows: venv\Scripts\activate
    pip install -r requirements.txt
    ```

3.  **Ejecutar una práctica específica:**
    Usa `main.py` y pasa el nombre de la práctica como argumento.

    - **Para ejecutar la Práctica 1 (Señal Modulada):**
      ```bash
      python main.py examen_p1
      ```

    - **Para ejecutar la Práctica 2 (Señal con Ruido):**
      ```bash
      python main.py examen_p2
      ```

### Práctica 1: `examen_p1`

Análisis de una señal sinusoidal modulada en amplitud para identificar su frecuencia portadora y las bandas laterales.

### Práctica 2: `examen_p2`

Análisis de una señal compuesta por dos sinusoides. Se le añade un "ruido" (otra sinusoide de frecuencia conocida) para observar y comparar el espectro de la señal limpia contra el de la señal con ruido, demostrando la capacidad de la DFT para aislar componentes de frecuencia.