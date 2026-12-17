from array import array
from hashlib import sha256
import json
from math import log10
from pathlib import Path
import sys
import wave


def inspect_wav(path: Path) -> dict:
    with wave.open(str(path), 'rb') as audio:
        channels = audio.getnchannels()
        rate = audio.getframerate()
        width = audio.getsampwidth()
        frames = audio.getnframes()
        pcm = audio.readframes(frames)
    if width == 2:
        values = array('h')
        values.frombytes(pcm)
        if sys.byteorder == 'big':
            values.byteswap()
        peak = max((abs(value) for value in values), default=0)
        peak_dbfs = round(20 * log10(peak / 32_768), 2) if peak else None
    else:
        peak_dbfs = None
    return {'file': path.name, 'rate_hz': rate, 'channels': channels,
            'sample_bits': width * 8, 'frames': frames, 'seconds': round(frames / rate, 4),
            'peak_dbfs': peak_dbfs, 'bytes': path.stat().st_size,
            'sha256': sha256(path.read_bytes()).hexdigest()}


if __name__ == '__main__':
    print(json.dumps([inspect_wav(Path(arg)) for arg in sys.argv[1:]], ensure_ascii=False, indent=2))
