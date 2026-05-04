"""
Code script for example digital modulation and demodulation
"""

# Imports
import numpy as np
import matplotlib.pyplot as plt

from src.utils import fourier_transform, plot_spectrum

if __name__ == "__main__":
    # Ex.7: Digital modulation and demodulation

    # Parameters
    T = 1
    N = int(1e3)
    M = 4
    L = N // M # Number of symbols
    a = 1 # arbitrary amplitude
    sigma2 = 1 # sample variance for first part
    T_tot = L * T # Total time duration of the signal
    samples_per_symbol = 100
    t = np.linspace(0, T_tot, L * samples_per_symbol, endpoint=False)

    # Basis functions
    psi_1 = lambda t: a * np.ones_like(t)
    psi_2 = lambda t: np.where(t < T/2, a, -a)
    psi_3 = lambda t: np.where(t < T/4, -a, np.where(t < T/2, a, np.where(t < 3*T/4, -a, a)))
    psi_4 = lambda t: np.where(t < T/4, -a, np.where(t < 3*T/4, a, -a))
    psi = [psi_1, psi_2, psi_3, psi_4]
    # Plot basis to visualize (plot one symbol duration [0,T])
    t_basis = np.linspace(0, T, 100, endpoint=False)
    fig, axes = plt.subplots(M, 1, figsize=(10, 3 * M), sharex=True)
    for i, (ax, psi_i) in enumerate(zip(axes, [psi_1, psi_2, psi_3, psi_4])):
        ax.plot(t_basis, psi_i(t_basis), label=f'psi_{i+1}(t)')
        ax.set_title(f'Basis Function psi_{i+1}(t)')
        ax.set_xlabel('Time (s)')
        ax.set_ylabel('Amplitude')
        ax.grid()
        ax.legend()
    fig.tight_layout()
    save_path = "results/Digital/basis_functions.png"
    plt.savefig(save_path)

    # 1. Generate random bit sequence and signal
    b = np.random.choice([-1, 1], size=(N,))
    # Rearrange to (L, M)
    b = b.reshape((L, M))
    x_t = np.zeros_like(t)
    for i in range(L):
        for j in range(M):
            # Symbol i for basis j is transmitted in time interval [i*T, (i+1)*T)
            mask = (t >= i*T) & (t < (i+1)*T)
            x_t[mask] += b[i, j] * psi[j](t[mask] - i*T)
    # Add noise
    w_t = np.random.normal(0, np.sqrt(sigma2), size=t.shape)
    y_t = x_t + w_t

    # 2. Plot spectrum of x(t)
    X_f = fourier_transform(x_t)
    # Shift and scale for plotting
    X_f_shifted = np.fft.fftshift(X_f) * (1/len(X_f))
    dt = t[1] - t[0]
    f_shifted = np.fft.fftshift(np.fft.fftfreq(len(t), d=dt))
    save_path = "results/Digital/spectrum_x_t.png"
    plot_spectrum(f_shifted, np.abs(X_f_shifted), title="Spectrum of x(t)", xlabel="Frequency (Hz)", ylabel="Magnitude", save_path=save_path)

    # 3. Demodulate y(t) using matched filter followed by a maximum likelihood classifier
    detected_bits = np.zeros_like(b)
    for i in range(L):
        t_start = i * T
        t_end = (i + 1) * T
        mask = (t >= t_start) & (t < t_end)
        y_segment = y_t[mask]
        t_segment = t[mask]
        # Compute matched filter outputs for each basis function
        matched_outputs = np.zeros(M)
        for j in range(M):
            dt_seg = (t_segment[1] - t_segment[0]) if len(t_segment) > 1 else (T / samples_per_symbol)
            # Use template aligned to the symbol interval: psi_j(t - t_start)
            template = psi[j](t_segment - t_start)
            matched_output = np.sum(y_segment * template) * dt_seg
            # ML decision between s=+1 and s=-1 assuming AWGN with variance sigma2
            # Template energy
            E_j = np.sum(template * template) * dt_seg
            # Avoid division by zero
            if E_j <= 0:
                detected_bits[i, j] = 1
                continue
            # Negative log-likelihoods (up to additive constant): (m - s*E_j)^2 / (2*sigma2*E_j)
            m = matched_output
            neglog_like_plus = (m - E_j)**2 / (2 * sigma2 * E_j)
            neglog_like_minus = (m + E_j)**2 / (2 * sigma2 * E_j)
            detected_bits[i, j] = 1 if neglog_like_plus <= neglog_like_minus else -1

    # Count errors comparing to transmitted bits b (which are ±1)
    num_errors = np.sum(b != detected_bits)
    print(f"Number of bit errors: {num_errors} out of {N} bits")

    # 4. Count the number of errors for different values of sigma^2
    sigma2_values = np.logspace(0, 5, 10)
    error_counts = []
    for sigma2 in sigma2_values:
        # Regenerate noise and received signal for each sigma2
        w_t = np.random.normal(0, np.sqrt(sigma2), size=t.shape)
        y_t = x_t + w_t
        detected_bits = np.zeros_like(b)
        for i in range(L):
            t_start = i * T
            t_end = (i + 1) * T
            mask = (t >= t_start) & (t < t_end)
            y_segment = y_t[mask]
            t_segment = t[mask]
            matched_outputs = np.zeros(M)
            for j in range(M):
                dt_seg = (t_segment[1] - t_segment[0]) if len(t_segment) > 1 else (T / samples_per_symbol)
                template = psi[j](t_segment - t_start)
                matched_output = np.sum(y_segment * template) * dt_seg
                E_j = np.sum(template * template) * dt_seg
                if E_j <= 0:
                    detected_bits[i, j] = 1
                    continue
                m = matched_output
                neglog_like_plus = (m - E_j)**2 / (2 * sigma2 * E_j)
                neglog_like_minus = (m + E_j)**2 / (2 * sigma2 * E_j)
                detected_bits[i, j] = 1 if neglog_like_plus <= neglog_like_minus else -1
        num_errors = np.sum(b != detected_bits)
        error_counts.append(num_errors)
        print(f"sigma^2={sigma2}: Number of bit errors: {num_errors} out of {N} bits")
    # Plot error counts vs 1/sigma^2 in dB
    SNR_factor = 1 / np.array(sigma2_values)
    SNR_db = 10 * np.log10(SNR_factor)
    # Reverse order for plotting (higher SNR on the right)
    SNR_db = SNR_db[::-1]
    error_counts = error_counts[::-1]
    # BER 
    ber = np.array(error_counts) / N
    plt.figure(figsize=(8,6))
    plt.semilogy(SNR_db, ber)
    plt.title("BER vs SNR")
    plt.xlabel("SNR (dB)")
    plt.ylabel("Bit Error Rate (BER) ")
    plt.grid()
    save_path = "results/Digital/error_counts.png"
    plt.savefig(save_path)
    plt.show()
    print(f"BER vs SNR plotted and saved at {save_path}")