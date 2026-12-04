""""

pitch, frequency musical note
#  69,  440 Hz,  A4 LA

"""


import pretty_midi as pm

pitch = 69


frequency = pm.note_number_to_hz(pitch)
note_name = pm.note_number_to_name(pitch)

print("Pitch:", pitch)
print("Frequency:", frequency)
print("Note name:", note_name)




note = pm.Note(
    pitch=69,
    velocity=80,
    start=0.0,
    end=2.0
)

# Extract musical properties
name = pm.note_number_to_name(note.pitch)
frequency = pm.note_number_to_hz(note.pitch)
duration = note.end - note.start