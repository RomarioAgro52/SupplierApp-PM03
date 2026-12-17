from array import array
from math import sin, tau
from pathlib import Path
import sys
import wave


def make_sample(path: Path) -> None:
    rate = 48_000
    frames = array('h', [0]) * (10 * rate * 2)
    for i in range(rate, 9 * rate):
        seconds = i / rate
        fade = min(1.0, 20 * (seconds - 1), 20 * (9 - seconds))
        gain = 8_191 * fade
        frames[2 * i] = round(gain * sin(tau * 440 * seconds))
        frames[2 * i + 1] = round(gain * sin(tau * 660 * seconds))
    if sys.byteorder == 'big':
        frames.byteswap()
    path.parent.mkdir(parents=True, exist_ok=True)
    with wave.open(str(path), 'wb') as audio:
        audio.setparams((2, 2, rate, 0, 'NONE', 'not compressed'))
        audio.writeframes(frames.tobytes())


if __name__ == '__main__':
    if len(sys.argv) != 2:
        sys.exit('Usage: python make_sample.py OUTPUT.wav')
    make_sample(Path(sys.argv[1]))
