# Exercise 3

**Q.** 
## On Frequency Modulation (FM) for single-tone signal
Consider the message signal m(t) = A_m cos(w_m t). Recall that we approximate the bandwidth of this signal as B.W = 2(β + 1) f_m considering truncated fourier series upto n0 = β + 1 such that it captures 99% of the signal. Compute the cumulative energy of the signal as a function of the maximum index of the series and find n0. Plot the energy curve and mark the point.

Given this approximation, compute and plot the spectrum of the FM message signal.

**A.**

A frequency modulated signal (FM) is carrier signal whose frequency is varied according to the message:
w(t) = w_c + k_f m(t)
where w_c is the carrier frequency and m(t) is the message signal. The modulated signal can be expressed as:
s(t) = A_c cos(w_c t + k_f ∫ m(τ) dτ)
where A_c is the amplitude of the carrier signal. The term k_f ∫ m(τ) dτ is called the phase deviation, and it represents the amount by which the phase of the carrier signal is modulated by the message signal. The frequency deviation is given by Δf = k_f A_m, where A_m is the amplitude of the message signal. The modulation index is defined as β = Δf / f_m, where f_m is the frequency of the message signal.

Consider a single tone message signal m(t) = A_m cos(w_m t).
The modulated signal can be expressed as:
s(t) = A_c cos(w_c t + β sin(w_m t))
where β = k_f A_m / w_m is the modulation index. 

We write this in the complex exponential form:
s(t) = A_c Re{e^(j(w_c t + β sin(w_m t)))} = A_c Re{e^(j w_c t) e^(j β sin(w_m t))}

To analyze the spectrum of this signal:
- e^(j w_c t) corresponds to frequency shift to +- f_c
- e^(j β sin(w_m t)) is a periodic signal.

We express the latter as a fourier series:
e^(j β sin(w_m t)) = Σ C_n e^(j n w_m t)
where C_n are the Fourier coefficients given by:
C_n = (1/T) ∫ e^(j β sin(w_m t)) e^(-j n w_m t) dt over one period T = 2π/w_m.

The Bessel function of first kind, J_n(β) is defined as:
J_n(β) = (1/2π) ∫ e^(j β sin(θ) - j n θ) dθ from 0 to 2π.

Thus,
C_n = J_n(β)

As it turns out, J_n(β) decreases as n increases, and for large n, J_n(β) approaches zero. This means that the spectrum of the FM signal consists of a finite number of significant sidebands around the carrier frequency, and the number of significant sidebands depends on the modulation index β. This helps us approximate the FM spetrum as bandlimited.

Let n = n0 be such that the total energy of signal truncated to n0 is 99% of the total energy of the original signal:
Σ |J_n(β)|^2 for n = -n0 to n0 = 0.99 Σ |J_n(β)|^2 for n = -∞ to ∞

From Carson's rule:
n0 = β + 1

Thus, the bandwidth of the FM signal can be approximated as:
BW = ((f_c + n0 f_m) - (f_c - n0 f_m)) = 2 n0 f_m = 2 (β + 1) f_m

For:
m(t) = A_m cos(w_m t)
and 
A_c = 1  # Carrier amplitude
A_m = 1  # Message amplitude
w_c = 2 * np.pi * 1000  # Carrier frequency
w_m = 2 * np.pi * 100  # Message frequency
k_f = 2 * np.pi * 100 # rad/s per unit amplitude of m(t)

n0 = beta + 1 => BW = 400 Hz (via Carson's rule)
BW = 400 Hz via Bessel function appxoimation (99% power)

**Power Contribution VS order of Fourier series expansion of e^(jbeta sin(w_m t))**:
![alt text](../results/Power_FM_bandwidth.png)

**Cumulative power and 99% order":
![alt text](../results/Cumulative_Power_FM_bandwidth.png)