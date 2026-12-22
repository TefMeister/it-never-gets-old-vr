# clinic_count.py -- where does the implant clinic limit the NUMBER of implants?   [ID FO-036]  Read-only, no game.
#   python clinic_count.py what <plugin:HEXID | EditorID> [...]   one record: type, winner, every plugin that has it
#   python clinic_count.py doctor                                 every winning dialogue line that names the doctor
#                                                                 (GetIsID 000EC7A3) with ALL its conditions decoded,
#                                                                 its spoken text and its result script
#   python clinic_count.py rec <plugin:HEXID | EditorID> [...]    one record: conditions decoded, script text, raw fields
#   python clinic_count.py names <regex>                          records whose EditorID matches
#   python clinic_count.py cond <function number> [param1 hex]    every winning INFO/PERK/PACK/QUST... condition using it
import os, re, struct, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import esm

DOCTOR = ('falloutnv.esm', 0xEC7A3)
OPS = {0: '==', 1: '!=', 2: '>', 3: '>=', 4: '<', 5: '<='}
RUNON = {0: 'Subject', 1: 'Target', 2: 'Reference', 3: 'CombatTarget', 4: 'LinkedReference'}
# condition function numbers (file numbers; the script opcode is this + 0x1000)
FN = {14: 'GetActorValue', 277: 'GetBaseActorValue', 495: 'GetPermanentActorValue', 72: 'GetIsID',
      58: 'GetStage', 59: 'GetStageDone', 74: 'GetGlobalValue', 53: 'GetScriptVariable', 79: 'GetQuestVariable',
      449: 'HasPerk', 47: 'GetItemCount', 56: 'GetQuestRunning', 76: 'GetPCMiscStat', 71: 'GetInFaction',
      80: 'GetLevel', 224: 'GetVATSMode', 77: 'GetRandomPercent', 27: 'GetCurrentAIPackage', 67: 'GetIsCurrentPackage',
      43: 'GetDisposition', 427: 'GetReputation', 573: 'GetReputationThreshold', 70: 'GetIsSex', 69: 'GetIsRace',
      50: 'GetTalkedToPC', 226: 'GetIsUsedItem', 182: 'GetEquipped', 362: 'HasMagicEffect', 223: 'IsSpellTarget',
      46: 'GetDead', 99: 'GetFactionRank', 45: 'GetLocked', 310: 'IsInList', 372: 'IsInList?', 451: 'GetQuestCompleted',
      546: 'GetObjectiveCompleted', 547: 'GetObjectiveDisplayed', 365: 'IsChild', 264: 'GetBarterGold',
      409: 'GetIsVoiceType', 438: 'GetIsCreatureType', 84: 'GetDeadCount', 359: 'GetPCFame', 480: 'GetIsAlignment'}

def find(s):
    if ':' in s:
        o, l = s.split(':')
        return (o.lower(), int(l, 16))
    r = esm.con.execute('select owner,local from records where edid=? collate nocase order by file desc limit 1',
                        (s,)).fetchone()
    if not r:
        raise SystemExit('no record ' + s)
    return (r[0].lower(), r[1])

def versions(key):
    return esm.con.execute('select file,type,edid,full,offset from records where owner=? collate nocase and local=? '
                           'order by file', key).fetchall()

def nm(fid, raw):
    k = esm.key_of(fid, raw)
    return '%s:%06X %s' % (k[0], k[1], esm.name_of(k)) if k else '0'

def ctda(fid, d):
    typ = d[0]
    val_raw = struct.unpack_from('<I', d, 4)[0]
    val = struct.unpack_from('<f', d, 4)[0]
    fn = struct.unpack_from('<H', d, 8)[0]
    p1, p2 = struct.unpack_from('<II', d, 12)
    run = struct.unpack_from('<I', d, 20)[0] if len(d) >= 24 else 0
    ref = struct.unpack_from('<I', d, 24)[0] if len(d) >= 28 else 0
    name = FN.get(fn, 'fn%d' % fn)
    if fn in (14, 277, 495):
        ps = esm.AV.get(p1, 'av%d' % p1)
    elif fn in (79, 53):
        ps = '%s var#%d' % (nm(fid, p1), p2)
    elif fn in (76,):
        ps = 'miscstat %d' % p1
    elif p1 > 0xFF or fn in (72, 74, 449, 47, 58, 59, 56, 71):
        ps = nm(fid, p1) + (' , %s' % (nm(fid, p2) if p2 > 0xFFFF else p2) if p2 else '')
    else:
        ps = '%d, %d' % (p1, p2)
    vs = ('GLOBAL ' + nm(fid, val_raw)) if typ & 4 else ('%g' % val)
    return '%s(%s) %s %s  [%s%s%s]  on %s%s   raw=%s' % (
        name, ps, OPS.get(typ >> 5, '?%d' % (typ >> 5)), vs, 'OR' if typ & 1 else 'AND',
        ' global' if typ & 4 else '', ' runOnTarget' if typ & 2 else '', RUNON.get(run, run),
        (' ref ' + nm(fid, ref)) if ref else '', d.hex())

def topic_of(fid, off):
    r = esm.con.execute("select edid,full,owner,local from records where file=? and type='DIAL' and offset<? "
                        "order by offset desc limit 1", (fid, off)).fetchone()
    return 'DIAL %s "%s" %s:%06X' % (r[0] or '', r[1] or '', r[2].lower(), r[3]) if r else '?'

def show(key, raw=False):
    vs = versions(key)
    if not vs:
        print('no record %s:%06X' % key); return
    fid, typ, edid, full, off = vs[-1]
    print('=' * 100)
    print('%s %s:%06X  edid=%s  "%s"   winner=%s   in: %s' % (typ, key[0], key[1], edid, full or '', esm.files[fid][1],
                                                           ', '.join(esm.files[v[0]][1] for v in vs)))
    _, flags, _, subs = esm.record(fid, off)
    if typ == 'INFO':
        print('   topic: ' + topic_of(fid, off))
    for t, d in subs:
        ts = t.decode('latin-1')
        if t == b'CTDA':
            print('   COND  ' + ctda(fid, d))
        elif t in (b'NAM1', b'RNAM', b'NAM2', b'SCTX', b'FULL', b'EDID', b'DESC', b'NNAM', b'CNAM') and len(d) > 4 or t == b'SCTX':
            txt = d.decode('latin-1').rstrip('\0')
            print('   %s  %s' % (ts, txt.replace('\r\n', '\n        ')))
        elif t in (b'SCRO', b'QSTI', b'TCLT', b'NAME', b'SCRI', b'TPIC', b'PNAM', b'ANAM', b'KNAM', b'TCLF') and len(d) == 4:
            print('   %s  %s' % (ts, nm(fid, struct.unpack('<I', d)[0])))
        elif t == b'SLSD':
            print('   SLSD  index=%d flags=%d' % (struct.unpack_from('<I', d, 0)[0], d[16] if len(d) > 16 else -1), end='')
        elif t == b'SCVR':
            print('  name=%s' % esm.zstr(d))
        elif raw or t in (b'DATA', b'FLTV', b'FNAM', b'SCHR'):
            print('   %s  %s' % (ts, d[:64].hex()))

def doctor():
    n = 0
    for key, (fid, typ, edid, full, off) in sorted(esm.winners(('INFO',)).items()):
        nd = esm.raw_in(fid, DOCTOR)
        if nd is None:
            continue
        flags, data = esm.raw_data(fid, off)
        if nd not in data:
            continue
        show(key); n += 1
    print('\n%d winning dialogue lines name the doctor' % n)

if __name__ == '__main__':
    cmd = sys.argv[1]
    if cmd == 'what':
        for s in sys.argv[2:]:
            k = find(s)
            for v in versions(k):
                print('%s:%06X %s %s "%s" in %s @%d' % (k[0], k[1], v[1], v[2], v[3] or '', esm.files[v[0]][1], v[4]))
    elif cmd == 'doctor':
        doctor()
    elif cmd == 'rec':
        for s in sys.argv[2:]:
            show(find(s), raw='--raw' in sys.argv)
    elif cmd == 'names':
        rx = sys.argv[2]
        for o, l, t, e, f, fi in esm.con.execute('select owner,local,type,edid,full,file from records where edid is not null'):
            if re.search(rx, e, re.I):
                print('%s:%06X %s %s "%s" in %s' % (o.lower(), l, t, e, f or '', esm.files[fi][1]))
    elif cmd == 'cond':
        want = int(sys.argv[2]); p = int(sys.argv[3], 16) if len(sys.argv) > 3 else None
        for key, (fid, typ, edid, full, off) in sorted(esm.winners(('INFO', 'PERK', 'PACK', 'QUST', 'MESG', 'TERM', 'RCPE', 'IDLE')).items()):
            flags, data = esm.raw_data(fid, off)
            if b'CTDA' not in data:
                continue
            _, _, _, subs = esm.record(fid, off)
            for t, d in subs:
                if t == b'CTDA' and struct.unpack_from('<H', d, 8)[0] == want and (p is None or struct.unpack_from('<I', d, 12)[0] == p):
                    print('%s %s:%06X %s [%s]  %s' % (typ, key[0], key[1], edid or '', esm.files[fid][1], ctda(fid, d)))
    elif cmd == 'quest':
        # every winning INFO whose QSTI is the given quest, and every winning record of any scripted type that holds the quest's raw id
        q = find(sys.argv[2]); n = 0
        for key, (fid, typ, edid, full, off) in sorted(esm.winners(('INFO',)).items()):
            nd = esm.raw_in(fid, q)
            if nd is None:
                continue
            flags, data = esm.raw_data(fid, off)
            if b'QSTI\x04\x00' + nd in data:
                show(key); n += 1
        print('\n%d winning dialogue lines belong to the quest' % n)
