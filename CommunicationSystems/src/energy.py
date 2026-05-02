"""
Computes ESD and Cumulative Energy of signal.
"""
# Imports
import numpy as np
import matplotlib.pyplot as plt

from src.utils import compute_ESD

def plot_energy_density(energy_density, f):
    """
    Compute the energy density (Energy Spectral Density) of the signal from its spectrum X(f)
    """
    
    plt.figure(figsize=(10, 6))
    plt.plot(f, energy_density)
    # Plot 3dB line at half the max energy
    plt.axhline(y=energy_density.max()/2, color='r', linestyle='--', label='-3 dB Line')
    # Mark frequency at which energy density drops by 3dB
    idx_3db = np.argmin(np.abs(energy_density - energy_density.max()/2)) # Gets -ve freq
    plt.plot(f[idx_3db], energy_density[idx_3db], 'go', markersize=8, label=f'-3 dB at f={f[idx_3db]:.2f}Hz')
    # +ve freq
    plt.plot(-f[idx_3db], energy_density[idx_3db], 'go', markersize=8, label=f'-3 dB at f={-f[idx_3db]:.2f}Hz')
    plt.legend()
    plt.title('Energy Spectral Density of the Signal')
    plt.xlabel('Frequency (Hz)')
    plt.ylabel('Energy Density |X(f)|^2')
    plt.grid()
    plt.savefig('results/energy_spectral_density.png')
    plt.show()

def compute_cumulative_energy(energy_density, f, bandwidth):
    """
    Compute the cumulative energy of the signal from its spectrum X(f)
    """
    cum_energy = np.zeros(len(bandwidth))
    for i, bw in enumerate(bandwidth):
        # Compute energy from -bandwidth to +bandwidth
        freq_indices = np.where((f >= -bw) & (f <= bw))
        cum_energy[i] = np.trapezoid(energy_density[freq_indices], f[freq_indices])
    return cum_energy

def plot_cum_energy(frequencies, energy):
    """
    Plot energy as function of bandwidth. For each frequency f, energy is computed from -f to f.

    Plot energy in both normal and dB scale.
    """
    # Convert energy to dB scale
    energy_db = 10 * np.log10(energy + 1e-12)

    plt.figure(figsize=(10, 6))
    plt.plot(frequencies, energy, label='Energy E')
    
    # Mark point at x=1
    idx = np.argmin(np.abs(frequencies - 1))
    y_at_1 = energy[idx]
    plt.plot(1, y_at_1, 'ro', markersize=8, label=f'E at BW=1Hz: {y_at_1:.2e}')
    
    plt.title('Energy of the Signal as a Function of Bandwidth')
    plt.xlabel('Bandwidth (Hz)')
    plt.xticks(np.arange(min(frequencies), max(frequencies) + 1, 1))
    plt.ylabel('Energy E')
    plt.legend()
    plt.grid()
    plt.savefig('results/cum_energy_vs_bandwidth.png')
    plt.show()

    # Plot db scale
    plt.figure(figsize=(10, 6))
    # Mark point at x=1
    idx = np.argmin(np.abs(frequencies - 1)) 
    y_at_1 = energy_db[idx]
    plt.plot(1, y_at_1, 'ro', markersize=8, label=f'E at BW=1Hz: {y_at_1:.2e}')
    plt.plot(frequencies, energy_db, label='Energy E (dB)')
    # Plot 90% bandwidth line
    total_energy = energy[-1]
    energy_90 = 0.9 * total_energy
    energy_90_db = 10 * np.log10(energy_90 + 1e-12)
    plt.axhline(y=energy_90_db, color='r', linestyle='--', label='90% of Total Energy')
    # Mark frequency at which 90% energy is achieved
    idx_90 = np.argmin(np.abs(energy - energy_90))
    plt.plot(frequencies[idx_90], energy_db[idx_90], 'go', markersize=8, label=f'90% Energy at BW={frequencies[idx_90]:.2f}Hz')
    plt.title('Cumulative Energy of the Signal as a Function of Bandwidth')
    plt.xlabel('Bandwidth (Hz)')
    plt.xticks(np.arange(min(frequencies), max(frequencies) + 1, 1))
    plt.ylabel('Cumulative Energy E (dB)')
    plt.legend()
    plt.grid()
    plt.savefig('results/cum_energy_vs_bandwidth_db.png')
    plt.show()

if __name__ == "__main__":

    # Signal
    from src.utils import indicator_signal, fourier_transform
    
    # Params
    t = np.linspace(-5, 5, 1000)
    f = np.linspace(-15, 15, 1000)
    bandwidth = np.linspace(0, 10, 1000)

    # Signal
    x_t = indicator_signal(t, amplitude=1, min_val=-0.5, max_val=0.5)

    # Compute the spectrum
    X_f_rect = fourier_transform(x_t, t, f)

    # Compute ESD
    energy_density = compute_ESD(X_f_rect)

    # Plot the energy spectral density
    plot_energy_density(energy_density, f)

    # Compute the cumulative energy as function of bandwidth. For each frequency f, energy is computed from -f to f.
    cum_energy = compute_cumulative_energy(energy_density, f, bandwidth)

    # Plot the energy vs bandwidth
    plot_cum_energy(bandwidth, cum_energy)