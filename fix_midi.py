import os
from mido import MidiFile, MidiTrack

input_folder = "midi_songs"
output_folder = "midi_songs_fixed"

if not os.path.exists(output_folder):
    os.makedirs(output_folder)

for file in os.listdir(input_folder):
    try:
        midi = MidiFile(os.path.join(input_folder, file))
        new_midi = MidiFile()
        for track in midi.tracks:
            new_track = MidiTrack()
            for msg in track:
                if not msg.is_meta:
                    new_track.append(msg)
            new_midi.tracks.append(new_track)
        new_midi.save(os.path.join(output_folder, file))
        print("Fixed:", file)
    except Exception as e:
        print("Failed:", file, "|", e)