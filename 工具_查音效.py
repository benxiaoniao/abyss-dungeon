import glob, wave, struct, math

for p in sorted(glob.glob("音效/*.wav")):
    with wave.open(p, "rb") as w:
        n, fr, sw = w.getnframes(), w.getframerate(), w.getsampwidth()
        data = w.readframes(min(n, 44100 * 3))
    fmt = "<%dh" % (len(data) // 2)
    vals = struct.unpack(fmt, data)
    rms = math.sqrt(sum(v * v for v in vals) / max(len(vals), 1)) / 32768.0
    peak = max(abs(v) for v in vals) / 32768.0
    print(f"{p:32s} {n/fr:5.2f}s {sw*8}bit rms={rms:.3f} peak={peak:.3f}")
