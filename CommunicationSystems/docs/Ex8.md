# Exercise 8

**Q**  
1. Generate a random bit sequence {+-1}^N and the signal (T=1, N=8):
x(t) = sum_{i=1 to M} sum_{t=0 to NT/M} b_i[n] * psi_i(t - nT)  
y(t) = x(t) + w(t) where w(t) ~ N(0, sigma^2) is AWGN noise.  
psi_1 = a from 0 to T  
psi_2 = a from 0 to T/2 and -a from T/2 to T
psi_3 = -a from 0 to T/4, a from T/4 to T/2, -a from T/2 to 3T/4 and a from 3T/4 to T  
psi_4 = -a from 0 to T/4, a from T/4 to 3T/4 and -a from 3T/4 to T.

2. Plot spectrum of x(t).
3. Demodulate y(t) using matched filter followed by a maximum likelihood classifier.  
4. Count the number of errors for different values of sigma^2.

**A**  

1A.  
We generate a random bit sequence of length N=8, where each bit is either +1 or -1 and construct x(t) and y(t) using the basis functions and AWGN noise as described.  
Since there are four basis functions, M=4. t goes from 0 to NT/M because N bits * T duration per bit divided by M basis functions gives the total time duration of the signal.

The basis functions are plotted for visualization as follows:
![Basis_functions](../results/Digital/basis_functions.png)

2A.  
The spectrum of x(t) is plotted as follows:
![Spectrum_x_t](../results/Digital/spectrum_x_t.png)

3A.   
To demodulate y(t), we use matched filters corresponding to each basis function. The output of the matched filter is then fed into a maximum likelihood classifier to determine the transmitted bits. The decision rule is based on which matched filter output has the highest value, indicating the most likely transmitted symbol.

4A.  
We count the number of errors for different values of sigma^2 by regenerating the noise and received signal for each sigma^2, performing the demodulation, and comparing the estimated bits with the original transmitted bits. The error count is plotted against sigma^2 as follows:

![](../results/Digital/error_counts.png)
---