"""Read and write the few parts of a Fallout: New Vegas plugin this folder needs: records, their parts, map cells."""
import collections
import os
import struct
import zlib

COMPRESSED = 0x40000
Rec = collections.namedtuple('Rec', 'kind fid flags stamp parts path')   # fid as in the file; path = the group labels round it


def parts(body):
    p, big = 0, None
    while p + 6 <= len(body):
        t, n = body[p:p + 4], struct.unpack_from('<H', body, p + 4)[0]
        p += 6
        if t == b'XXXX':                         # the next part's real size
            big = struct.unpack_from('<I', body, p)[0]
            p += n
            continue
        if big is not None:
            n, big = big, None
        yield t, body[p:p + n]
        p += n


def _walk(d, p, end, path, kinds):
    while p < end:
        t, n = d[p:p + 4], struct.unpack_from('<I', d, p + 4)[0]
        if t == b'GRUP':
            yield from _walk(d, p + 24, p + n, path + ((d[p + 8:p + 12], struct.unpack_from('<i', d, p + 12)[0]),), kinds)
            p += n
            continue
        if t in kinds:
            _, flags, fid, stamp, ver = struct.unpack_from('<IIIII', d, p + 4)
            body = d[p + 24:p + 24 + n]
            if flags & COMPRESSED:
                body = zlib.decompress(body[4:])
            yield Rec(t, fid, flags & ~COMPRESSED, (stamp, ver), list(parts(body)), path)
        p += 24 + n


class Plugin:
    def __init__(self, path):
        self.name = os.path.basename(path)
        self.d = open(path, 'rb').read()
        n, self.flags = struct.unpack_from('<II', self.d, 4)
        self.start = 24 + n
        head = list(parts(self.d[24:self.start]))
        self.version = struct.unpack_from('<f', head[0][1])[0]
        self.masters = [v.rstrip(b'\0').decode('latin-1') for k, v in head if k == b'MAST']
        self.files = [m.lower() for m in self.masters] + [self.name.lower()]

    def records(self, *kinds):
        return _walk(self.d, self.start, len(self.d), (), {k.encode() for k in kinds})

    def key(self, fid):
        """(file it comes from, its number there): the same in every plugin."""
        return self.files[min(fid >> 24, len(self.files) - 1)], fid & 0xffffff


def record(kind, fid, flags, stamp, body):
    return struct.pack('<4sIIIII', kind, len(body), flags, fid, *stamp) + body


def part(kind, data):
    if len(data) > 0xffff:
        return struct.pack('<4sHI', b'XXXX', 4, len(data)) + struct.pack('<4sH', kind, 0) + data
    return struct.pack('<4sH', kind, len(data)) + data


def group(label, kind, inside):
    return struct.pack('<4sI4siII', b'GRUP', 24 + len(inside), label, kind, 0, 0) + inside
