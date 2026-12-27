"""bsa.py -- read single files out of a Fallout 3 / New Vegas .bsa (version 104) without loading the whole archive."""
import mmap
import struct
import zlib

COMPRESSED_BY_DEFAULT = 0x4      # archive flag: files are zlib-packed unless their own size bit says otherwise
NAME_BEFORE_DATA = 0x100         # archive flag: each file's data starts with its full path
SIZE_FLIP_BIT = 0x40000000       # a file's size bit that flips the archive's packing default


class Bsa:
    """names: {lower-case path: (size, offset)}. Only the lists at the front are read until a file is asked for."""

    def __init__(self, path):
        self.path = path
        with open(path, 'rb') as f:
            self.d = mmap.mmap(f.fileno(), 0, access=mmap.ACCESS_READ)
        d = self.d
        magic, ver, off, self.flags, nfold, nfile, _, lfile, _ = struct.unpack_from('<4sIIIIIIII', d, 0)
        if magic != b'BSA\0' or ver != 104:
            raise ValueError('not a version-104 .bsa: ' + path)
        counts = [struct.unpack_from('<I', d, off + 16 * i + 8)[0] for i in range(nfold)]
        p, files = off + 16 * nfold, []
        for count in counts:
            n = d[p]
            folder = d[p + 1:p + n].decode('latin-1')
            p += 1 + n
            files += [(folder, size, at) for _, size, at in struct.iter_unpack('<QII', d[p:p + 16 * count])]
            p += 16 * count
        names = d[p:p + lfile].split(b'\0')[:nfile]
        self.names = {(fo + '\\' + n.decode('latin-1')).lower(): (size, at) for (fo, size, at), n in zip(files, names)}

    def get(self, name):
        size, at = self.names[name.lower().replace('/', '\\')]
        packed = bool(self.flags & COMPRESSED_BY_DEFAULT) != bool(size & SIZE_FLIP_BIT)
        size &= ~0xC0000000
        if self.flags & NAME_BEFORE_DATA:
            n = self.d[at]
            at += 1 + n
            size -= 1 + n
        blob = self.d[at:at + size]
        return zlib.decompress(blob[4:]) if packed else blob
