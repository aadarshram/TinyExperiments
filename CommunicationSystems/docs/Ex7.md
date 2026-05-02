# Exercise 7

**Q.** Understanding Quantization

1. Generate x(t) = acos(2*pi*t) + bcos(3*t) on t belongs to [0,6]
2. Sample it at Fs = k * Nyquist rate, k belongs to {1, 2, 4, 8}
3. Quantize with a uniform quantizer of bits b belongs to {1, 2, 4, 8, 12}
Plot average quantization error and SQNR as a function of k and b

**A.**  

1A. 
The signal is given by x(t) = acos(2*pi*t) + bcos(3*t).
Assume a=4.9 and b=5 (the choice is arbitrary however these values ensure visible difference in the quantization error for different levels and sampling frequencies).

2A.
The Nyquist rate is 2 * fmax, where fmax is the maximum frequency component in the signal. The signal has frequency components at 1 Hz (from acos(2*pi*t)) and 3/(2*pi) Hz (from bcos(3*t)). Therefore, fmax = 1 Hz, and the Nyquist rate is 2 Hz.
The sampling frequencies for k = {1, 2, 4, 8} are Fs = {2, 4, 8, 16} Hz.

3A.
To quantize the sampled signal, we can use a uniform quantizer. The quantization step size (delta) can be calculated as:
delta = (x_max - x_min) / (2^b)
where x_max and x_min are the maximum and minimum values of the signal, and b is the number of bits for quantization.
The average quantization error can be calculated as the mean squared error between the original signal and the quantized signal.
The Signal-to-Quantization-Noise Ratio (SQNR) can be calculated as:
SQNR = 10 * log10(P_signal / P_noise)
where P_signal is the power of the original signal and P_noise is the power of the quantization noise (which can be approximated as the mean squared quantization error).

The average quantization error and SQNR as function of k and b results as follows:

![Quantization Error and SQNR](../results/Quantization/quantization_error_SQNR.png)
---