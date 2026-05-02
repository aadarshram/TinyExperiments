"""
Common utility functions
"""

# Imports
import os
import numpy as np
import matplotlib.pyplot as plt

def indicator_signal(x, amplitude, min_val, max_val):
    '''
    I_[-min_val, max_val](x) = amplitude if x in [-min_val, max_val], else 0
    '''
    return np.where((x >= min_val) & (x <= max_val), amplitude, 0)

def fourier_transform(x_t, axis=0):
    '''
    Discrete-time fourier transform.
    '''
    return np.fft.fft(x_t, axis=axis)
def inverse_fourier_transform(X_f):
    '''
    Discrete-time inverse fourier transform.
    '''
    return np.fft.ifft(X_f)

def compute_ESD(X_f):
    return np.abs(X_f)**2

def compute_energy_f(X_f):
    N = len(X_f)
    return (1/N) * np.sum(compute_ESD(X_f))

def compute_energy(x_t):
    return np.sum(np.abs(x_t)**2)

def compute_avg_power(x_t):
    N = len(x_t)
    return (1/N) * compute_energy(x_t)

def compute_avg_power_f(X_f, axis=0):
    N = len(X_f)
    return (1/N)**2 * np.sum(compute_ESD(X_f), axis=axis)

# Plotting

def plot_signal(t, x_t, title="Signal", xlabel="Time (s)", ylabel="Amplitude", save_path="results/signal.png"):
    '''
    Assumes the signals are appropriately FFT-shifted for plotting.
    '''
    plt.figure(figsize=(10, 4))
    plt.plot(t, x_t.real, label='Real Part')
    if np.any(x_t.imag):
        plt.plot(t, x_t.imag, label='Imaginary Part', linestyle='--')
    plt.title(title)
    plt.xlabel(xlabel)
    plt.ylabel(ylabel)
    plt.grid()
    plt.legend()
    os.makedirs(os.path.dirname(save_path), exist_ok=True)
    plt.savefig(save_path)
    plt.show()

def plot_spectrum(f, X_f, title="Spectrum", xlabel="Frequency (Hz)", ylabel="Magnitude", save_path="results/spectrum.png"):
    '''
    Assumes the spectrum is appropriately FFT-shifted for plotting.
    '''
    fig, ax1 = plt.subplots(figsize=(10, 4))
    
    # Plot magnitude on left y-axis
    ax1.plot(f, np.abs(X_f), label='Magnitude', color='tab:blue')
    ax1.set_xlabel(xlabel)
    ax1.set_ylabel('Magnitude', color='tab:blue')
    ax1.tick_params(axis='y', labelcolor='tab:blue')
    
    # Create right y-axis for phase
    ax2 = ax1.twinx()
    ax2.plot(f, np.degrees(np.angle(X_f)), label='Phase', linestyle='--', color='tab:orange', alpha=0.4)
    ax2.set_ylabel('Phase (degrees)', color='tab:orange')
    ax2.tick_params(axis='y', labelcolor='tab:orange')
    
    plt.title(title)
    fig.tight_layout()
    plt.grid()
    os.makedirs(os.path.dirname(save_path), exist_ok=True)
    fig.savefig(save_path)
    plt.show()
    
