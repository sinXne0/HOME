#!/usr/bin/env python3
"""
Generate hacker-themed sound effects and music for HOME/DARKSEC
Creates WAV files that can be played during gameplay
"""

import numpy as np
import wave
import struct

def generate_wave_file(filename, samples, sample_rate=22050):
    """Save samples as WAV file"""
    # Normalize to 16-bit integer range
    samples = np.int16(samples * 32767)

    with wave.open(filename, 'w') as wav_file:
        # Set parameters: 1 channel (mono), 2 bytes per sample, sample_rate
        wav_file.setnchannels(1)
        wav_file.setsampwidth(2)
        wav_file.setframerate(sample_rate)
        wav_file.writeframes(samples.tobytes())

    print(f"✓ Generated: {filename}")

def generate_typing_sound(duration=0.1):
    """Generate keyboard typing click"""
    sample_rate = 22050
    t = np.linspace(0, duration, int(sample_rate * duration))

    # Sharp click with decay
    frequency = 800
    wave = np.sin(2 * np.pi * frequency * t) * np.exp(-t * 50)

    # Add noise for realism
    wave += np.random.normal(0, 0.1, len(wave)) * np.exp(-t * 30)

    return wave

def generate_beep(frequency=1000, duration=0.2):
    """Generate simple beep tone"""
    sample_rate = 22050
    t = np.linspace(0, duration, int(sample_rate * duration))

    # Sine wave with envelope
    wave = np.sin(2 * np.pi * frequency * t)

    # Apply fade in/out
    fade_length = int(0.01 * sample_rate)
    wave[:fade_length] *= np.linspace(0, 1, fade_length)
    wave[-fade_length:] *= np.linspace(1, 0, fade_length)

    return wave

def generate_alert(duration=0.5):
    """Generate alert/warning sound"""
    sample_rate = 22050
    t = np.linspace(0, duration, int(sample_rate * duration))

    # Oscillating frequency (siren effect)
    freq_mod = 440 + 200 * np.sin(2 * np.pi * 8 * t)
    phase = 2 * np.pi * np.cumsum(freq_mod) / sample_rate
    wave = np.sin(phase)

    # Envelope
    envelope = np.exp(-t * 3)
    wave *= envelope

    return wave

def generate_success_chime(duration=0.8):
    """Generate success/victory chime"""
    sample_rate = 22050
    t = np.linspace(0, duration, int(sample_rate * duration))

    # Major chord: C-E-G
    wave = (np.sin(2 * np.pi * 523 * t) +  # C5
            0.7 * np.sin(2 * np.pi * 659 * t) +  # E5
            0.5 * np.sin(2 * np.pi * 784 * t))  # G5

    # Envelope
    envelope = np.exp(-t * 2)
    wave *= envelope

    return wave / 3

def generate_error_buzz(duration=0.3):
    """Generate error/failure buzz"""
    sample_rate = 22050
    t = np.linspace(0, duration, int(sample_rate * duration))

    # Low harsh buzz
    wave = (np.sin(2 * np.pi * 100 * t) +
            0.8 * np.sin(2 * np.pi * 150 * t) +
            0.6 * np.sin(2 * np.pi * 200 * t))

    # Add distortion
    wave = np.tanh(wave * 2)

    return wave / 3

def generate_ambient_drone(duration=10):
    """Generate dark ambient background drone"""
    sample_rate = 22050
    t = np.linspace(0, duration, int(sample_rate * duration))

    # Deep bass frequencies
    wave = (0.8 * np.sin(2 * np.pi * 55 * t) +  # A1
            0.6 * np.sin(2 * np.pi * 82.4 * t) +  # E2
            0.4 * np.sin(2 * np.pi * 110 * t))  # A2

    # Add slow modulation
    mod = 1 + 0.3 * np.sin(2 * np.pi * 0.2 * t)
    wave *= mod

    # Add subtle noise
    wave += np.random.normal(0, 0.05, len(wave))

    # Smooth fade in/out
    fade_length = sample_rate * 2
    wave[:fade_length] *= np.linspace(0, 1, fade_length)
    wave[-fade_length:] *= np.linspace(1, 0, fade_length)

    return wave / 3

def generate_glitch_effect(duration=0.2):
    """Generate digital glitch sound"""
    sample_rate = 22050
    t = np.linspace(0, duration, int(sample_rate * duration))

    # Random frequency jumps
    frequencies = np.random.choice([200, 400, 800, 1600, 3200], len(t))
    phase = 2 * np.pi * np.cumsum(frequencies) / sample_rate
    wave = np.sin(phase)

    # Add bit crushing effect
    wave = np.round(wave * 4) / 4

    # Random amplitude modulation
    wave *= np.random.uniform(0.3, 1.0, len(wave))

    return wave

def generate_hacking_loop(duration=30):
    """Generate cyber/hacking themed music loop"""
    sample_rate = 22050
    t = np.linspace(0, duration, int(sample_rate * duration))

    # Arpeggio bass line in minor key
    bpm = 120
    beat_duration = 60 / bpm

    # Sequence of notes (A minor pentatonic)
    notes = [110, 130.81, 146.83, 164.81, 196]  # A, C, D, E, G

    wave = np.zeros(len(t))

    # Create repeating pattern
    for i, note in enumerate(notes * (int(duration / beat_duration) // len(notes) + 1)):
        start = int(i * beat_duration * sample_rate)
        end = min(start + int(beat_duration * sample_rate), len(t))

        if end > start:
            note_t = t[start:end] - t[start]
            # Synthesizer sound
            note_wave = (np.sin(2 * np.pi * note * note_t) +
                        0.5 * np.sin(2 * np.pi * note * 2 * note_t) +
                        0.3 * np.sin(2 * np.pi * note * 4 * note_t))

            # ADSR envelope
            envelope = np.exp(-note_t * 8)
            wave[start:end] += note_wave * envelope

    # Add subtle percussion
    for i in range(int(duration / beat_duration)):
        beat_pos = int(i * beat_duration * sample_rate)
        if beat_pos < len(wave):
            # Kick drum on every beat
            kick_t = np.linspace(0, 0.05, int(0.05 * sample_rate))
            kick = np.sin(2 * np.pi * 60 * kick_t * (1 + 10 * np.exp(-kick_t * 50)))
            kick *= np.exp(-kick_t * 20)

            end_pos = min(beat_pos + len(kick), len(wave))
            wave[beat_pos:end_pos] += kick[:end_pos - beat_pos] * 0.5

    # Normalize
    wave = wave / np.max(np.abs(wave)) * 0.7

    # Loop seamlessly
    fade_length = sample_rate // 2
    wave[:fade_length] *= np.linspace(0, 1, fade_length)
    wave[-fade_length:] *= np.linspace(1, 0, fade_length)

    return wave

def generate_menu_music(duration=20):
    """Generate atmospheric menu music"""
    sample_rate = 22050
    t = np.linspace(0, duration, int(sample_rate * duration))

    # Pad sound with slow chord progression
    wave = np.zeros(len(t))

    # Chord progression: Am - F - C - G
    chords = [
        [220, 261.63, 329.63],  # Am
        [174.61, 220, 261.63],  # F
        [261.63, 329.63, 392],  # C
        [196, 246.94, 293.66]   # G
    ]

    chord_duration = duration / len(chords)

    for i, chord in enumerate(chords):
        start = int(i * chord_duration * sample_rate)
        end = int((i + 1) * chord_duration * sample_rate)
        chord_t = t[start:end] - t[start]

        # Create pad sound
        for freq in chord:
            # Multiple overtones for richness
            chord_wave = (np.sin(2 * np.pi * freq * chord_t) +
                         0.5 * np.sin(2 * np.pi * freq * 2 * chord_t) +
                         0.3 * np.sin(2 * np.pi * freq * 3 * chord_t))

            # Slow attack and release
            envelope = (1 - np.exp(-chord_t * 3)) * np.exp(-(chord_duration - chord_t) * 2)
            wave[start:end] += chord_wave * envelope

    # Add subtle bass drone
    wave += 0.3 * np.sin(2 * np.pi * 55 * t)

    # Normalize
    wave = wave / np.max(np.abs(wave)) * 0.6

    return wave

def main():
    """Generate all sound effects and music"""
    print("🎵 Generating HOME/DARKSEC Audio Files...")
    print()

    # Sound Effects
    print("📢 Sound Effects:")
    generate_wave_file('sounds/typing.wav', generate_typing_sound())
    generate_wave_file('sounds/beep.wav', generate_beep(1000, 0.2))
    generate_wave_file('sounds/beep_low.wav', generate_beep(500, 0.2))
    generate_wave_file('sounds/beep_high.wav', generate_beep(2000, 0.2))
    generate_wave_file('sounds/alert.wav', generate_alert())
    generate_wave_file('sounds/success.wav', generate_success_chime())
    generate_wave_file('sounds/error.wav', generate_error_buzz())
    generate_wave_file('sounds/glitch.wav', generate_glitch_effect())

    print()
    print("🎼 Background Music:")
    generate_wave_file('sounds/ambient_drone.wav', generate_ambient_drone(30))
    generate_wave_file('sounds/hacking_loop.wav', generate_hacking_loop(30))
    generate_wave_file('sounds/menu_music.wav', generate_menu_music(40))

    # Generate mission-specific tracks
    print()
    print("🎹 Mission Tracks:")
    generate_wave_file('sounds/tension.wav', generate_hacking_loop(20))
    generate_wave_file('sounds/victory.wav', generate_success_chime(2))

    print()
    print("✅ All audio files generated successfully!")
    print("📁 Location: sounds/ directory")
    print()
    print("Files created:")
    print("  - typing.wav (keyboard sounds)")
    print("  - beep.wav, beep_low.wav, beep_high.wav (UI sounds)")
    print("  - alert.wav (warnings)")
    print("  - success.wav (mission complete)")
    print("  - error.wav (failures)")
    print("  - glitch.wav (digital effects)")
    print("  - ambient_drone.wav (dark atmosphere)")
    print("  - hacking_loop.wav (main gameplay)")
    print("  - menu_music.wav (main menu)")
    print("  - tension.wav (mission music)")
    print("  - victory.wav (success fanfare)")

if __name__ == "__main__":
    import os

    # Create sounds directory
    os.makedirs('sounds', exist_ok=True)

    try:
        main()
    except ImportError:
        print("❌ Error: numpy is required")
        print("Install with: pip install numpy")
