# chems.py -- the one record the chem rule changes: Datura Hide protects 3 points for 2 minutes instead of 1 for 1 minute
# (Tefa 2026-12-23, docs/chems-proposal.md: 1 point is too little to notice).   [ID FO-031]
# Everything else about chems is the add-on's rule 20 (core-rules/ngo_chems.cpp). Called by build_plugin.py.
import struct
import esm

DATURA = ('honesthearts.esm', 0x00CCF6)
NAME, BEFORE, AFTER = 'NVDLC02DaturaHide', (1, 60), (3, 120)           # (points, seconds)
IDS_INSIDE = {b'EFID': 0, b'ENIT': 16}                                  # its effect, its sound


def make(masters):
    """-> ({b'ALCH': [record]}, report); the winning record copied whole, its size and time changed"""
    fid, typ, edid, full, off = esm.winners(('ALCH',))[DATURA]
    if edid != NAME:
        raise SystemExit('%s is now called %s' % (NAME, edid))
    _, flags, _, subs = esm.record(fid, off)
    body, done = b'', 0
    for t, d in subs:
        if t in IDS_INSIDE:
            it = esm.key_of(fid, struct.unpack_from('<I', d, IDS_INSIDE[t])[0])
            d = d[:IDS_INSIDE[t]] + struct.pack('<I', masters.index(it[0]) << 24 | it[1]) + d[IDS_INSIDE[t] + 4:]
        if t == b'EFIT':
            size, area, seconds = struct.unpack_from('<III', d)
            if (size, seconds) != BEFORE:
                raise SystemExit('Datura Hide is no longer 1 point for 60 seconds: look again')
            d = struct.pack('<III', AFTER[0], area, AFTER[1]) + d[12:]; done += 1
        body += t + struct.pack('<H', len(d)) + d
    if done != 1:
        raise SystemExit('Datura Hide has %d effects, one expected' % done)
    formid = masters.index(DATURA[0]) << 24 | DATURA[1]
    record = b'ALCH' + struct.pack('<III', len(body), flags & ~0x40000, formid) + esm.blob(fid)[off + 16: off + 24] + body
    return {b'ALCH': [record]}, ['ALCH %-28s %d point for %d s -> %d points for %d s  %08X' % ((NAME,) + BEFORE + AFTER + (formid,))]
