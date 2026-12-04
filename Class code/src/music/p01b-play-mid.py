"""

"""

import pretty_midi as pm
import sounddevice as sd


file = rf"src\music\KV331_3_RondoAllaTurca.mid"
# Load MIDI file
midi = pm.PrettyMIDI(file)

# Sampling frequency
fs = 44100

# Convert MIDI instructions to an audio waveform
audio = midi.synthesize(fs=fs)

# Play audio
sd.play(audio, fs)
sd.wait()