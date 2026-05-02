"""
This code finds the bandwidth of an FM signal via approximation of truncated fourier series contributing to 99% of total power of the signal.
"""

# Imports 
import numpy as np
import matplotlib.pyplot as plt

if __name__ == "__main__":
    # Params
    t = np.linspace(0, 1, 1000)  # Time vector

    # m(t) = A_m cos(w_m t)
    # Modulated signal s(t) = A_c cos(w_c t + beta sin(w_m t))
    # beta = k_f A_m / w_m is the modulation index
    # To analyze the spectrum:
    # s(t) = 0.5 * A_c * {exp(j(w_c t + beta sin(w_m t))) + exp(-j(w_c t + beta sin(w_m t)))}
    # = 0.5 * A_c * {exp(j w_c t) * exp(j beta sin(w_m t)) + exp(-j w_c t) * exp(-j beta sin(w_m t))}
    # The term exp(j beta sin(w_m t)) can be expanded using the Jacobi-Anger expansion:
    # exp(j beta sin(w_m t)) = sum_{n=-∞}^{∞} J_n(beta) * exp(j n w_m t)
    # where J_n(beta) are the Bessel functions of the first kind.
    # To approximate the bandwidth consider n=-n0 to n0 s.t sum_{n=-n0}^{n0} J_n(beta)^2 >= 0.99 * sum_{n=-∞}^{∞} J_n(beta)^2: i.e approximates 99% of the total power of the signal.
    
    # Define
    A_c = 5  # Carrier amplitude
    A_m = 1  # Message amplitude
    w_c = 2 * np.pi * 1000  # Carrier frequency
    w_m = 2 * np.pi * 100  # Message frequency
    k_f = 2 * np.pi * 100 # rad/s per unit amplitude of m(t)
    beta = k_f * A_m / w_m  # Modulation index
    # Expected bandwidth can be approximated using Carson's rule: BW = 2 * (delta_f + f_m) where delta_f = k_f * A_m is the frequency deviation
    delta_f = k_f * A_m / (2 * np.pi)  # Convert to Hz
    carson_bandwidth = 2 * (delta_f + w_m / (2 * np.pi))  # Convert w_m to Hz
    print(f"Estimated bandwidth using Carson's rule: {carson_bandwidth:.2f} Hz")

    # Estimate using Bessel functions

    from scipy.special import jn
    n_max = 20  # Maximum order of Bessel functions to consider
    assert n_max > beta + 1, "n_max should be greater than the expected bandwidth in terms of sideband order."

    # Since FM signal is real -> fourier series is conjugate symmetric -> power contribution of positive and negative sidebands are the same -> we can consider only positive sidebands and multiply by 2 (except for n=0)

    orders = np.arange(0, n_max + 1) # upper limit is exclusive
    powers= []
    for n in orders:
        if n==0:
            power = jn(n, beta) ** 2
        else:
            power = 2 * jn(n, beta) ** 2  # Account for both positive and negative n
        powers.append(power)
    powers = np.array(powers)
    total_power = np.sum(powers)
    cumulative_power = np.cumsum(powers)
    # Find the bandwidth that contributes to 99% of total power
    bandwidth_index = np.where(cumulative_power >= 0.99 * total_power)[0][0]
    bandwidth = 2 * bandwidth_index * w_m / (2 * np.pi)  # Convert to Hz
    print(f"Estimated bandwidth of the FM signal: {bandwidth:.2f} Hz")

    # Plot the power contributions 
    plt.bar(orders, powers)
    plt.xlabel('Sideband Order (n)')
    plt.ylabel('Power Contribution')
    plt.title('Power Contribution of Bessel Functions in FM Spectrum')
    plt.grid()
    plt.savefig('results/Power_FM_bandwidth.png')
    plt.show()

    # Plot the cumulative power
    plt.plot(orders, cumulative_power, color='red', label='Cumulative Power')
    plt.axhline(0.99 * total_power, color='green', linestyle='--', label='99% Power Threshold')
    # Mark the bandwidth point
    plt.axvline(bandwidth_index, color='blue', linestyle='--', label=f'Bandwidth index: {bandwidth_index}, Point: {bandwidth:.2f} Hz')
    plt.legend()
    plt.grid()
    plt.savefig('results/Cumulative_Power_FM_bandwidth.png')
    plt.show()
