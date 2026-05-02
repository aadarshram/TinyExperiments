# Exercise 4
**Q.**
## Analog Modem (MOdulator - DEModulator)

A. Generate a message signal  m(t)=cos(2πt)+jsin(2πt)+2cos(πt)−jsin(πt). Plot the baseband spectrum and compute its power.
B. Perform QAM upconversion to a carrier frequency of 10Hz at the transmitter.
C. Perform QAM downconversion at the receiver with a local oscillator phase offset of  θ.
D. Plot the spectrum in the passband and compute its power. 
E. Plot the power of the received inphase component vs  θ.
F. Amplitude modulate (DSB-SC) the real part of m(t), plot the spectrum in baseband & passband and compute the signal power in passband. 
G. Frequency modulate the real part of m(t), plot the spectrum in baseband & passband and compute the signal power in passband.

**A.**

A. The message signal is given by:
m(t) = cos(2πt) + jsin(2πt) + 2cos(πt) − jsin(πt)

Baseband spectrum:  
![alt text](../results/Modem/A_baseband_spectrum.png)

Power of the message signal: 3.5 W

B. QAM upconversion to a carrier frequency fc:
s(t) = Re{m(t) * exp(j2πfct)} = Re(m(t)) * cos(2πfct) - j * Im(m(t)) * sin(2πfct)  
C. QAM downconversion at the receiver with a local oscillator phase offset θ:  
m_I(t) = s(t) * cos(2πfct + θ)
m_Q(t) = s(t) * sin(2πfct + θ)  
D. Spectrum in the passband:
![alt text](../results/Modem/D_passband_spectrum.png)
Power of the passband signal: 1.75 W  
E. Power of the received in-phase component vs θ:
![alt text](../results/Modem/E_received_power_vs_theta.png)
F. Amplitude modulation (DSB-SC) of the real part of m(t):  
s_AM(t) = Re(m(t)) * cos(2πfct)  
Baseband spectrum:
![alt text](../results/Modem/F_AM_baseband_spectrum.png)
Passband spectrum:
![alt text](../results/Modem/F_AM_passband_spectrum.png)
Power of the AM signal: 1.25 W  
G. Frequency modulation of the real part of m(t):  
s_FM(t) = cos(2πfct + 2πkf * ∫Re(m(t))dt)  
Baseband spectrum:  
![alt text](../results/Modem/G_FM_baseband_spectrum.png)
Passband spectrum:
![alt text](../results/Modem/G_FM_passband_spectrum.png)
Power of the FM signal: 0.5 W
