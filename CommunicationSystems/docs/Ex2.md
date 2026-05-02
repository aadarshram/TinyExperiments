# Exercise 2

**Q.** 
## Upconversion
Generate a baseband signal by taking inverse fourier transform of X(f) given and upconvert it to fc = 10Hz. Compute for X(f) = I_[-0.5, 0.5] and for:

X(f) = (f + 1) from -1 Hz to 0Hz and I_[0, 1] from 0 to 1 Hz. Plot the upconverted signal in time and frequency domain. The upconverted signal should look like Amplitude Shift Keying.

## Downconversion
Downconvert the previously upconverted signal using both a coherant oscillator and one phase shifted by pi/10.


**A.**

The message signal x(t) can be found from its spectrum via inverse fourier transform. The upconversion process shifts the frequency spectrum to a carrier frequency fc by:  
y(t) = x_r(t).cos(2pifct) - x_i(t).sin(2pifct)

For signal 1: X(f) = I_[-0.5, 0.5]

**Message signal:**
![alt text](../results/baseband_signal1.png)

**Upconverted signal:**
![alt text](../results/passband_signal1.png)

**Downconverted signal:**
![alt text](../results/downconverted_baseband_signal1.png)

* With offset = pi/10:
![alt text](../results/downconverted_baseband_signal_with_phase_offset1.png)

For signal 2: X(f) = (f + 1) from -1 Hz to 0Hz and I_[0, 1] from 0 to 1 Hz

**Message signal:**
![alt text](../results/baseband_signal2.png)

**Upconverted signal:**
![alt text](../results/passband_signal2.png)

**Downconverted signal:**
![alt text](../results/downconverted_baseband_signal2.png)

* With offset = pi/10:
![alt text](../results/downconverted_baseband_signal_with_phase_offset2.png)


**Some Observations**:
* Conjugate symmetric baseband signal has real spectrum.
* For real baseband signal, upconversion creates two spectrum copies at fc and -fc. In time-domain, one notices the message as an envelope over the carrier signal. Since, the message is not a positive signal, we notice **phase reversal** in the passband signal. This is noticable in the passband signal plots close to the zero crossings. In the frequency domain, this corresponds to a flip (mirror image) of the spectrum (noticable for signal 2; signal 1 spectrum is symmetric).
* Reconstruction of spectrum leads to Gibb's phenomena at the discontinuities.
* The offset in oscillator can lead to significantly different results as observed for both signals. The effect can be represented as a rotation of the reconstructed baseband signal by the offset. As a check, if the offset is pi/2 then the real and complex parts exchange:
    ![alt text](../results/downconverted_baseband_signal_with_phase_offset_new.png)