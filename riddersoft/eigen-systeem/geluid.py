"""Stem met rustpauzes plus zachte muziek: python3 geluid.py <stem.mp3> <uit.wav>"""
import os, subprocess, sys
import numpy as np
R, DUUR = 48000, 42
MUZIEK = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../music/track.mp3")
PAUZES = [(5.36, .5), (12.42, .5), (19.86, .5), (24.76, .4), (27.32, .7), (32.6, .5)]  # (tijd in opname, extra stilte)


def lees(pad, kanalen):
    ruw = subprocess.run(["ffmpeg", "-v", "error", "-i", pad, "-f", "f32le", "-ac", str(kanalen), "-ar", str(R), "-"], capture_output=True, check=True).stdout
    return np.frombuffer(ruw, np.float32).reshape(-1, kanalen)


stem, uit, bron, doel = lees(sys.argv[1], 1), np.zeros((DUUR * R, 2), np.float32), 0, int(.25 * R)
for tijd, stil in PAUZES + [(len(stem) / R, 0)]:
    deel = stem[bron:int(tijd * R)].copy()
    rand = np.linspace(0, 1, 480, dtype=np.float32)[:, None]
    deel[:480] *= rand
    deel[-480:] *= rand[::-1]
    deel = deel[:len(uit) - doel]
    uit[doel:doel + len(deel)] += deel
    bron, doel = int(tijd * R), doel + len(deel) + int(stil * R)
muziek = lees(MUZIEK, 2)[:DUUR * R].copy()
t = np.arange(len(muziek)) / R
vol = np.interp(t, [0, .4, 36.5, 39.5, 41.8, 42], [0, .13, .13, .22, 0, 0]).astype(np.float32)[:, None]
uit += muziek * vol
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(R), "-ac", "2", "-i", "-", "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", str(R), sys.argv[2]], input=uit.tobytes(), check=True)
