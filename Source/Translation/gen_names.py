# Writes Chinese pawn-name lists from names/*.map (English=Chinese pairs, '|' separated),
# keeping the English line order. Usage: python3 gen_names.py <repo> [ChineseTraditional s2tw]
import sys, os
here = os.path.dirname(os.path.abspath(__file__))
repo = sys.argv[1]; lang = sys.argv[2] if len(sys.argv) > 2 else 'ChineseSimplified'
cc = None
if len(sys.argv) > 3:
    import opencc; cc = opencc.OpenCC(sys.argv[3])
en_dir = os.path.join(repo, 'Languages', 'English', 'Strings')
for sub in ('Names', 'Words/Noun'):
    d = os.path.join(en_dir, sub)
    for fn in sorted(os.listdir(d)):
        base = fn[:-4]
        mp = os.path.join(here, 'names', base + '.map')
        m = dict(x.split('=') for x in open(mp, encoding='utf-8').read().strip().split('|'))
        src = [l.rstrip('\r\n') for l in open(os.path.join(d, fn), encoding='utf-8-sig')]
        out = [m[s] for s in src if s]
        if cc: out = [cc.convert(x) for x in out]
        od = os.path.join(repo, 'Languages', lang, 'Strings', sub); os.makedirs(od, exist_ok=True)
        open(os.path.join(od, fn), 'w', encoding='utf-8').write('\n'.join(out) + '\n')
        print(lang, sub, fn, len(out))
