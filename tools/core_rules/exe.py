# exe.py -- reads FalloutNV.exe from disk (never a running game) for the core-rules add-on's hook points.
#
#   python exe.py dis  <address> [bytes]         disassemble at an address
#   python exe.py refs <address> [...]           every place in the code that carries this 4-byte address
#   python exe.py str  <text>                    where a text lies, and who refers to it
#   python exe.py setting <name>                 a game setting's object (from the code that registers its name)
#                                                and every place that uses it
#   python exe.py bytes <address> <n>            n bytes as hex (for the add-on's "is this still the game's own
#                                                code" checks)
# Reads the Steamless-unpacked copy (the Steam exe's code is scrambled on disk); override with FNV_EXE.
import os, struct, sys
import capstone

EXE = os.environ.get('FNV_EXE', r'D:\claude video game stuff\unpacked\fnv\FalloutNV.exe.unpacked.exe')
b = open(EXE, 'rb').read()
pe = struct.unpack_from('<I', b, 0x3C)[0]
nsec = struct.unpack_from('<H', b, pe + 6)[0]
opt = pe + 24
BASE = struct.unpack_from('<I', b, opt + 28)[0]
secs = []
for i in range(nsec):
    o = opt + struct.unpack_from('<H', b, pe + 20)[0] + 40 * i
    name = b[o:o + 8].rstrip(b'\0').decode()
    vsize, va, rsize, raw = struct.unpack_from('<IIII', b, o + 8)
    secs.append((name, BASE + va, max(vsize, rsize), raw, rsize))


def off(addr):
    for name, va, size, raw, rsize in secs:
        if va <= addr < va + rsize:
            return raw + addr - va
    raise SystemExit('address %08X is not in the file' % addr)


def va_of(o):
    for name, va, size, raw, rsize in secs:
        if raw <= o < raw + rsize:
            return va + o - raw
    return None


def code():
    name, va, size, raw, rsize = secs[0]
    return va, b[raw:raw + rsize]


md = capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_32)


def dis(addr, n=64):
    o = off(addr)
    for ins in md.disasm(b[o:o + n], addr):
        print('%08X  %-20s %s %s' % (ins.address, ins.bytes.hex(), ins.mnemonic, ins.op_str))


def refs(addr):
    va, c = code()
    pat, out, i = struct.pack('<I', addr), [], 0
    while True:
        i = c.find(pat, i)
        if i < 0:
            return out
        out.append(va + i); i += 1


def find_str(text):
    t, out, i = text.encode() + b'\0', [], 0
    while True:
        i = b.find(t, i)
        if i < 0:
            return out
        if b[i - 1] == 0:
            out.append(va_of(i))
        i += 1


def setting(name):
    """the object a setting's name is registered for: 'push <default>; push <name>; mov ecx, <object>'"""
    for s in find_str(name):
        for r in refs(s):
            o = off(r)
            for ins in md.disasm(b[o + 4:o + 24], r + 4):
                if ins.mnemonic == 'mov' and ins.op_str.startswith('ecx, 0x'):
                    return int(ins.op_str[5:], 16)
                break
    return None


if __name__ == '__main__':
    cmd, args = sys.argv[1], sys.argv[2:]
    if cmd == 'dis':
        dis(int(args[0], 16), int(args[1]) if len(args) > 1 else 64)
    elif cmd == 'refs':
        for a in args:
            print(a, ' '.join('%08X' % r for r in refs(int(a, 16))))
    elif cmd == 'str':
        for s in find_str(args[0]):
            print('%08X' % s, 'used at', ' '.join('%08X' % r for r in refs(s)))
    elif cmd == 'setting':
        obj = setting(args[0])
        print(args[0], 'object', '%08X' % obj if obj else None)
        if obj:
            print('used at', ' '.join('%08X' % r for r in refs(obj)))
    elif cmd == 'bytes':
        o = off(int(args[0], 16)); print(b[o:o + int(args[1])].hex())


def calls(addr):
    """every CALL or JMP rel32 in the code that goes to this address"""
    va, c = code()
    out, i = [], 0
    while True:
        i = min([x for x in (c.find(b'\xe8', i), c.find(b'\xe9', i)) if x >= 0] or [-1])
        if i < 0 or i + 5 > len(c):
            return out
        if (va + i + 5 + struct.unpack_from('<i', c, i + 1)[0]) & 0xFFFFFFFF == addr:
            out.append(va + i)
        i += 1


if __name__ == '__main__' and sys.argv[1] == 'calls':
    for a in sys.argv[2:]:
        print(a, ' '.join('%08X' % r for r in calls(int(a, 16))))
