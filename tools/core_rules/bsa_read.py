# bsa_read.py -- reads ONE file out of a game archive (.bsa, version 104) for looking at, never for shipping.
#
#   python bsa_read.py list <archive> <text>          names in the archive that contain the text
#   python bsa_read.py get  <archive> <path> <out>    write that file to <out> (keep <out> OUTSIDE the repo:
#                                                     it is the game's own file)
# Made 2026-12-22 to read the level-up and SPECIAL screens' layout files (which arrow shows when).
import struct, sys, zlib


def entries(path):
    b = open(path, 'rb')
    magic, version, offset, aflags, nfolders, nfiles, flen, filelen, fflags = struct.unpack('<4sIIIIIIII', b.read(36))
    if magic != b'BSA\0' or version != 104:
        raise SystemExit('not a version-104 archive: %r %d' % (magic, version))
    folders = [struct.unpack('<QII', b.read(16)) for _ in range(nfolders)]
    out = []
    for _hash, count, _off in folders:
        n = b.read(1)[0]
        folder = b.read(n).rstrip(b'\0').decode('latin-1')
        for _ in range(count):
            _h, size, off = struct.unpack('<QII', b.read(16))
            out.append([folder, size, off])
    names = b.read(filelen).split(b'\0')
    for e, name in zip(out, names):
        e.append(name.decode('latin-1'))
    return b, aflags, out


def get(path, want):
    b, aflags, es = entries(path)
    want = want.lower().replace('/', '\\')
    for folder, size, off, name in es:
        if (folder + '\\' + name).lower() != want:
            continue
        packed = bool(aflags & 4) != bool(size & 0x40000000)
        size &= 0x3FFFFFFF
        b.seek(off)
        if aflags & 0x100:                       # the name is stored again in front of the data
            n = b.read(1)[0]; b.read(n); size -= n + 1
        data = b.read(size)
        return zlib.decompress(data[4:]) if packed else data
    raise SystemExit('not in the archive: ' + want)


if __name__ == '__main__':
    if sys.argv[1] == 'list':
        for folder, size, off, name in entries(sys.argv[2])[2]:
            if sys.argv[3].lower() in (folder + '\\' + name).lower():
                print(folder + '\\' + name)
    else:
        open(sys.argv[4], 'wb').write(get(sys.argv[2], sys.argv[3]))
        print('written', sys.argv[4])
