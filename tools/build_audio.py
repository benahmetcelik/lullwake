"""Builds the 8 alarm loops, 4 task pad tones and 3 ramped ring files from recorded CC0 instrument samples
(game-assets, VSCO 2 CE). Nothing is synthesised: the script only places recorded notes in time, fades and sets levels.
Needs: pip install soundfile numpy."""
import math, os
import numpy as np
import soundfile as sf

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
PACK = os.path.join(ROOT, '..', 'game-assets', 'Audio', 'VersilianStudios_vsco2-ce-instruments')
OUT = os.path.join(ROOT, 'assets', 'audio')
SR = 22050

def load(name):
    x, sr = sf.read(os.path.join(PACK, name + '.ogg'), dtype='float64', always_2d=True)
    x = x.mean(axis=1)
    # 44.1 kHz -> 22.05 kHz: average sample pairs (a simple low-pass + decimation).
    assert sr == 2 * SR, (name, sr)
    x = x[:len(x) // 2 * 2].reshape(-1, 2).mean(axis=1)
    start = int(np.argmax(np.abs(x) > 0.02 * np.abs(x).max()))
    x = x[max(0, start - 40):]
    return x / np.abs(x).max()

def fade(x, secs_in=0.003, secs_out=0.25):
    a, b = int(secs_in * SR), int(secs_out * SR)
    x = x.copy()
    x[:a] *= np.linspace(0, 1, a)
    x[-b:] *= np.linspace(1, 0, b)
    return x

def phrase(notes, length=6.0):
    """notes: (start seconds, sample, gain)"""
    buf = np.zeros(int(length * SR))
    for at, name, gain in notes:
        i = int(at * SR)
        x = load(name)[:len(buf) - i]
        buf[i:i + len(x)] += gain * fade(x, secs_out=min(0.25, len(x) / SR / 2))
    return fade(buf, secs_out=0.3)

def write(path, x):
    sf.write(path, x / np.abs(x).max() * 0.8, SR, subtype='PCM_16')

def every(step, inst, notes, gain=1.0):
    return [(0.1 + i * step, f'{inst}/{n}', gain) for i, n in enumerate(notes)]

SOUNDS = {
    'soft_bell': every(1.8, 'tubular-bells', ['G4', 'C5', 'F5']),
    'morning_chime': every(1.0, 'glockenspiel', ['G5', 'C6', 'G6', 'C7', 'G6'], 0.8),
    'low_strings': every(0.75, 'pizzicato-cellos', ['C2', 'G2', 'E2', 'D3', 'C2', 'G2', 'E2']),
    'soft_flute': every(1.4, 'flute', ['C5', 'E5', 'A5', 'E5']),
    'slow_piano': every(1.1, 'piano', ['C4', 'G4', 'C5', 'G4', 'C3']),
    'warm_harp': every(0.7, 'harp', ['C3', 'E3', 'G3', 'B3', 'D4', 'F4', 'A4', 'C5']),
    'light_xylophone': every(0.9, 'xylophone', ['G4', 'C5', 'G5', 'C6', 'G5', 'C5']),
    'slow_marimba': every(1.1, 'marimba', ['C3', 'G3', 'F4', 'C5', 'G3']),
}
for name, notes in SOUNDS.items():
    write(os.path.join(OUT, name + '.wav'), phrase(notes))
for i, note in enumerate(('C5', 'E5', 'G5', 'B5')):
    write(os.path.join(OUT, f'pad_{i}.wav'), fade(load(f'harp/{note}')[:int(0.7 * SR)], secs_out=0.2))

# Ramped ring files for the system notification (Android res/raw + iOS Runner bundle): 28 s, volume 10% -> 100%.
for i, src in enumerate(('soft_bell', 'warm_harp', 'morning_chime')):
    x, _ = sf.read(os.path.join(OUT, src + '.wav'), dtype='float64')
    n = 28 * SR
    res = np.resize(x, n) * (0.10 + 0.90 * np.arange(n) / n)
    for d in ('android/app/src/main/res/raw', 'ios/Runner'):
        sf.write(os.path.join(ROOT, d, f'lullwake_ring_{i}.wav'), res, SR, subtype='PCM_16')
