'''
Code builds an Analog Modem from first principles.
'''

# Imports
import numpy as np
import matplotlib.pyplot as plt

from src.utils import fourier_transform, plot_spectrum, compute_avg_power, compute_avg_power_f

if __name__ == "__main__":
    # Ex 4: Analog Modem
    
    # Parameters
    fs = 50 # Sampling frequency (Hz)
    T = 50
    N = fs * T
    t = np.linspace(0, T, N, endpoint=False)
    f = np.fft.fftfreq(len(t), d=1/fs)

    # A. 
    # Message signal
    # Generate message signal: m(t) = cos(2pit) + jsin(2pit) + 2cos(pit) - jsin(pit)
    m_t = np.cos(2 * np.pi * t) + 1j * np.sin(2 * np.pi * t) + 2 * np.cos(np.pi * t) - 1j * np.sin(np.pi * t)
    # Plot baseband spectrum
    M_f = fourier_transform(m_t)
    # Shift and scale for plotting
    M_f_shifted = np.fft.fftshift(M_f) * (1/len(M_f))
    f_shifted = np.fft.fftshift(f)
    save_path = "results/Modem/A_baseband_spectrum.png"
    plot_spectrum(f_shifted, M_f_shifted, save_path=save_path)
    print(f"Baseband spectrum plotted and saved at {save_path}")
    # Compute power
    power = compute_avg_power(m_t)
    print(f"Power of the message signal: {power} W")

    # B. 
    # QAM upconversion at Tx
    # Carrier freq (given) = 10Hz
    fc = 10 # Hz
    # Modulate using QAM: s(t) = Re{m(t) * exp(j2pifct)}
    s_t = np.real(m_t * np.exp(1j * 2 * np.pi * fc * t))

    # C. 
    # QAM downconversion at Rx (local oscillator offset by theta (variable))
    theta = np.pi / 5 # Example offset
    # m_I(t) = s(t) * cos(2pifct + theta)
    # m_Q(t) = s(t) * sin(2pifct + theta)
    m_I_t = s_t * np.cos(2 * np.pi * fc * t + theta)
    m_Q_t = s_t * np.sin(2 * np.pi * fc * t + theta)

    # D.
    # Plot spectrum of passband signal s(t)
    S_f = fourier_transform(s_t)
    # Shift and scale for plotting
    S_f_shifted = np.fft.fftshift(S_f) * (1/len(S_f))
    f_shifted = np.fft.fftshift(f)
    save_path = "results/Modem/D_passband_spectrum.png"
    plot_spectrum(f_shifted, S_f_shifted, save_path=save_path)
    print(f"Passband spectrum plotted and saved at {save_path}")
    # Compute power of s(t)
    power_s = compute_avg_power(s_t)
    print(f"Power of the passband signal: {power_s} W")

    # E. 
    # Plot power of received in-phase signal as a function of theta
    theta_values = np.linspace(-np.pi, np.pi, 1000)
    theta_values_2d = theta_values[:, np.newaxis]  # Shape: (1000, 1)
    m_I_t = s_t * np.cos(2 * np.pi * fc * t + theta_values_2d)  # Shape: (1000, len(t))
    M_I_f = fourier_transform(m_I_t, axis=1)  # Shape: (1000, len(t))
    # LPF
    f_cutoff = 5
    f_abs = np.abs(f)[np.newaxis, :]  # Shape: (1, len(f))
    M_I_f_filtered = np.where(f_abs <= f_cutoff, M_I_f, 0)
    # Compute power for all theta values
    P_received = (1 / N**2) * np.sum(np.abs(M_I_f_filtered) ** 2, axis=1)
    # Plot power vs theta
    save_path = "results/Modem/E_received_power_vs_theta.png"
    plt.figure(figsize=(10, 6))
    plt.plot(theta_values, P_received, label='Received Power P of in-phase signal')
    plt.title('Received Power of in-phase Signal as a Function of Phase Offset Theta')
    plt.xlabel('Phase Offset Theta (radians)')
    plt.ylabel('Received Power P (W)')
    plt.grid()
    plt.legend()
    plt.savefig(save_path)
    plt.show()
    print(f"Received power vs theta plotted and saved at {save_path}")

    # F.
    # DSB-SC AM modulate Re(m(t))
    s_AM_t = np.real(m_t) * np.cos(2 * np.pi * fc * t)
    # Plot baseband spectrum 
    real_M_f = fourier_transform(np.real(m_t))
    save_path = "results/Modem/F_AM_baseband_spectrum.png"
    # Shift and scale for plotting
    real_M_f_shifted = np.fft.fftshift(real_M_f) * (1/len(real_M_f))
    f_shifted = np.fft.fftshift(f)
    plot_spectrum(f_shifted, real_M_f_shifted, save_path=save_path)
    print(f"AM baseband spectrum plotted and saved at {save_path}")
    # Plot passband spectrum 
    S_AM_f = fourier_transform(s_AM_t)
    save_path = "results/Modem/F_AM_passband_spectrum.png"
    # Shift and scale for plotting
    S_AM_f_shifted = np.fft.fftshift(S_AM_f) * (1/len(S_AM_f))
    f_shifted = np.fft.fftshift(f)
    plot_spectrum(f_shifted, S_AM_f_shifted, save_path=save_path)
    print(f"AM passband spectrum plotted and saved at {save_path}")
    # Compute power of AM signal
    power_AM = compute_avg_power(s_AM_t)
    print(f"Power of the AM signal: {power_AM} W")

    # G.
    # FM modulate Re(m(t))
    kf = 1 # Frequency sensitivity (Hz per unit amplitude)
    # Integrate Re(m(t)) to get phase deviation
    phase_deviation = 2 * np.pi * kf * np.cumsum(np.real(m_t)) * (1 / fs)
    s_FM_t = np.cos(2 * np.pi * fc * t + phase_deviation)
    # Plot baseband spectrum 
    # Baseband signal: exp(j*phase_deviation)
    baseband_FM = np.exp(1j * phase_deviation)
    real_M_f = fourier_transform(baseband_FM)
    save_path = "results/Modem/G_FM_baseband_spectrum.png"
    # Shift and scale for plotting
    real_M_f_shifted = np.fft.fftshift(real_M_f) * (1/len(real_M_f))
    f_shifted = np.fft.fftshift(f)
    plot_spectrum(f_shifted, real_M_f_shifted, save_path=save_path)
    print(f"FM baseband spectrum plotted and saved at {save_path}")
    # Plot passband spectrum
    S_FM_f = fourier_transform(s_FM_t)
    save_path = "results/Modem/G_FM_passband_spectrum.png"
    # Shift and scale for plotting
    S_FM_f_shifted = np.fft.fftshift(S_FM_f) * (1/len(S_FM_f))
    f_shifted = np.fft.fftshift(f)
    plot_spectrum(f_shifted, S_FM_f_shifted, save_path=save_path)
    print(f"FM passband spectrum plotted and saved at {save_path}")
    # Compute power of FM signal
    power_FM = compute_avg_power(s_FM_t)
    print(f"Power of the FM signal: {power_FM} W")