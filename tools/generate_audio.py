import math
import os
import random
import struct
import wave

SAMPLE_RATE = 22050
OUT_DIR = os.path.join(os.path.dirname(__file__), "..", "game", "audio")


def periodic_noise(duration, seed, components=56, low_cycles=20, high_cycles=2400):
    rng = random.Random(seed)
    count = int(duration * SAMPLE_RATE)
    data = [0.0] * count
    for _ in range(components):
        cycles = rng.randint(low_cycles, high_cycles)
        phase = rng.random() * math.tau
        amplitude = rng.uniform(0.2, 1.0)
        for index in range(count):
            data[index] += amplitude * math.sin(math.tau * cycles * index / count + phase)
    peak = max(abs(value) for value in data) or 1.0
    return [value / peak for value in data]


def add_tone(data, start, duration, frequency, amplitude, decay=4.0, harmonics=(1.0, 0.25, 0.08)):
    count = len(data)
    start_index = int(start * SAMPLE_RATE)
    tone_count = int(duration * SAMPLE_RATE)
    for offset in range(tone_count):
        index = (start_index + offset) % count
        time = offset / SAMPLE_RATE
        envelope = math.exp(-decay * time / max(duration, 0.001))
        value = 0.0
        for harmonic, weight in enumerate(harmonics, start=1):
            value += weight * math.sin(math.tau * frequency * harmonic * time)
        data[index] += amplitude * envelope * value


def add_click(data, start, amplitude=0.08, duration=0.025, frequency=1800):
    count = len(data)
    start_index = int(start * SAMPLE_RATE)
    click_count = int(duration * SAMPLE_RATE)
    rng = random.Random(int(start * 10000) + 17)
    for offset in range(click_count):
        index = (start_index + offset) % count
        time = offset / SAMPLE_RATE
        envelope = math.exp(-90 * time)
        data[index] += amplitude * envelope * (rng.uniform(-1, 1) * 0.7 + math.sin(math.tau * frequency * time) * 0.3)


def normalize(data, peak=0.82):
    maximum = max(abs(value) for value in data) or 1.0
    return [max(-1.0, min(1.0, value * peak / maximum)) for value in data]


def write_wav(name, data):
    os.makedirs(OUT_DIR, exist_ok=True)
    path = os.path.join(OUT_DIR, name)
    with wave.open(path, "wb") as handle:
        handle.setnchannels(1)
        handle.setsampwidth(2)
        handle.setframerate(SAMPLE_RATE)
        frames = bytearray()
        for value in data:
            frames.extend(struct.pack("<h", int(value * 32767)))
        handle.writeframes(frames)
    print(path)


def make_rain():
    duration = 12.0
    data = periodic_noise(duration, 101, components=90, low_cycles=500, high_cycles=5200)
    rng = random.Random(102)
    for _ in range(120):
        add_tone(data, rng.uniform(0, duration), rng.uniform(0.018, 0.05), rng.uniform(900, 2600), rng.uniform(0.015, 0.055), decay=7)
    return normalize(data, 0.55)


def make_cafe():
    duration = 12.0
    data = periodic_noise(duration, 201, components=34, low_cycles=30, high_cycles=900)
    count = len(data)
    for index in range(count):
        time = index / SAMPLE_RATE
        murmur = math.sin(math.tau * 173 * time) * (0.45 + 0.25 * math.sin(math.tau * 0.17 * time))
        murmur += math.sin(math.tau * 247 * time) * (0.35 + 0.2 * math.sin(math.tau * 0.11 * time + 1.2))
        data[index] += murmur * 0.08
    rng = random.Random(202)
    for _ in range(16):
        add_tone(data, rng.uniform(0, duration), 0.35, rng.uniform(1100, 1900), rng.uniform(0.015, 0.04), decay=8)
    return normalize(data, 0.5)


def make_office():
    duration = 12.0
    data = periodic_noise(duration, 301, components=28, low_cycles=10, high_cycles=500)
    count = len(data)
    for index in range(count):
        time = index / SAMPLE_RATE
        data[index] += 0.08 * math.sin(math.tau * 60 * time) + 0.035 * math.sin(math.tau * 120 * time)
    rng = random.Random(302)
    for _ in range(46):
        add_click(data, rng.uniform(0, duration), amplitude=rng.uniform(0.025, 0.07), frequency=rng.uniform(900, 2400))
    return normalize(data, 0.48)


def make_riverside():
    duration = 12.0
    data = periodic_noise(duration, 401, components=64, low_cycles=40, high_cycles=1500)
    count = len(data)
    for index in range(count):
        time = index / SAMPLE_RATE
        data[index] *= 0.72 + 0.28 * math.sin(math.tau * 0.19 * time)
    for start in (1.5, 6.0, 10.5):
        add_tone(data, start, 1.8, 523.25, 0.035, decay=3.5, harmonics=(1.0, 0.35, 0.12))
    return normalize(data, 0.52)


def make_bookstore():
    duration = 12.0
    data = periodic_noise(duration, 501, components=24, low_cycles=8, high_cycles=320)
    rng = random.Random(502)
    for _ in range(10):
        add_click(data, rng.uniform(0, duration), amplitude=0.018, duration=0.04, frequency=700)
    return normalize(data, 0.38)


def make_apartment():
    duration = 12.0
    data = periodic_noise(duration, 601, components=20, low_cycles=5, high_cycles=220)
    count = len(data)
    for index in range(count):
        time = index / SAMPLE_RATE
        data[index] += 0.025 * math.sin(math.tau * 55 * time)
    return normalize(data, 0.34)


def make_theme():
    duration = 32.0
    count = int(duration * SAMPLE_RATE)
    data = [0.0] * count
    chords = [
        (261.63, 329.63, 392.00, 493.88),
        (220.00, 261.63, 329.63, 392.00),
        (174.61, 220.00, 261.63, 329.63),
        (196.00, 261.63, 293.66, 392.00),
    ]
    for chord_index, chord in enumerate(chords):
        start = chord_index * 8.0
        for note_index, frequency in enumerate(chord):
            add_tone(data, start + note_index * 0.12, 8.2, frequency, 0.055, decay=0.55, harmonics=(1.0, 0.18, 0.05))
        arpeggio = (chord[0] / 2, chord[1], chord[2], chord[3], chord[2], chord[1])
        for step in range(16):
            frequency = arpeggio[step % len(arpeggio)]
            add_tone(data, start + step * 0.5, 1.4, frequency, 0.035, decay=3.2, harmonics=(1.0, 0.22, 0.06))
    fade_count = int(0.6 * SAMPLE_RATE)
    for index in range(fade_count):
        data[index] *= index / fade_count
        data[-index - 1] *= index / fade_count
    return normalize(data, 0.68)


def main():
    write_wav("amb_rain.wav", make_rain())
    write_wav("amb_cafe.wav", make_cafe())
    write_wav("amb_office.wav", make_office())
    write_wav("amb_riverside.wav", make_riverside())
    write_wav("amb_bookstore.wav", make_bookstore())
    write_wav("amb_apartment.wav", make_apartment())
    write_wav("theme.wav", make_theme())


if __name__ == "__main__":
    main()
