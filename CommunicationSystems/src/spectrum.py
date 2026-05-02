"""
Compute the Spectrum X(f) of a given signal x(t)
"""

# Imports
import numpy as np
import matplotlib.pyplot as plt

from src.utils import indicator_signal, fourier_transform


def compute_spectrum(x_t, t, f):
    """
    Compute the spectrum X(f) of the signal x(t) using fourier transform.
    """
    return fourier_transform(x_t, t, f)

def plot_spectrum(frequencies, spectrum):
    """Plot the spectrum"""
    plt.figure(figsize=(10, 6))
    plt.plot(frequencies, spectrum.real, label='Real Part Re{X(f)}')
    plt.plot(frequencies, spectrum.imag, label='Imaginary Part Im{X(f)}', linestyle='--')
    plt.title('Spectrum of the Signal')
    plt.xlabel('Frequency (f)')
    plt.xticks(np.arange(min(frequencies), max(frequencies) + 1, 1))
    plt.ylabel('Real part / Imaginary Part')
    plt.legend()
    plt.grid()
    plt.savefig('results/spectrum.png')
    plt.show()

def plot_signal(t, x_t):
    plt.figure(figsize=(10, 6))
    plt.plot(t, x_t, label='Signal x(t)')
    plt.title('Time-Domain Signal')
    plt.xlabel('Time (t)')
    plt.xticks(np.arange(min(t), max(t) + 1, 1))
    plt.ylabel('Amplitude')
    plt.legend()
    plt.grid()
    plt.savefig('results/time_domain_signal.png')
    plt.show()


if __name__ == "__main__":

    # Params
    t = np.linspace(-5, 5, 1000)
    f = np.linspace(-5, 5, 1000)

    # Rect pulse of amplitude 1 and range from -0.5 to 0.5
    rect_signal = indicator_signal(t, amplitude=1, min_val=-0.5, max_val=0.5)

    # Plot the time-domain signal
    plot_signal(t, rect_signal)

    # Compute the spectrum
    X_f_rect = compute_spectrum(rect_signal, t, f)

    # Plot the spectrum
    plot_spectrum(f, X_f_rect)