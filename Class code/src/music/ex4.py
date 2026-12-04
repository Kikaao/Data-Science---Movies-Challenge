import pretty_midi
import matplotlib.pyplot as plt
import sounddevice as sd

midi = pretty_midi.PrettyMIDI("melody.mid")

for instrument in midi.instruments:
    for note in instrument.notes:
        note.pitch = min(127, note.pitch + 12)

midi.write("melody_edited.mid")

for instrument in midi.instruments:
    for note in instrument.notes:
        plt.plot(
            [note.start, note.end],
            [note.pitch, note.pitch],
            linewidth=8
        )

plt.xlabel("Time (seconds)")
plt.ylabel("MIDI Pitch")
plt.title("Piano Roll")
plt.grid()
plt.show()


audio = midi.synthesize(fs=44100)

sd.play(audio, 44100)
sd.wait()