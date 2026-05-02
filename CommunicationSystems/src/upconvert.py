"""
Upconversion of baseband signal to a passband signal.

Takes in a baseband signal transform X(f), finds x(t) and upconverts it to passband signal y(t) with carrier frequency fc. Plots the passband signal in time domain and its spectrum in frequency domain.
"""

# Imports
import numpy as np
import matplotlib.pyplot as plt

def upconvert(x_t, t, f_c):
    # Upconvert x(t) to passband signal y(t)
    y_t = np.real(x_t) * np.cos(2 * np.pi * f_c * t) - np.imag(x_t) * np.sin(2 * np.pi * f_c * t)
    return y_t

def X2(f):
    return np.where((f >= -1) & (f <= 0), f + 1, np.where((f > 0) & (f <= 1), 1, 0))

def plot_signal_and_spectrum(t, x_t, f, X_f, title_prefix, save_path=None):

    plt.figure(figsize=(12, 6))
    plt.subplot(2, 1, 1)
    plt.plot(t, np.real(x_t))
    plt.plot(t, np.imag(x_t))
    plt.title(f'{title_prefix} Signal x(t)')
    plt.xlabel('Time (s)')
    plt.ylabel('Amplitude')
    plt.grid()
    plt.legend(['Real Part', 'Imaginary Part'])
    plt.subplot(2, 1, 2)
    plt.plot(f, np.real(X_f))
    plt.plot(f, np.imag(X_f))
    plt.title(f'Spectrum of {title_prefix} Signal X(f)')
    plt.xlabel('Frequency (Hz)')
    plt.ylabel('Magnitude')
    plt.grid()
    plt.legend(['Real Part', 'Imaginary Part'])
    plt.tight_layout()
    if save_path:
        plt.savefig(save_path)
    plt.show()

if __name__ == "__main__":
    from src.utils import indicator_signal, fourier_transform, inverse_fourier_transform, compute_ESD

    # Params
    f = np.linspace(-15, 15, 10000)
    f_c = 10 # Hz ; Carrier frequency
    t = np.linspace(-10, 10, 10000)

    # Signal 1- rect from -0.5 to 0.5 Hz with amplitude 1
    # X_f = indicator_signal(f, 1, -0.5, 0.5)
    # Signal 2- triangular from -1 to 0 and rect from 0 to 1 with amplitude 1
    X_f = X2(f)
    
    # Find x_t using continuous time inverse fourier transform
    x_t = inverse_fourier_transform(X_f, f, t)

    # Upconvert to passband signal y_t
    y_t = upconvert(x_t, t, f_c)

    # Find spectrum of y_t using continuous time Fourier transform
    Y_f = fourier_transform(y_t, t, f) 

    # Plot the x_t and X_f
    plot_signal_and_spectrum(t, x_t, f, X_f, 'Baseband', save_path='results/baseband_signal2.png')

    # Plot y_t and Y_f
    plot_signal_and_spectrum(t, y_t, f, Y_f, 'Passband', save_path='results/passband_signal2.png')