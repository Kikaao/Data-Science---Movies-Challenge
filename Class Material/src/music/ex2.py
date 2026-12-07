import pretty_midi

midi = pretty_midi.PrettyMIDI()

piano = pretty_midi.Instrument(program=0)

notes = [60, 62, 64, 65, 67, 69, 71, 72]

for i, pitch in enumerate(notes):
    note = pretty_midi.Note(
        velocity=100,
        pitch=pitch,
        start=i * 0.5,
        end=(i + 1) * 0.5
    )
    piano.notes.append(note)

midi.instruments.append(piano)

midi.write("melody.mid")