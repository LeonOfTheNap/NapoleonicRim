# Regenerates Languages/<lang>/DefInjected for every version folder from zh.py.
# Usage: python3 gen.py <repo> ChineseSimplified
#        python3 gen.py <repo> ChineseTraditional s2tw   (needs: pip install opencc-python-reimplemented)
import sys, os, json, collections
from xml.sax.saxutils import escape
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import zh, extract

repo, lang, conv = sys.argv[1], sys.argv[2], (sys.argv[3] if len(sys.argv)>3 else None)
cc = None
if conv:
    import opencc; cc = opencc.OpenCC(conv)
def T(s): return cc.convert(s) if cc else s

folders = ['1.3','1.4','1.5','1.6','1.7','Mods/RocketsMedals']
missing = set(); skipped=set(); count=0
for f in folders:
    es = extract.extract(os.path.join(repo,f))
    files = collections.OrderedDict()
    for e in es:
        if isinstance(e['en'], list):
            tr = [zh.RULES.get(x) for x in e['en']]
            if any(t is None for t in tr):
                skipped.add(e['defName']); continue
            val = tr
        else:
            val = zh.OVERRIDES.get((e['type'], e['path'].split('.')[-1], e['en'])) or zh.ZH.get(e['en'])
            if val is None:
                missing.add(e['en']); continue
        key = (e['type'], os.path.splitext(os.path.basename(e['src']))[0])
        files.setdefault(key, []).append((e, val))
    for (dtype, base), items in files.items():
        out = os.path.join(repo, f, 'Languages', lang, 'DefInjected', dtype, base + '.xml')
        os.makedirs(os.path.dirname(out), exist_ok=True)
        lines = ['<?xml version="1.0" encoding="utf-8"?>', '<LanguageData>']
        last = None
        for e, val in items:
            if e['defName'] != last:
                if last is not None: lines.append('')
                lines.append(f'  <!-- {e["defName"]} -->')
                last = e['defName']
            tag = f"{e['defName']}.{e['path']}"
            if isinstance(val, list):
                lines.append(f'  <!-- EN: {len(val)} rules -->')
                lines.append(f'  <{tag}>')
                for v in val: lines.append(f'    <li>{escape(T(v))}</li>')
                lines.append(f'  </{tag}>')
            else:
                en = e['en'].replace('--','- -')
                lines.append(f'  <!-- EN: {en} -->')
                lines.append(f'  <{tag}>{escape(T(val))}</{tag}>')
            count += 1
        lines.append('</LanguageData>')
        open(out,'w',encoding='utf-8').write('\n'.join(lines)+'\n')
# keyed
out = os.path.join(repo,'Languages',lang,'Keyed','NW_Medals.xml')
os.makedirs(os.path.dirname(out), exist_ok=True)
lines=['<?xml version="1.0" encoding="utf-8"?>','<LanguageData>']
for k,v in zh.KEYED.items(): lines.append(f'  <{k}>{escape(T(v))}</{k}>')
lines.append('</LanguageData>')
open(out,'w',encoding='utf-8').write('\n'.join(lines)+'\n')
print('entries', count, 'missing', len(missing), 'skipped rulepacks', sorted(skipped))
for m in sorted(missing): print('MISSING:', m)
