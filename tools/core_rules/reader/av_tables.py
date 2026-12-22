# av_tables.py -- finds the function tables of the "actor value owner" part of every actor class (FO-031).
#
#   python av_tables.py
#
# An actor keeps its actor-value part at +0xA4; its constructors store that part's function table there
# (mov dword ptr [reg+0xA4], <table>). This prints each table found, the function in each of its first 11 slots,
# and which tables share the "current value" function (slot 3), which is what the hit maths reads DR and DT through.
# Reads the unpacked program file only, never a running game.
import os
import re
import struct
import sys

sys.argv = sys.argv[:1]
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import exe  # noqa: E402  (the reader of the program file; it only parses the file when imported like this)

SLOTS = 11
OWNER_PART = 0xA4
b = exe.b
text = [(va, raw, rsize) for name, va, size, raw, rsize in exe.secs if name == '.text'][0]
rdata = [(va, va + rsize) for name, va, size, raw, rsize in exe.secs if name == '.rdata'][0]

found = {}
pattern = re.compile(rb'\xC7[\x80-\x87]' + struct.pack('<I', OWNER_PART) + rb'(....)', re.S)
for m in pattern.finditer(b, text[1], text[1] + text[2]):
    table = struct.unpack('<I', m.group(1))[0]
    if rdata[0] <= table < rdata[1]:
        found.setdefault(table, []).append(text[0] + m.start() - text[1])

for table in sorted(found):
    slots = struct.unpack_from('<%dI' % SLOTS, b, exe.off(table))
    print('table 0x%08X  set at %s' % (table, ', '.join('0x%08X' % a for a in found[table][:4])))
    print('   slots: ' + ' '.join('%08X' % s for s in slots))
