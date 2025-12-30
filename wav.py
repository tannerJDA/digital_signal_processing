import numpy as np
import matplotlib.pyplot as plt
from scipy.io import wavfile

# sample rate = samples per second (Hz)
# signal = amplitude values
sample_rate, signal = wavfile.read("audio.wav")

# If stereo, take one channel
if signal.ndim > 1:
    signal = signal[:, 0]

# -=-=- Time Domain Visualization -=-=-
time = np.arange(len(signal)) / sample_rate

plt.figure(figsize=(10, 4))
plt.plot(time, signal)
plt.title("Time Domain Signal")
plt.xlabel("Time (seconds)")
plt.ylabel("Amplitude")
plt.show()

# -=-=- Frequency Domain Visualization -=-=-

fft_values = np.fft.fft(signal)
fft_magnitude = np.abs(fft_values)

frequencies = np.fft.fftfreq(len(fft_magnitude), 1/sample_rate)

# Only take positive frequencies
positive_freqs = frequencies[:len(frequencies)//2]
positive_magnitude = fft_magnitude[:len(fft_magnitude)//2]

plt.figure(figsize=(10, 4))
plt.plot(positive_freqs, positive_magnitude)
plt.title("Frequency Domain (FFT)")
plt.xlabel("Frequency (Hz)")
plt.ylabel("Magnitude")
plt.show()