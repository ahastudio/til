import re,sys,unicodedata
def w(s): return sum(2 if unicodedata.east_asian_width(c) in 'WF' else 1 for c in s)
for p in sys.argv[1:]:
    L=open(p).read().split('\n'); fence=False; out=[]
    for i,l in enumerate(L,1):
        if l.startswith('```'): fence=not fence; continue
        if fence: continue
        if not l.strip() or l.startswith(('#','|','[^','<','원문','영문판','HN 토론','Lobste','GN 토론','Show','Ask','Tell','Launch','영상','논문','---','>')): 
            continue
        if re.match(r'\s*([-*]|\d+\.)\s',l):
            if l[0]==' ': out.append((i,'indent-list',l[:30]))
            if w(l)>80: out.append((i,f'wide{w(l)}',l[:30]))
            continue
        if l[0]==' ': out.append((i,'indent',l[:30]))
        if w(l)>80: out.append((i,f'wide{w(l)}',l[:30]))
        t=re.sub(r'`[^`]*`','',l); t=re.sub(r'\[\^[^\]]*\]','',t)
        if re.search(r'[다요까][.?!]\s+\S',t) and not re.search(r'\d\.\s\d',t): out.append((i,'multi-sentence',l[:30]))
        if len(l.strip())<=2 and i>1 and L[i-2].strip(): out.append((i,'short-tail',l))
    print(p,len(out)); [print('  ',o) for o in out[:12]]
