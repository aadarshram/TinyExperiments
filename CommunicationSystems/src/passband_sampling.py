"""
Code script for passband sampling

A. Sample the spectrum of the signal generated in 1.B when it is sampled at 2, 3, 4, 5, 6 Hz
B. Generate the plot (fs/B vs fmax/B) of allowed passband sampling frequencies

"""

# Imports
import numpy as np
import matplotlib.pyplot as plt

from src.utils import fourier_transform

if __name__ == "__main__":
    # Ex.6: Passband sampling

    # Parameters
    fs = 100 # Sampling frequency (Hz)
    T = 50
    N = fs * T
    t = np.linspace(0, T, N, endpoint=False)
    f = np.fft.fftfreq(len(t), d=1/fs)

    # Signal from 1.B
    m_t = np.cos(2 * np.pi * t) + 1j * np.sin(2 * np.pi * t) + 2 * np.cos(np.pi * t) - 1j * np.sin(np.pi * t)
    # QAM upconversion at Tx
    fc = 10 # Carrier frequency (Hz)
    s_t = np.real(m_t * np.exp(1j * 2 * np.pi * fc * t))

    # A. Sample the spectrum of s(t) when it is sampled at 2, 3, 4, 5, 6 Hz

    fs_values = [2, 3, 4, 5, 6] # Sampling frequencies (Hz)
    T = 50
    N = [fs * T for fs in fs_values]
    t_values = [np.linspace(0, T, N_i, endpoint=False) for N_i in N]
    f_values = [np.fft.fftfreq(N_i, d=1/fs) for N_i, fs in zip(N, fs_values)]
    # Sample s_t wrt each t_values and plot all spectra in one figure with subplots
    fig, axes = plt.subplots(len(fs_values), 1, figsize=(10, 3 * len(fs_values)), sharex=False)
    if len(fs_values) == 1:
        axes = [axes]

    for ax, fs_i, t_i, f_i in zip(axes, fs_values, t_values, f_values):
        # Sample the signal
        indices = (t_i * fs).astype(int)
        s_sampled_t = s_t[indices]
        S_sampled_f = fourier_transform(s_sampled_t)
        # Shift and scale for plotting
        S_sampled_f_shifted = np.fft.fftshift(S_sampled_f) * (1/len(S_sampled_f))
        f_sampled_shifted = np.fft.fftshift(f_i)

        ax.plot(f_sampled_shifted, np.abs(S_sampled_f_shifted), color='tab:blue', label='Magnitude')
        ax.set_title(f"Sampled Spectrum at fs={fs_i}Hz")
        ax.set_xlabel("Frequency (Hz)")
        ax.set_ylabel("Magnitude")
        ax.grid(True)
        ax.legend(loc='upper right')

    fig.tight_layout(h_pad=2.2)
    save_path = "results/Passband_Sampling/sampled_spectrum_subplots.png"
    plt.savefig(save_path)
    plt.show()
    print(f"Sampled spectra plotted as subplots and saved at {save_path}")
    
    # B. Plot (fs/B vs fmax/B) of allowed passband sampling frequencies

    B = 1
    l = B
    u = 20 * B
    fmax_vals = np.linspace(l, u, 500)

    plt.figure(figsize=(8,6))
    y_plot_max = 10 * B
    for k in range(1, u // B + 1):
        fs_min = 2 * fmax_vals / k
        if k > 1:
            fs_max = 2 * (fmax_vals - B) / (k - 1)
        else:
            # No upper limit for k=1 in theory; cap only for plotting.
            fs_max = y_plot_max * np.ones_like(fmax_vals)
        valid_indices = fs_min < fs_max # k between 1 and fmax/B
        plt.fill_between(fmax_vals[valid_indices] / B, fs_min[valid_indices] / B, fs_max[valid_indices] / B, alpha=0.3, label=f"k={k}")
        # Draw boundary
        plt.plot(fmax_vals[valid_indices] / B, fs_min[valid_indices] / B, 'k--', linewidth=1.5)
        if k > 1:
            plt.plot(fmax_vals[valid_indices] / B, fs_max[valid_indices] / B, 'k--', linewidth=1.5)

    # Draw the k=1 lower boundary explicitly 
    plt.plot(fmax_vals / B, (2 * fmax_vals) / B, 'k--', linewidth=1.5, label='k=1 boundary')

    plt.title("Allowed Passband Sampling Frequencies")
    plt.xlabel("fmax/B")
    plt.ylabel("fs/B")
    plt.xticks(np.arange(0, 10, 1))
    plt.xlim(0, 10)
    plt.ylim(0, y_plot_max / B)
    plt.grid()
    save_path = "results/Passband_Sampling/allowed_sampling_frequencies.png"
    plt.savefig(save_path)
    plt.show()
    print(f"Allowed passband sampling frequencies plotted and saved at {save_path}")