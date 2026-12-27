# check_save_record.py -- will xNVSE keep what our add-on remembers per save? It only writes the record of an add-on that asked for
# a number of its own (SetOpcodeBase, 0x2011 to 0x7FFF) while it was loading; without one the record is refused at every save, with
# one line in nvse.log ("has the default opcode base registered for serialization") and nothing on the screen. F-720, 2026-12-27.
#   python check_save_record.py [our.dll]      default: core-rules/out/ngo_core_rules.dll; exit 0 = it asks, and nobody else has that number
import glob, os, sys
import capstone, pefile

HERE = os.path.dirname(os.path.abspath(__file__))
OURS = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, '..', '..', 'core-rules', 'out', 'ngo_core_rules.dll')
LIST, PROFILE = r'C:\Modlists\TTW VR', 'TTW VR - MCP'
LOWEST, HIGHEST = 0x2011, 0x7FFF            # xNVSE, PluginManager::SetOpcodeBase: 0x2010 is "for development" and does not count
SET_NUMBER = '+ 0x14]'                      # where SetOpcodeBase sits in what xNVSE hands an add-on
MOST_STEPS, MOST_CALLS = 6000, 12
md = capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_32)


def numbers(path):
    """The numbers the add-on hands to SetOpcodeBase in its load step (and the functions that calls). None: not an xNVSE add-on."""
    try:
        pe = pefile.PE(path, fast_load=True); pe.parse_data_directories([0])
    except (pefile.PEFormatError, OSError):
        return None
    start = [e.address for e in getattr(getattr(pe, 'DIRECTORY_ENTRY_EXPORT', None), 'symbols', []) if e.name and b'NVSEPlugin_Load' in e.name]
    if not start:
        return None
    image, todo, seen, found, steps = pe.get_memory_mapped_image(), start[:1], set(), set(), 0
    while todo and steps < MOST_STEPS:
        at = todo.pop()
        if at in seen or not 0 < at < len(image):
            continue
        seen.add(at); pushed, asks = set(), False
        for i in md.disasm(image[at:at + 4000], at):
            steps += 1
            if i.mnemonic == 'push' and i.op_str.startswith('0x') and LOWEST <= int(i.op_str, 16) <= HIGHEST:
                pushed.add(int(i.op_str, 16))
            if SET_NUMBER in i.op_str and i.mnemonic in ('call', 'mov') and 'esp' not in i.op_str and 'ebp' not in i.op_str:
                asks = True
            if i.mnemonic in ('call', 'jmp') and i.op_str.startswith('0x') and len(seen) < MOST_CALLS:
                todo.append(int(i.op_str, 16))
            if i.mnemonic == 'ret':
                break
        if asks:
            found |= pushed
    return found


mine = numbers(OURS)
if not mine:
    print('FAIL the add-on asks xNVSE for no number: nothing it remembers would ever be saved'); sys.exit(1)
if len(mine) != 1:
    print('FAIL more than one candidate for our number: %s' % sorted(map(hex, mine))); sys.exit(1)
mine, taken = mine.pop(), {}
for line in open(os.path.join(LIST, 'profiles', PROFILE, 'modlist.txt'), encoding='utf-8'):
    if line.startswith('+'):
        for path in glob.glob(os.path.join(LIST, 'mods', glob.escape(line[1:].strip()), '**', '*.dll'), recursive=True):
            if os.path.basename(path).lower() != os.path.basename(OURS).lower():
                for n in numbers(path) or ():
                    taken.setdefault(n, os.path.basename(path))
if len(taken) < 5:
    print('FAIL only %d numbers of other add-ons found: the search itself is broken' % len(taken)); sys.exit(1)
if mine in taken:
    print('FAIL our number %X is also %s\'s' % (mine, taken[mine])); sys.exit(1)
print('ok   our number is %X; others start at %s' % (mine, ', '.join('%X (%s)' % n for n in sorted(taken.items()))))
