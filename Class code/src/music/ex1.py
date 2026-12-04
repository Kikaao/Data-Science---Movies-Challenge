import numpy as np
import matplotlib.pyplot as plt
import sounddevice as sd

fs = 44100 # how many audio samples are generated or played per second. sampling rate
duration = 2
frequency = 440  # A4
amplitude = 0.5

t = np.linspace(0, duration, int(fs * duration), endpoint=False)
audio = amplitude * np.sin(2 * np.pi * frequency * t)

sd.play(audio, fs)
sd.wait()

plt.plot(t[:500], audio[:500])
plt.title("Musical Note A4 - 440 Hz")
plt.xlabel("Time (seconds)")
plt.ylabel("Amplitude")
plt.grid()
plt.show()