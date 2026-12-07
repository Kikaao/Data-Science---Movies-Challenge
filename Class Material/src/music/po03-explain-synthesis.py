"""
musical synthesis

"""

import pretty_midi as pm
import sounddevice as sd

# Composition parameters
bpm = 120
beat = 60 / bpm
measures = 30
measure_duration = 4 * beat

# Create MIDI composition
midi = pm.PrettyMIDI(initial_tempo=bpm)

# Time signature and musical key
midi.time_signature_changes.append(
    pm.TimeSignature(4, 4, 0)
)

midi.key_signature_changes.append(
    pm.KeySignature(0, 0)  # C major
)

# Define instruments
melody = pm.Instrument(program=0, name="Melody")
harmony = pm.Instrument(program=0, name="Harmony")
bass = pm.Instrument(program=32, name="Bass")

# Define chords
chords = {
    "C":  [60, 64, 67],
    "Am": [57, 60, 64],
    "F":  [53, 57, 60],
    "G":  [55, 59, 62]
}

# Define bass notes
bass_notes = {
    "C":  36,
    "Am": 33,
    "F":  41,
    "G":  43
}

# Define melodic patterns
melodies = {
    "C":  [72, 76, 79, 76],
    "Am": [69, 72, 76, 72],
    "F":  [69, 72, 77, 72],
    "G":  [71, 74, 79, 74]
}

# Chord progression
progression = ["C", "Am", "F", "G"]

# Create composition
for measure in range(measures):

    start = measure * measure_duration

    chord = progression[measure % 4]

    # End the composition with C major
    if measure == measures - 1:
        chord = "C"

    # -----------------------------------
    # Harmony: simultaneous notes
    # -----------------------------------
    for pitch in chords[chord]:

        harmony.notes.append(
            pm.Note(
                pitch=pitch,
                velocity=55,
                start=start,
                end=start + measure_duration
            )
        )

    # -----------------------------------
    # Melody: four consecutive notes
    # -----------------------------------
    for i, pitch in enumerate(melodies[chord]):

        melody.notes.append(
            pm.Note(
                pitch=pitch,
                velocity=[90, 75, 85, 70][i],
                start=start + i * beat,
                end=start + (i + 1) * beat
            )
        )

    # -----------------------------------
    # Bass: two notes per measure
    # -----------------------------------
    for i in range(2):

        bass.notes.append(
            pm.Note(
                pitch=bass_notes[chord],
                velocity=70,
                start=start + i * 2 * beat,
                end=start + (i + 1) * 2 * beat
            )
        )

# Add instruments to MIDI
midi.instruments.extend([melody, harmony, bass])

# Save composition
midi.write("composition_60_seconds.mid")

# Display information
print("Duration:", midi.get_end_time(), "seconds")
print("Instruments:", len(midi.instruments))
print("Melody notes:", len(melody.notes))
print("Harmony notes:", len(harmony.notes))
print("Bass notes:", len(bass.notes))

# Synthesize audio
fs = 44100
audio = midi.synthesize(fs=fs)

# Play composition
sd.play(audio, fs)
sd.wait()