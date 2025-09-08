import os
import random
from mido import MidiFile, MidiTrack

input_folder = "midi_songs"
output_folder = "output"

if not os.path.exists(output_folder):
    os.makedirs(output_folder)

files = [f for f in os.listdir(input_folder) if f.endswith(".mid")]

if not files:
    print("No MIDI files found!")
    exit()

file = random.choice(files)
midi = MidiFile(os.path.join(input_folder, file))
new_midi = MidiFile()

for track in midi.tracks:
    new_track = MidiTrack()
    for msg in track:
        if not msg.is_meta:
            if msg.type in ["note_on", "note_off"]:
                msg.note = (msg.note + random.randint(-2, 2)) % 128
            new_track.append(msg)
    new_midi.tracks.append(new_track)

output_file = os.path.join(output_folder, "generated_song.mid")
new_midi.save(output_file)

print(f"✅ Music generated! Saved as {output_file}")