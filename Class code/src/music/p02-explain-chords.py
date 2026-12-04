"""
playing notes at the same tome
chords

"""


import pretty_midi as pm
import sounddevice as sd
import numpy as np
import matplotlib.pyplot as plt

midi = pm.PrettyMIDI()
piano = pm.Instrument(program=0)

# First note: C4
note1 = pm.Note(
    pitch=60,
    velocity=80,
    start=0,
    end=1
)

# Second note: D4
note2 = pm.Note(
    pitch=62,
    velocity=80,
    start=0,
    end=1
)

# Combine the notes
piano.notes.extend([note1, note2])
midi.instruments.append(piano)

# Save MIDI
midi.write("two_notes.mid")

# Sampling frequency
fs = 44100

# Synthesize each note separately
piano1 = pm.Instrument(program=0)
piano1.notes.append(note1)

piano2 = pm.Instrument(program=0)
piano2.notes.append(note2)

audio1 = piano1.synthesize(fs=fs)
audio2 = piano2.synthesize(fs=fs)

# Superposition
audio = audio1 + audio2

# Normalize to avoid clipping
audio = audio / np.max(np.abs(audio))

# Time axis
t = np.arange(len(audio)) / fs

# Note names and frequencies
name1 = pm.note_number_to_name(note1.pitch)
name2 = pm.note_number_to_name(note2.pitch)

f1 = pm.note_number_to_hz(note1.pitch)
f2 = pm.note_number_to_hz(note2.pitch)

print(f"Note 1: {name1}, {f1:.2f} Hz")
print(f"Note 2: {name2}, {f2:.2f} Hz")

# # Play combined sound
# sd.play(audio, fs)
# sd.wait()





# ---------------------------------------
# Graph 1: First note
# ---------------------------------------
plt.figure()
plt.plot(t, audio1)
plt.xlim(0, 0.05)
plt.title(f"Note 1: {name1} - {f1:.2f} Hz")
plt.xlabel("Time (s)")
plt.ylabel("Amplitude")
plt.grid()

# ---------------------------------------
# Graph 2: Second note
# ---------------------------------------
plt.figure()
plt.plot(t, audio2)
plt.xlim(0, 0.05)
plt.title(f"Note 2: {name2} - {f2:.2f} Hz")
plt.xlabel("Time (s)")
plt.ylabel("Amplitude")
plt.grid()

# ---------------------------------------
# Graph 3: Combined waveform
# ---------------------------------------
plt.figure()
plt.plot(t, audio)
plt.xlim(0, 0.1)
plt.title("Combined waveform")
plt.xlabel("Time (s)")
plt.ylabel("Amplitude")
plt.grid()

# ---------------------------------------
# Graph 4: Frequency spectrum (FFT)
# ---------------------------------------
spectrum = np.abs(np.fft.rfft(audio))
frequencies = np.fft.rfftfreq(len(audio), 1 / fs)

plt.figure()
plt.plot(frequencies, spectrum)
plt.xlim(0, 600)

plt.axvline(f1, linestyle="--", label=name1)
plt.axvline(f2, linestyle="--", label=name2)

plt.title("Frequency spectrum")
plt.xlabel("Frequency (Hz)")
plt.ylabel("FFT magnitude")
plt.legend()
plt.grid()

# ---------------------------------------
# Graph 5: MIDI piano roll
# ---------------------------------------
plt.figure()

for note in piano.notes:
    plt.barh(
        y=note.pitch,
        width=note.end - note.start,
        left=note.start,
        height=0.7
    )

plt.yticks(
    [note1.pitch, note2.pitch],
    [name1, name2]
)

plt.title("MIDI Piano Roll")
plt.xlabel("Time (s)")
plt.ylabel("Musical note")
plt.grid()

plt.show()