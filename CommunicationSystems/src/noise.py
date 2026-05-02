"""
Code script exploring noise in communication systems
"""

# Imports
import numpy as np
import matplotlib.pyplot as plt
from scipy import signal

from src.utils import fourier_transform, inverse_fourier_transform, plot_spectrum, compute_avg_power, compute_avg_power_f, compute_ESD

if __name__ == '__main__':
    # Ex.5:
    # Understanding noise 

    # Parameters
    fs = 500 # Sampling frequency (Hz)
    T = 50 # (s)
    N = fs * T
    t = np.linspace(0, T, N, endpoint=False)
    freq = np.fft.fftfreq(N, d=1/fs)
    
    # A.
    # Generate complex AWGN, mu=0, sigma^2=1
    mu = 0
    sigma2 = 1
    # AWGN noise is gaussian 
    noise = np.random.normal(mu, np.sqrt(sigma2), N) + 1j * np.random.normal(mu, np.sqrt(sigma2), N)
    # Plot histogram
    plt.figure(figsize=(10, 4))
    plt.hist(noise.real, bins=50, alpha=0.5, label='Real Part')
    plt.hist(noise.imag, bins=50, alpha=0.5, label='Imaginary Part')
    plt.title("Histogram of Complex AWGN")
    plt.xlabel("Amplitude")
    plt.ylabel("Frequency")
    plt.legend()
    plt.grid()
    save_path = "results/Noise/A_histogram.png"
    plt.savefig(save_path)
    print(f"Complex AWGN histogram plotted and saved at {save_path}")
    plt.show()
    # Plot autocorrelation
    autocorr = np.correlate(noise, noise, mode='same') # 'same' mode maintains same length
    # 'same' mode returns symmetric autocorrelation of length T centred at zero lag which will be at T/2
    autocorr = np.complex128(autocorr) # Ensure complex type for plotting
    # Shift and scale for plotting
    autocorr_shifted = autocorr * (1/len(autocorr)) # Scale by 1/N
    tau = t - T/2 # Plot +- zero-centred lag
    plt.figure(figsize=(10, 4))
    plt.plot(tau, autocorr_shifted.real, label='Real Part')
    plt.plot(tau, autocorr_shifted.imag, label='Imaginary Part', linestyle='--')
    plt.title("Autocorrelation of Complex AWGN")
    plt.xlabel("Time Lag (s)")
    plt.ylabel("Autocorrelation")
    plt.grid()
    plt.legend()
    save_path = "results/Noise/A_autocorrelation.png"
    plt.savefig(save_path)
    print(f"Complex AWGN autocorrelation plotted and saved at {save_path}")
    plt.show()

    # Plot PSD
    S_x_f = fourier_transform(autocorr)
    # Shift and scale for plotting
    PSD_shifted = np.fft.fftshift(S_x_f) * (1/len(S_x_f)) # Scale by 1/N
    freq_S_x_f_shifted = np.fft.fftshift(freq)
    save_path = "results/Noise/A_PSD.png"
    plot_spectrum(freq_S_x_f_shifted, PSD_shifted, title="PSD of Complex AWGN", xlabel="Frequency (Hz)", ylabel="PSD", save_path=save_path)
    print(f"Complex AWGN PSD plotted and saved at {save_path}")

    # B.
    # Ideal LPF with cutoff 1Hz: H(f) = 1 for |f| <= 1Hz, else 0
    cutoff_freq = 1 # Hz
    H_f = np.where(np.abs(freq) <= cutoff_freq, 1, 0)
    # Output histogram
    h_t = inverse_fourier_transform(H_f)
    # Convolve noise with impulse response of filter
    y_t = np.convolve(noise, h_t, mode='same') # 'same' mode maintains same length
    plt.figure(figsize=(10, 4))
    plt.hist(y_t.real, bins=50, alpha=0.5, label='Real Part')
    plt.hist(y_t.imag, bins=50, alpha=0.5, label='Imaginary Part')
    plt.title("Histogram of LPF Output")
    plt.xlabel("Amplitude")
    plt.ylabel("Frequency")
    plt.legend()
    plt.grid()
    save_path = "results/Noise/B_histogram.png"
    plt.savefig(save_path)
    plt.show()
    print(f"LPF Output histogram plotted and saved at {save_path}")
    # Autocorrelation of output
    autocorr_y = np.correlate(y_t, y_t, mode='same')
    autocorr_y = np.complex128(autocorr_y) # Ensure complex type
    # Shift and scale for plotting
    autocorr_y_shifted = autocorr_y * (1/len(autocorr_y)) # Scale by 1/N
    tau = t - T/2 # Plot +- zero-centred lag
    plt.figure(figsize=(10, 4))
    plt.plot(tau, autocorr_y_shifted.real, label='Real Part')
    plt.plot(tau, autocorr_y_shifted.imag, label='Imaginary Part', linestyle='--')
    plt.title("Autocorrelation of LPF Output")
    plt.xlabel("Time Lag (s)")
    plt.ylabel("Autocorrelation")
    plt.grid()
    plt.legend()
    save_path = "results/Noise/B_autocorrelation.png"
    plt.savefig(save_path)
    plt.show()
    print(f"LPF Output autocorrelation plotted and saved at {save_path}")

    S_y_f = fourier_transform(autocorr_y)
    # Shift and scale for plotting
    S_y_f_shifted = np.fft.fftshift(S_y_f) * (1/len(S_y_f)) # Scale by 1/N
    freq_shifted = np.fft.fftshift(freq)
    save_path = "results/Noise/B_PSD.png"
    plot_spectrum(freq_shifted, S_y_f_shifted, title="PSD of LPF Output", xlabel="Frequency (Hz)", ylabel="PSD", save_path=save_path)
    print(f"LPF Output PSD plotted and saved at {save_path}")
    
    # C.
    # From Ex4.F:  DSB-SC AM modulate Re(m(t))
    fc = 10 # Carrier frequency (Hz)
    m_t = np.cos(2 * np.pi * t) + 1j * np.sin(2 * np.pi * t) + 2 * np.cos(np.pi * t) - 1j * np.sin(np.pi * t)
    s_AM_t = np.real(m_t) * np.cos(2 * np.pi * fc * t)
    # Add noise to passband signal
    # Upconvert noise to passband
    noise_passband = np.real(noise * np.exp(2j*np.pi*fc*t))
    s_noisy_t = s_AM_t + noise_passband
    # Coherent demodulation: m_demod(t) = s_noisy(t) * cos(2*pi*fc*t); x2 to recover original amp
    m_demod_t = s_noisy_t * np.cos(2 * np.pi * fc * t) * 2
    # LPF
    cutoff_freq = 5 # Hz
    m_demod_t = inverse_fourier_transform(fourier_transform(m_demod_t) * np.where(np.abs(freq) <= cutoff_freq, 1, 0))

    # From Ex4.G: FM modulate Re(m(t))
    kf = 2 # Frequency sensitivity (Hz per unit amplitude)
    # Integrate Re(m(t)) to get phase deviation
    phase_deviation = 2 * np.pi * kf * np.cumsum(np.real(m_t)) * (1 / fs)
    s_FM_t = np.cos(2 * np.pi * fc * t + phase_deviation)
    # Add noise to passband signal
    s_FM_noisy_t = s_FM_t + noise_passband
    # # Demodulate using PLL
    # Kp = 0.1
    # Ki = 0.01
    # theta = 0
    # integrator = 0
    # vco_out = np.zeros(len(s_FM_noisy_t))
    # error = np.zeros(len(s_FM_noisy_t))
    # demod = np.zeros(len(s_FM_noisy_t))
    # for n in range(len(s_FM_noisy_t)):
    #     # VCO output
    #     vco_out[n] = np.cos(theta)
    #     # Phase detector
    #     error[n] = s_FM_noisy_t[n] * np.sin(theta) # yields sin(-theta_true + theta_vco) which is approx. proportional to phase error for small errors
    #     # Loop filter(PI)
    #     integrator += error[n]
    #     v = Kp * error[n] + Ki * integrator
    #     # Update VCO phase
    #     theta += v + 2 * np.pi * fc * (1/fs)
    #     # Demodulate signal
    #     demod[n] = v
    
    # PLL is not very robust for demodulation. Instead use a limiter-discriminator chain.
    analytic_signal = signal.hilbert(s_FM_noisy_t)
    baseband_signal = analytic_signal * np.exp(-2j * np.pi * fc * t)
    baseband_signal /= np.maximum(np.abs(baseband_signal), 1e-12)
    instantaneous_phase = np.unwrap(np.angle(baseband_signal))
    instantaneous_frequency = np.gradient(instantaneous_phase) * fs / (2 * np.pi)
    m_FM_demod_t = instantaneous_frequency / kf # Divide by frequency sensitivity to get back to original amplitude modulation
    # Remove DC offset from demodulated signal
    m_FM_demod_t -= np.mean(m_FM_demod_t)

    # D. 
    # Plot error in demodulation vs noise variance
    noise_variances = np.linspace(0.01, 2, 10)
    errors_AM = []
    errors_FM = []
    
    # Design filters
    lpf_cutoff = 5  # Hz - match message bandwidth
    fm_peak_dev = kf * np.max(np.abs(np.real(m_t)))
    fm_guard = 10  # Hz - extra margin for noise and filter roll-off
    bpf_low = max(0.5, fc - fm_peak_dev - fm_guard)
    bpf_high = min(fs / 2 - 1, fc + fm_peak_dev + fm_guard)
    
    # Design butterworth filters
    lpf_b, lpf_a = signal.butter(4, lpf_cutoff, fs=fs, btype='low')
    bpf_b, bpf_a = signal.butter(4, [bpf_low, bpf_high], fs=fs, btype='band')
    
    for var in noise_variances:
        noise = np.random.normal(mu, np.sqrt(var), N) + 1j * np.random.normal(mu, np.sqrt(var), N)
        noise_passband = np.real(noise * np.exp(2j*np.pi*fc*t))
        
        # ===== AM Demodulation =====
        s_noisy_t = s_AM_t + noise_passband
        m_demod_t = s_noisy_t * np.cos(2 * np.pi * fc * t) * 2  # Coherent demodulation
        # Apply LPF using butterworth filter
        m_demod_t = signal.filtfilt(lpf_b, lpf_a, m_demod_t)
        error_AM = np.sum(np.abs(np.real(m_t) - m_demod_t)**2) / len(m_t) # Normalized MSE
        errors_AM.append(error_AM)
        
        # ===== FM Demodulation =====
        s_FM_noisy_t = s_FM_t + noise_passband
        
        # Apply BPF to filter out-of-band noise before demodulation
        s_FM_filtered = signal.filtfilt(bpf_b, bpf_a, s_FM_noisy_t)
        
        # Extract instantaneous frequency with a limiter-discriminator chain
        analytic_signal = signal.hilbert(s_FM_filtered)
        baseband_signal = analytic_signal * np.exp(-2j * np.pi * fc * t)
        baseband_signal /= np.maximum(np.abs(baseband_signal), 1e-12)
        instantaneous_phase = np.unwrap(np.angle(baseband_signal))
        instantaneous_frequency = np.gradient(instantaneous_phase) * fs / (2 * np.pi)
        # Remove carrier frequency to get frequency deviation
        instantaneous_frequency -= fc
        # Scale by FM sensitivity to recover the message
        m_FM_demod_t = instantaneous_frequency / kf
        
        # Apply LPF to demodulated signal
        m_FM_demod_t = signal.filtfilt(lpf_b, lpf_a, m_FM_demod_t)
        
        error_FM = np.sum(np.abs(np.real(m_t) - m_FM_demod_t)**2) / len(m_t) # Normalized MSE
        errors_FM.append(error_FM)
    
    plt.figure(figsize=(10, 6))
    plt.plot(noise_variances, errors_AM, marker='o', label='AM Demodulation Error')
    plt.plot(noise_variances, errors_FM, marker='s', label='FM Demodulation Error')
    plt.title("Demodulation Error vs Noise Variance")
    plt.xlabel("Noise Variance")
    plt.ylabel("Demodulation Error (∑|m(t) - m_demod(t)|²)")
    plt.grid()
    plt.legend()
    plt.yscale('log')  # Log scale to see both curves clearly
    save_path = "results/Noise/D_demodulation_error.png"
    plt.savefig(save_path)
    plt.show()
    print(f"Demodulation error vs noise variance plotted and saved at {save_path}")