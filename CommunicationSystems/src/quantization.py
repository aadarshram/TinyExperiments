"""
Code script for quantization exercise
"""

# Imports
import numpy as np
import matplotlib.pyplot as plt

# Helper
def quantize(x, xmin, xmax, p):
    '''
    Uniform quantizer with p bits, quantization step size delta = (xmax - xmin) / (2^p)
    '''
    delta = (xmax - xmin) / (2**p)
    # Quantize by finding the nearest quantization level
    q = np.floor((x - xmin) / delta) * delta + xmin
    return q

if __name__ == "__main__":

    # Ex.7: Quantization

    # Parameters
    fs = 50 # Sampling frequency (Hz)
    T = 100
    N = fs * T
    t = np.linspace(0, T, N, endpoint=False)
    
    # 1. Generate x(t) = acos(2*pi*t) + bcos(3*t)
    a, b = 4.9, 5 # Say
    x_t = a * np.cos(2 * np.pi * t) + b * np.cos(3 * t)

    # 2. Sample at Fs=k * Nyquist rate, k belongs to {1, 2, 4, 8}
    fmax = 1 # Hz for given signal
    nyquist_rate = 2 * fmax
    k_values = [1, 2, 4, 8]
    fs_values = [k * nyquist_rate for k in k_values]
    N_values = [int(fs * T) for fs in fs_values]
    t_values = [np.linspace(0, T, N_i, endpoint=False) for N_i in N_values]
    x_sampled_values = [a * np.cos(2 * np.pi * t_i) + b * np.cos(3 * t_i) for t_i in t_values]

    # 3. Quantize with a uniform quantizer of bits p belongs to {1, 2, 4, 8, 12}
    xmin_values = [np.min(x_i) for x_i in x_sampled_values]
    xmax_values = [np.max(x_i) for x_i in x_sampled_values]
    p_values = [1, 2, 4, 8, 12]
    quantization_errors_k = []
    for i, x_i in enumerate(x_sampled_values):
        quantization_errors_p = []
        for p in p_values:
            x_q = quantize(x_i, xmin_values[i], xmax_values[i], p)
            quantization_error = np.mean((x_i - x_q)**2)
            quantization_errors_p.append(quantization_error)
        quantization_errors_k.append(quantization_errors_p)
    # SQNR = 10 * log10(signal_power / quantization_error) - compute per k value
    signal_powers_k = [np.mean(x_i**2) for x_i in x_sampled_values]
    SQNR_values_k = []
    for i, quantization_errors in enumerate(quantization_errors_k):
        SQNR_values_k.append([10 * np.log10(signal_powers_k[i] / qe) for qe in quantization_errors])
    # Plotting with distinct styles for each k
    linestyles = ['-', '--', '-.', ':']
    markers = ['o', 's', '^', 'v']
    plt.figure(figsize=(12, 8))
    plt.subplot(2, 1, 1)
    for i, k in enumerate(k_values):
        plt.plot(p_values, quantization_errors_k[i], linestyle=linestyles[i], marker=markers[i], 
                 linewidth=2, markersize=8, label=f'k={k}')
    plt.title("Average Quantization Error vs Number of Bits", fontsize=12, fontweight='bold')
    plt.xlabel("Number of Bits (p)", fontsize=11)
    plt.ylabel("Average Quantization Error", fontsize=11)
    plt.legend(fontsize=10)
    plt.grid(True, alpha=0.3)
    # Increase gap between subplots
    plt.subplots_adjust(hspace=0.4)
    plt.subplot(2, 1, 2)
    for i, k in enumerate(k_values):
        plt.plot(p_values, SQNR_values_k[i], linestyle=linestyles[i], marker=markers[i], 
                 linewidth=2, markersize=8, label=f'k={k}')
    plt.title("SQNR vs Number of Bits", fontsize=12, fontweight='bold')
    plt.xlabel("Number of Bits (p)", fontsize=11)
    plt.ylabel("SQNR (dB)", fontsize=11)
    plt.grid()
    plt.legend()
    save_path = "results/Quantization/quantization_error_SQNR.png"
    plt.savefig(save_path)
    plt.show()
    print(f"Quantization error and SQNR plotted and saved at {save_path}")

