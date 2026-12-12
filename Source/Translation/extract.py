import sys, os, json, re
import xml.etree.ElementTree as ET
import copy

TEXT_FIELDS = {'label','description','labelShort','jobString','reportString','pawnSingular','pawnsPlural',
 'leaderTitle','deathMessage','labelNoun','gerund','spectatorsLabel','spectatorGerund','ritualExpectedDesc',
 'labelMale','labelFemale','labelPlural','labelMalePlural','labelFemalePlural','customLabel','fixedName',
 'labelNounPretty','title','titleShort','labelSocial','verb','beginLetter','beginLetterLabel','letterLabel','letterText',
 'baseInspectLine','description','skillLabel','pawnLabel','labelTendedWell','labelTended','labelSolidTended',
 'inspectString','useLabel','outOfFuelMessage','fuelLabel','fuelGizmoLabel','headerTip','tip','text'}
LIST_TEXT = {'rulesStrings'}
SKIP_DEFS = {'SoundDef'}

def load_defs(folder):
    defs=[]
    for root,_,files in os.walk(folder):
        for f in sorted(files):
            if f.endswith('.xml'):
                p=os.path.join(root,f)
                t=ET.parse(p).getroot()
                if t.tag!='Defs': continue
                for d in t: 
                    if isinstance(d.tag,str): defs.append((p,d))
    return defs

def merge(parent, child):
    res=copy.deepcopy(parent)
    for k in list(res.attrib): 
        if k in ('Abstract','Name'): del res.attrib[k]
    res.attrib.update({k:v for k,v in child.attrib.items()})
    for c in child:
        if not isinstance(c.tag,str): continue
        ex=res.find(c.tag)
        if ex is not None and len(c) and len(ex) and c.attrib.get('Inherit','true').lower()!='false' and all(x.tag=='li' for x in c):
            for li in c: ex.append(copy.deepcopy(li))
        elif ex is not None and len(c) and len(ex) and not all(x.tag=='li' for x in c):
            new=merge(ex,c); res.remove(ex); res.append(new)
        else:
            if ex is not None: res.remove(ex)
            res.append(copy.deepcopy(c))
    return res

def resolve(defs):
    named={}
    for p,d in defs:
        if 'Name' in d.attrib: named[(d.tag,d.attrib['Name'])]=d
        if 'Name' in d.attrib: named.setdefault(('*',d.attrib['Name']),d)
    cache={}
    def r(d):
        par=d.attrib.get('ParentName')
        if not par: return d
        pd=named.get((d.tag,par)) or named.get(('*',par))
        if pd is None: return d
        return merge(r(pd), d)
    return [(p,r(d)) for p,d in defs]

def walk(el, path, out):
    for i,c in enumerate([x for x in el if isinstance(x.tag,str)]):
        tag=c.tag
        if el.tag in ('li',) or tag=='li':
            pass
        name = str(sum(1 for x in list(el)[:list(el).index(c)] if isinstance(x.tag,str) and x.tag=='li')) if tag=='li' else tag
        sub = path+[name]
        if tag in LIST_TEXT:
            items=[li.text for li in c if li.tag=='li']
            out.append(('.'.join(sub), items))
        elif tag in TEXT_FIELDS and len(c)==0 and c.text and c.text.strip():
            out.append(('.'.join(sub), c.text.strip()))
        elif len(c):
            walk(c, sub, out)

def extract(folder):
    defs=resolve(load_defs(folder))
    res=[]
    for p,d in defs:
        if d.attrib.get('Abstract','').lower()=='true': continue
        dn=d.find('defName')
        if dn is None or d.tag in SKIP_DEFS: continue
        out=[]
        walk(d,[],out)
        for path,txt in out:
            if path=='defName': continue
            res.append(dict(type=d.tag, defName=dn.text.strip(), path=path, en=txt, src=os.path.relpath(p,folder)))
    return res

if __name__=='__main__':
    allres={}
    for f in sys.argv[2:]:
        allres[f]=extract(os.path.join(sys.argv[1],f))
    json.dump(allres, sys.stdout, ensure_ascii=False, indent=1)
