"""Composes an original, loopable soft-piano piece -> audio/soft-piano-loop.wav (pure Python)."""
import math
import os
import struct
import wave

RATE = 22050
BPM = 72
BEAT = 60 / BPM
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "audio", "soft-piano-loop.wav")


def freq(midi):
    return 440.0 * 2 ** ((midi - 69) / 12)


# chord per bar (MIDI notes, low -> high), 16 bars
PROGRESSION = [
    [53, 60, 65, 69], [52, 60, 64, 67], [50, 57, 62, 65], [46, 58, 62, 65],
    [53, 60, 65, 69], [48, 55, 64, 67], [50, 57, 62, 65], [48, 55, 60, 64],
    [46, 58, 62, 65], [45, 57, 60, 64], [50, 57, 62, 65], [43, 55, 58, 62],
    [46, 58, 62, 65], [48, 55, 60, 64], [53, 60, 65, 69], [48, 55, 64, 67],
]
# melody per bar: (beat offset, midi, beats long)
MELODY = [
    [(0, 77, 1.5), (1.5, 76, .5), (2, 72, 2)], [(0, 76, 1), (1, 74, 1), (2, 72, 2)],
    [(0, 74, 1.5), (1.5, 72, .5), (2, 69, 2)], [(0, 70, 1), (1, 72, 1), (2, 74, 2)],
    [(0, 77, 1.5), (1.5, 79, .5), (2, 81, 2)], [(0, 79, 1), (1, 76, 1), (2, 72, 2)],
    [(0, 74, 1), (1, 77, 1), (2, 76, 1), (3, 74, 1)], [(0, 72, 4)],
    [(0, 74, 1.5), (1.5, 72, .5), (2, 70, 2)], [(0, 72, 1), (1, 69, 1), (2, 67, 2)],
    [(0, 69, 1), (1, 72, 1), (2, 77, 2)], [(0, 74, 1.5), (1.5, 72, .5), (2, 70, 2)],
    [(0, 70, 1), (1, 72, 1), (2, 74, 1), (3, 77, 1)], [(0, 76, 2), (2, 74, 1), (3, 72, 1)],
    [(0, 72, 1.5), (1.5, 74, .5), (2, 77, 2)], [(0, 76, 3), (3, 72, 1)],
]

total_beats = len(PROGRESSION) * 4
n = int(total_beats * BEAT * RATE)
buf = [0.0] * n


def piano(midi, start, dur, amp):
    f = freq(midi)
    s0 = int(start * RATE)
    length = int((dur + 1.6) * RATE)
    for i in range(length):
        idx = (s0 + i) % n  # wrap the tail into the start, so the loop is seamless
        t = i / RATE
        env = math.exp(-t * 2.4) * min(1.0, t * 200)
        if t > dur:
            env *= math.exp(-(t - dur) * 5)
        v = (math.sin(2 * math.pi * f * t) + 0.35 * math.sin(4 * math.pi * f * t)
             + 0.12 * math.sin(6 * math.pi * f * t))
        buf[idx] += amp * env * v


for bar, chord in enumerate(PROGRESSION):
    base = bar * 4 * BEAT
    pattern = [0, 1, 2, 3, 2, 1, 2, 3]
    for k, p in enumerate(pattern):
        piano(chord[p], base + k * BEAT / 2, BEAT / 2, 0.10 if p else 0.14)
    for off, midi, beats in MELODY[bar]:
        piano(midi, base + off * BEAT, beats * BEAT, 0.16)

peak = max(abs(x) for x in buf) or 1
# peak level as a share of full scale: 0.183 makes it as loud as the 70% nasheed it replaced (was 0.8)
LEVEL = 0.183
with wave.open(OUT, "wb") as w:
    w.setnchannels(1)
    w.setsampwidth(2)
    w.setframerate(RATE)
    w.writeframes(b"".join(struct.pack("<h", int(x / peak * LEVEL * 32767)) for x in buf))
print("written", OUT, f"{n / RATE:.1f}s")
