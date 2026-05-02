# Exercise 1

**Q.**
## Spectrum of a Signal

Compute the spectrum of a given signal (here, I_[-0.5, 0.5] where I denotes the indicator function) using fourier transform. Plot the time domain signal and its corresponding frequency spectrum (both real and imag parts).

## Spectral Density of a signal

Given a signal (here, I_[-0.5, 0.5]), compute its energy spectral density (ESD) and cumulative energy as a function of bandwidth. Plot the ESD marking the 3dB bandwidth and the cumulative energy marking the 90% bandwidth.

**A.**

The frequency spectrum (X(f)) of a given signal x(t) is computed by taking its fourier transform - X(f) = ∫ x(t) * e^(-j2πft) dt from -∞ to ∞.

The rectangular pulse of ampltude 1 and range -0.5 to 0.5 can be represented via the indicator function I_[-0.5, 0.5]. The fourier transform of this signal results in a sinc signal across frequency with a peak of 1 at f = 0.

**Rectangular pulse signal**:
![alt text](../results/time_domain_signal.png)

**Corresponding spectrum**:
![alt text](../results/spectrum.png)

The energy spectral density indicates the distribution of energy as a function of frequency. We know that energy of a signal x(t) is:
Ex = ∫ |x(t)|^2 dt from -∞ to ∞.

From **Parseval's theorem**,
∫ |x(t)|^2 dt from -∞ to ∞ = ∫ |X(f)|^2 df from -∞ to ∞

Thus, ESD is simply |X(f)|^2

Cumulative energy is then, ∫ |X(f)|^2 df from -b to b for each bandwidth value b.

**Energy Density Spectrum of rect pulse**:
![alt text](../results/energy_spectral_density.png)

**Cumulative Energy as a function of bandwidth**:
![alt text](../results/cum_energy_vs_bandwidth.png)
![alt text](../results/cum_energy_vs_bandwidth_db.png)


**Some observations**:
* Spectrum of a conjugate symmetric signal is purely real.
* Spectrum of a pulse is a sinc.
---
---