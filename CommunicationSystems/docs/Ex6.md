# Exercise 6

**Q.** Passband sampling  

A. Sample the spectrum of the signal generated in 1.B when it is sampled at 2, 3, 4, 5, 6 Hz
B. Generate the plot (fs/B vs fmax/B) of allowed passband sampling frequencies 

**A.**  

A.
The signal generated in 1.B is a QAM upconverted message:
fc = 10Hz and m(t) = cos(2*pi*t) + jsin(2*pi*t) + 2cos(pi*t) - jsin(pi*t).

A passband signal can be sampled at a lower rate than the Nyquist rate but must satisfy 2fmax/k <= fs <= 2fmin/k for some integer k, where fmax and fmin are the maximum and minimum frequencies in the signal spectrum. Loosely, fs must be atleast twice the bandwidth of the signal. 

Based on this, we observe the sampled spectrum for fs = 2, 3, 4, 5, 6 Hz as follows:
![Sampled Spectra](../results/Passband_Sampling/sampled_spectrum_subplots.png)


B.  
As discussed previously, the allowed passband sampling frequencies must satisfy 2fmax/k <= fs <= 2fmin/k for some integer k. Iterating over k, one gets a range of allowed fs values. 

Plotting them as fs/B vs fmax/B, we get the following plot:
![Allowed Passband Sampling Frequencies](../results/Passband_Sampling/allowed_sampling_frequencies.png)

---