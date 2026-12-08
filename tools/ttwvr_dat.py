"""Read KUPOkinz's TTWVR.dat (the "TVPK" pack of TTWVR's data files): list or unpack to a folder of our own.
Read-only on TTWVR's file (it is never changed; Tefa 2026-12-08: TTWVR stays exactly as downloaded).

Layout read 2026-12-08 from the December 2026 release: "TVPK", u32 version (1), u32 count, then per file:
u16 name length, the name, u32 offset from the start of the file, u32 size; the files follow, stored as they are.
usage: python tools/ttwvr_dat.py list <TTWVR.dat>
       python tools/ttwvr_dat.py unpack <TTWVR.dat> <out folder>
"""
import os
import struct
import sys


def entries(data):
    if data[:4] != b'TVPK':
        raise SystemExit('not a TVPK pack')
    version, count = struct.unpack_from('<II', data, 4)
    at, out = 12, []
    for _ in range(count):
        (n,) = struct.unpack_from('<H', data, at)
        name = data[at + 2:at + 2 + n].decode('ascii')
        off, size = struct.unpack_from('<II', data, at + 2 + n)
        at += 2 + n + 8
        out.append((name, off, size))
    return version, out


def main():
    cmd, path = sys.argv[1], sys.argv[2]
    data = open(path, 'rb').read()
    version, files = entries(data)
    print('TVPK version %d, %d files, %d bytes' % (version, len(files), len(data)))
    for name, off, size in files:
        if off + size > len(data):
            raise SystemExit('entry runs past the end: %s' % name)
        print('%-22s %10d bytes at %d' % (name, size, off))
        if cmd == 'unpack':
            os.makedirs(sys.argv[3], exist_ok=True)
            open(os.path.join(sys.argv[3], name), 'wb').write(data[off:off + size])


if __name__ == '__main__':
    main()
