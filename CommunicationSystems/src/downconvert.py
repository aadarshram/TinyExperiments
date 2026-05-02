"""
Given an upconverted signal y(t), downconvert it back to the baseband signal x(t). Plot time and frequency spectrum of both signals.
"""
import numpy as np
import matplotlib.pyplot as plt

from src.utils import fourier_transform, inverse_fourier_transform
from src.upconvert import X2, upconvert, plot_signal_and_spectrum

def low_pass_filter(x_t, t, f, cutoff):
    # Compute Fourier transform
    X_f = fourier_transform(x_t, t, f)
    # Apply ideal low-pass filter
    X_f_filtered = np.where(np.abs(f) <= cutoff, X_f, 0)
    # Inverse Fourier transform to get filtered signal
    x_t_filtered = inverse_fourier_transform(X_f_filtered, f, t)
    return x_t_filtered

def downconvert(y_t, t, f, f_c, theta=0):
    """Downconvert passband signal y(t) to baseband signal x_hat(t). Includes theta for phase offset in Local Oscillator (LO) used for downconversion."""
    # Downconvert to baseband signal x_hat(t)
    x_hat_t_real = y_t * np.cos(2 * np.pi * f_c * t + theta)
    x_hat_t_imag =  - y_t * np.sin(2 * np.pi * f_c * t + theta)
    x_hat_t = x_hat_t_real + 1j * x_hat_t_imag
    # Low-pass filter to remove high frequency components
    # Here we use a simple ideal low-pass filter in frequency domain
    x_hat_t = low_pass_filter(x_hat_t, t, f, cutoff=1.0)
    # Scale by 2 to account for the halving of amplitude during mixing ; for efficient implementation: gain of 2 applied in upconversion before sending across channel- prevents amplification of added noise.
    x_hat_t = 2 * x_hat_t

    return x_hat_t

if __name__ == "__main__":

    from src.utils import indicator_signal, fourier_transform, inverse_fourier_transform
    # SAME as upconvert.py
    # Params
    f = np.linspace(-15, 15, 10000)
    f_c = 10 # Hz ; Carrier frequency
    t = np.linspace(-10, 10, 10000)

    # Signal 1
    # X_f = indicator_signal(f, 1, -0.5, 0.5)
    # Signal 2
    X_f = X2(f)

    # Find x_t using continuous time inverse fourier transform
    x_t = inverse_fourier_transform(X_f, f, t)

    # Upconvert to passband signal y_t
    y_t = upconvert(x_t, t, f_c)

    # Find spectrum of y_t using continuous time Fourier transform
    Y_f = fourier_transform(y_t, t, f) 

    # Downconvert y_t back to baseband x_hat_t
    x_hat_t = downconvert(y_t, t, f, f_c)

    # Find spectrum of x_hat_t using continuous time Fourier transform
    X_hat_f = fourier_transform(x_hat_t, t, f)

    # Plot the signals and their spectra
    plot_signal_and_spectrum(t, y_t, f, Y_f, 'Passband', save_path='results/passband_signal2.png')
    plot_signal_and_spectrum(t, x_hat_t, f, X_hat_f, 'Downconverted Baseband', save_path='results/downconverted_baseband_signal2.png')

    # Compute for phase offset of theta = pi/10
    theta = np.pi / 2
    x_hat_t_theta = downconvert(y_t, t, f, f_c, theta=theta)
    X_hat_f_theta = fourier_transform(x_hat_t_theta, t, f)
    plot_signal_and_spectrum(t, x_hat_t_theta, f, X_hat_f_theta, f'Downconverted Baseband with Phase Offset (theta={theta:.2f} rad)', save_path='results/downconverted_baseband_signal_with_phase_offset_new.png')