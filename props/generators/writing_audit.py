#!/usr/bin/env python3
"""Style audit for campaign text. Usage: python3 -I props/generators/writing_audit.py
Flags AI-style tells (dashes, 'not X but Y', triads, stock words, -ing tails, throat-clearing),
and reports reading grade (Flesch-Kincaid) and sentence length for kid-facing text.
Syllable counts are a rough heuristic, so treat grades as estimates."""
import re,html,glob,sys,statistics
def strip(t):
    t=re.sub(r'<(script|style)[^>]*>.*?</\1>',' ',t,flags=re.S)
    t=re.sub(r'<br\s*/?>|</(p|div|li|tr|h\d|td)>','\n',t)
    t=html.unescape(re.sub(r'<[^>]+>',' ',t))
    return re.sub(r'[ \t]+',' ',t)
def sentences(t):
    t=re.sub(r'\s+',' ',t)
    return [s.strip() for s in re.split(r'(?<=[.!?])["\')]*\s+(?=[A-Z"\'(])',t) if len(s.split())>=3]
def syl(w):
    w=re.sub(r'[^a-z]','',w.lower())
    if not w: return 0
    if len(w)<=3: return 1
    w=re.sub(r'(?:[^laeiouy]es|ed|[^laeiouy]e)$','',w); w=re.sub(r'^y','',w)
    return max(1,len(re.findall(r'[aeiouy]{1,2}',w)))
def fk(t):
    ss=sentences(t); ws=re.findall(r"[A-Za-z']+",t)
    if not ss or not ws: return None
    return round(0.39*len(ws)/len(ss)+11.8*sum(syl(w) for w in ws)/len(ws)-15.59,1), round(len(ws)/len(ss),1), len(ss)
DEAD="delve|tapestry|testament|a symphony of|a dance of|nestled|bustling|vibrant|boasts|whimsical|navigate the|at its core|in a world where|it's worth noting|ultimately|in summary|that said|serves as|stands as|crucial|pivotal|seamless|robust|elevate|leverage|foster|landscape|ensure|ensuring|realm of|journey|unlock"
PAT={
 'dash':r'—|–|&mdash;|&ndash;| -- ',
 'not-X-but-Y':r"\bnot (?:just |only |a |an |the )?[^.;:]{1,45}?,? but\b|\b(?:isn't|aren't|wasn't|doesn't|don't|does not|is not)\b[^.;:]{1,50}?[,;] (?:it's|it is|they're|but)\b",
 'dead-word':r'\b(?:'+DEAD+r')\b',
 'ing-tail':r',\s+(?:ensuring|making|allowing|creating|giving|providing|helping|keeping|leaving|turning|adding)\s[^.]{3,60}\.',
 'throat-clear':r"\b(?:it's important to|it is important to|note that|keep in mind|in order to|it should be noted|remember that)\b",
}
TRIAD=re.compile(r"\b([A-Za-z'-]+(?: [A-Za-z'-]+){0,2}), ([A-Za-z'-]+(?: [A-Za-z'-]+){0,2}),? (?:and|or) ([A-Za-z'-]+(?: [A-Za-z'-]+){0,2})\b")
IDIOM=r"\b(?:piece of cake|break the ice|under the weather|keep an eye|hit the road|cost an arm|raining cats|on the fence|ballpark|beat around|bite the bullet|call it a day|spill the beans|in the same boat|take a rain check|hold your horses|out of the blue|tongue in cheek|a blessing in disguise|elephant in the room|think outside the box)\b"
def audit(name,text,kid=False,verbose=True):
    out=[]
    for k,p in PAT.items():
        for m in re.finditer(p,text,flags=re.I):
            s=max(0,m.start()-45); out.append((k,text[s:m.end()+40].replace('\n',' ').strip()))
    for m in TRIAD.finditer(text):
        out.append(('triad',m.group(0)))
    for m in re.finditer(IDIOM,text,flags=re.I): out.append(('idiom',m.group(0)))
    return out
KID_FILES=['props/session-3/starter-sheets.html','props/session-3/gate-and-ledger.html','props/session-3/lead-cards.html']
def main():
    import os
    root=os.path.abspath(os.path.join(os.path.dirname(__file__),'..','..'))
    files=[f for f in glob.glob(root+'/**/*',recursive=True) if f.endswith(('.md','.html')) and '/legacy/' not in f and '.claude' not in f and 'sheets.html' not in f and 'cards.html' not in f and 'gate-and-ledger.html' not in f]
    tot={}
    for f in sorted(files):
        t=open(f).read(); t=strip(t) if f.endswith('.html') else t
        for k,s in audit(f,t):
            if k=='triad': continue
            tot.setdefault(k,[]).append((f.replace(root+'/',''),s))
    print('PATTERN HITS (triads skipped; check read-aloud by eye):')
    for k,v in tot.items():
        print(f'  {k}: {len(v)}')
        for f,s in v[:15]: print(f'     {f}: ...{s}')
    if not tot: print('  none')
    print('\nREAD-ALOUD (companion): sentences over 4, triads, long sentences')
    comp=open(root+'/sessions/session-3-companion.html').read()
    for i,r in enumerate(re.findall(r'<div class="read">(.*?)</div>',comp,flags=re.S),1):
        t=re.sub(r'\s+',' ',strip(r)).strip(); ss=sentences(t)
        flags=[]
        if len(ss)>4: flags.append(f'{len(ss)} sentences')
        if any(len(s.split())>24 for s in ss): flags.append('sentence over 24 words')
        tri=[m.group(0) for m in TRIAD.finditer(t)]
        if tri: flags.append('triad: '+'; '.join(tri))
        if flags: print(f'  block {i}: '+' | '.join(flags))
    print('\nKID-FACING TEXT: reading grade, average words per sentence (labels and numbers inflate the grade)')
    for f in KID_FILES:
        t=strip(open(os.path.join(root,f)).read()); r=fk(t)
        print(f'  {f}: grade {r[0]}, avg {r[1]} words/sentence')
if __name__=='__main__':
    main()
