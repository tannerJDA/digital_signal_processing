import numpy as np
from scipy.io.wavfile import write

# Parameters
sample_rate = 44100   # Hz
duration = 3          # seconds
frequency = 440       # Hz (A note)
amplitude = 0.5       # Volume (0 to 1)

# Time array
t = np.linspace(0, duration, int(sample_rate * duration), endpoint=False)

# Generate sine wave
signal1 = amplitude * np.sin(2 * np.pi * frequency * t)

signal2 = .6 * np.sin(2 * np.pi * 336 * t)

signal = signal1 + signal2

# Convert to 16-bit PCM format
signal_int16 = np.int16(signal * 32767)

# Save WAV file
write("audio.wav", sample_rate, signal_int16)

print("audio.wav generated successfully!")
