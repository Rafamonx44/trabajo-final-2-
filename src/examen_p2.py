import numpy as np
from src.utils import grapher

def my_dft(x):
    """
    Calcula la Transformada de Fourier Discreta (DFT) de una señal 1D.
    Esta es una implementación directa de la fórmula de la DFT.
    """
    N = len(x)
    X = np.zeros(N, dtype=np.complex128)
    for k in range(N): # Itera sobre cada coeficiente de frecuencia
        X[k] = np.sum(x * np.exp(-2j * np.pi * k * np.arange(N) / N))
    return X

def run_analysis():
    """
    Función principal para generar y analizar una señal con y sin ruido.
    """
    # 1. PARÁMETROS DE LA SEÑAL Y MUESTREO
    fs = 256.0  # Frecuencia de muestreo (Hz)
    Ts = 1.0 / fs # Periodo de muestreo (s)
    duration = 6.0  # Duración de la señal (s)
    N = int(fs * duration) # Número total de muestras
    n = np.arange(N) # Vector de índices de muestra
    t = n * Ts # Vector de tiempo discreto

    # Frecuencias de la señal original
    f1 = 8.0   # Hz
    f2 = 20.0  # Hz

    # Frecuencia del ruido a añadir
    f_noise = 60.0 # Hz (Frecuencia ajena a la señal original)

    # 2. CÁLCULO DE LA RESOLUCIÓN EN FRECUENCIA (Δf)
    delta_f = fs / N
    print("--- PARÁMETROS DE ANÁLISIS ---")
    print(f"Frecuencia de muestreo (fₛ): {fs} Hz")
    print(f"Número de muestras (N): {N}")
    print(f"Resolución en frecuencia (Δf = fₛ/N): {delta_f:.4f} Hz\n")

    # 3. GENERACIÓN DE SEÑALES
    # Señal limpia
    x_clean = np.sin(2 * np.pi * f1 * t) + 0.5 * np.sin(2 * np.pi * f2 * t)
    
    # Señal de ruido (otra sinusoide con menor amplitud)
    noise = 0.4 * np.sin(2 * np.pi * f_noise * t)
    
    # Señal con ruido
    x_noisy = x_clean + noise

    # --- ANÁLISIS DE LA SEÑAL LIMPIA ---
    print("--- 1. ANÁLISIS DE LA SEÑAL LIMPIA ---")
    # Gráfica de la señal limpia en el tiempo
    grapher.discrete_plotter(t, x_clean, "Señal Limpia: x[n]", "Tiempo (s)", "Amplitud")
    
    # Cálculo de la DFT para la señal limpia
    X_clean = my_dft(x_clean)
    
    # Magnitud y eje de frecuencias
    magnitudes_clean = np.abs(X_clean) / N
    freqs = n * delta_f
    
    # Gráfica del espectro de la señal limpia
    grapher.spectrum_plotter(freqs, magnitudes_clean, "Espectro de Frecuencia (Señal Limpia)", N, fs)
    print("Picos teóricos en f₁ = 8 Hz y f₂ = 20 Hz.\n")

    # --- ANÁLISIS DE LA SEÑAL CON RUIDO ---
    print("--- 2. ANÁLISIS DE LA SEÑAL CON RUIDO ---")
    # Gráfica de la señal con ruido en el tiempo
    grapher.discrete_plotter(t, x_noisy, "Señal con Ruido: x_ruido[n]", "Tiempo (s)", "Amplitud")

    # Cálculo de la DFT para la señal con ruido
    X_noisy = my_dft(x_noisy)

    # Magnitud y eje de frecuencias
    magnitudes_noisy = np.abs(X_noisy) / N
    
    # Gráfica del espectro de la señal con ruido
    grapher.spectrum_plotter(freqs, magnitudes_noisy, "Espectro de Frecuencia (Señal con Ruido)", N, fs)
    print("Picos teóricos en f₁=8 Hz, f₂=20 Hz y f_ruido=60 Hz.")
    print("\n--- COMPARACIÓN ---")
    print("Observa las gráficas del espectro:")
    print("1. El primer espectro muestra claramente los picos en 8 Hz y 20 Hz.")
    print("2. El segundo espectro muestra los mismos picos, pero ahora aparece un tercer pico en 60 Hz, correspondiente a la señal de ruido que fue agregada.")
    print("Este análisis demuestra cómo la DFT nos permite identificar las frecuencias componentes de una señal, incluso en presencia de ruido.")
