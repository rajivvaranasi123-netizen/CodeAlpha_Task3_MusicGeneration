import os
from mido import MidiFile

folder = "midi_songs"

files = os.listdir(folder)
print(f"Found {len(files)} MIDI files.")

for f in files:
    try:
        MidiFile(os.path.join(folder, f))
        print("OK:", f)
    except Exception as e:
        print("FAIL:", f, "|", e)