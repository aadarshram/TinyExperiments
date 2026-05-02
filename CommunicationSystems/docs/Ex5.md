
# Exercise 5

# TO BE FINISHED 

**Q.** Understanding Noise  

A. Generate complex AWGN with zero mean and variance 1. Plot its histogram, autocorrelation and PSD.  
B. Pass this through an ideal LPF of cutoff 1Hz. For the output, plot histogram, autocorrelation and PSD.  
C. Add this noise to the passband signal generated in 1.F and 1.G, and AM/FM demodulate this noisy signal using a coherent demodulator/PLL.  
D. Plot the error in demodulation  ∑_t |m(t) − m_demod(t)|^2 vs the noise variance. Which modulation is better?
  
**A**  
A. 
We assume AWGN (Additive White Gaussian Noise). Given, mu=0 and sigma^2=1.   
- The histogram will follow the standard normal distribution ~ N(0, I).  
![Histogram of AWGN](../results/Noise/A_histogram.png)

- The autocorrelation, R_N(t1, t2) = E[N(t1)N(t2)] can be calculated as follows:  
R_N(t1, t2) = E[N(t1)N(t2)] = E[N(t1)]E[N(t2)] + Cov(N(t1), N(t2))  
Since the noise is white, the covariance is zero for t1 != t2, and equals sigma^2(=1) for t1 = t2 (Cov(N(ti), N(tj)) = I[i,j] = delta_ij). Therefore,    
R_N(t1, t2) = sigma^2(=1) * delta(t1 - t2).  

![Autocorrelation of AWGN](../results/Noise/A_autocorrelation.png)

- The Power Spectral Density (PSD) can be derived as the Fourier transform of the autocorrelation function. For white noise, PSD = FT{R_N(t1, t2)} = sigma^2(=1) for all frequencies (constant).  

![PSD of AWGN](../results/Noise/A_PSD.png)

B.  
Passing the noise through ideal LPF will make it coloured.  
- The histogram will still be Gaussian, but the variance will be reduced due to filtering. It can be calculated via convolution of the noise with the impulse response of the LPF since we simulate a sample of the noise.
![Histogram of filtered noise](../results/Noise/B_histogram.png)    
- The autocorrelation is plotted as follows:
![Autocorrelation of filtered noise](../results/Noise/B_autocorrelation.png)
- The PSD will be zero for frequencies outside the LPF cutoff. The autocorrelation and PSD can be intuitively verified comparing against results of a rectangular pulse and its sinc function Fourier transform.
![PSD of filtered noise](../results/Noise/B_PSD.png)

C.  
The noise is upconverted to passband and added to the passband signal. The noisy signal is then demodulated using a coherent demodulator/PLL. The error in demodulation can be calculated as ∑_t |m(t) − m_demod(t)|^2, where m(t) is the original message signal and m_demod(t) is the demodulated signal. The error will depend on the noise variance and the modulation scheme used. Generally, FM is more robust to noise compared to AM, so we expect the error for FM to be lower than that for AM at higher noise variances. Observation in part D.

D.  
NOT CORRECT YET. VERIFY.  
The error in demodulation as a function of noise variance is plotted:  
![Error vs Noise Variance](../results/Noise/D_demodulation_error.png)

---