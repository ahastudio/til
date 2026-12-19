import sys,re,unicodedata
MAXW=80; MINW=24
def W(s): return sum(2 if unicodedata.east_asian_width(c) in 'WF' else 1 for c in s)
EX=re.compile(r'^(\||\[\^|<|#|원문:|영문판:|트윗:|HN 토론:|Lobste\.rs 토론:|GN 토론:|Show GN:|Show HN:|Ask GN:|Ask HN:|Tell HN:|Launch HN:|영상:|논문:|---|>|\s*([-*]|\d+\.)\s|\s|!\[)')
END=re.compile(r'(?:[.?!:][”’)\]]*(?:\[\^[^\]]+\])*|[.?!][”’)\]]*)$')
def masked(l):
    m=[False]*len(l); bt=False; br=0; pr=0
    for i,c in enumerate(l):
        if c=='`': bt=not bt; m[i]=True; continue
        if bt: m[i]=True; continue
        if c=='[': br+=1
        if br or pr: m[i]=True
        if c==']': br=max(0,br-1)
        if c=='(' and i>0 and l[i-1]==']': pr+=1; m[i]=True
        if c==')' and pr: pr-=1
    for mo in re.finditer(r'\*\*[^*]+\*\*',l):
        for k in range(mo.start(),mo.end()): m[k]=True
    return m
def sentences(l):
    m=masked(l); out=[]; s=0
    for mo in re.finditer(r'[.?!][”’)\]]*(?:\[\^[^\]]+\])*(?= \S)',l):
        e=mo.end(); i=mo.start()
        if m[i]: continue
        prev=l[i-1] if i>0 else ''
        if not re.match(r'[가-힣)\]”’]',prev): continue
        if m[e]: continue
        out.append(l[s:e]); s=e+1
    out.append(l[s:]); return [x for x in out if x]
CONN=re.compile(r'(?:고|며|는데|지만|면서|으나|라서|도록|면|인데도|때문에|로서|에서|이며|하며|해서|어서|으며|하고|니|데|서|은|는)$')
COUNTER=re.compile(r'^(개|명|건|곳|원|배|일|월|년|번|조|억|만|천|%|퍼센트|가지|시간|분|초|단계|차례|줄|칸|장|권|대|종|종류|위)(?![가-힣])|^(개|명|건|곳|원|배|일|월|년|번|가지|단계)[가-힣]*')
def cost_break(left,right):
    # penalty for breaking between token `left` and token `right`
    p=0
    if left.endswith(',') : p-=14
    elif re.search(r'(고|며|는데|지만|면서|으나|라서|도록|인데도|때문에|으며|하고|해서|어서|하면|으면|면)$',left): p-=10
    elif re.search(r'(은|는|이|가|을|를|에|의|와|과|도|로|으로)$',left) and len(left)>1: p+=2
    else: p+=8
    if re.search(r'\d$',left) and COUNTER.match(right): p+=30
    if len(right)<=2 and re.match(r'^[가-힣]{1,2}[.,]?$',right): p+=6
    if left.endswith(('(','“','"')): p+=30
    return p
STRONG=re.compile(r'(,|고|며|는데|는데도|지만|면서|으나|라서|도록|인데도|때문에|으며|하고|해서|어서|하면|으면|이며|[가-힣]{2,}(?<!에)(?<!로)서)$')
JOSA=re.compile(r'(은|는|이|가|을|를|에|의|와|과|도|로|으로|에서|에게)$')
def bcost(left,right):
    """cost of breaking between token left and token right (lower = better)."""
    lt=re.sub(r'(\[\^[^\]]+\])+$','',left)
    if STRONG.search(lt) and len(lt)>=2: c=-15
    elif JOSA.search(lt) and len(lt)>1: c=0
    else: c=12
    if re.search(r'\d$',left) and COUNTER.match(right): c+=60
    if len(right)<=2 and re.match(r'^[가-힣]{1,2}[.,]?$',right): c+=8
    if left.endswith(('(','“','"')): c+=60
    return c
def wrap(s,maxw=MAXW):
    """Fewest lines possible (each at most 80 columns), lines as full as the
    clause boundaries allow, no orphan fragment."""
    if W(s)<=maxw: return [s]
    m=masked(s)
    pos=[i for i,c in enumerate(s) if c==' ' and not m[i]]
    pieces=[];a=0
    for i in pos: pieces.append(s[a:i]); a=i+1
    pieces.append(s[a:])
    n=len(pieces)
    if n<2: return [s]
    pw=[W(x) for x in pieces]
    pre=[0]
    for x in pw: pre.append(pre[-1]+x)
    def seg(i,j): return pre[j]-pre[i]+(j-i-1)
    total=seg(0,n); INF=10**9
    for minw in (MINW,12,0):
        for k in range(-(-total//maxw), n+1):
            target=total/k
            dp=[[(INF,None)]*(n+1) for _ in range(k+1)]; dp[0][0]=(0,None)
            for l in range(1,k+1):
                for j in range(1,n+1):
                    for i in range(l-1,j):
                        if dp[l-1][i][0]>=INF: continue
                        w=seg(i,j)
                        if w>maxw: continue
                        if k>1 and w<minw: continue
                        c=dp[l-1][i][0]+((w-target)**2)/40
                        if i>0: c+=bcost(pieces[i-1],pieces[i])
                        if c<dp[l][j][0]: dp[l][j]=(c,i)
            if dp[k][n][0]<INF:
                idx=n;l=k;cuts=[]
                while l>0:
                    i=dp[l][idx][1]; cuts.append((i,idx)); idx=i; l-=1
                return [' '.join(pieces[i:j]) for i,j in reversed(cuts)]
    return [s]
LIST=re.compile(r'^(\s*)([-*+]|\d+\.)\s+(\S.*)$')
def process(p):
    L=open(p).read().split('\n'); out=[]; inf=False; buf=None; i=0
    def flush():
        nonlocal buf
        if buf is not None:
            for sent in sentences(buf): out.extend(wrap(sent))
            buf=None
    while i<len(L):
        l=L[i]
        if l.startswith('```'): flush(); inf=not inf; out.append(l); i+=1; continue
        if inf or not l.strip(): flush(); out.append(l); i+=1; continue
        m=LIST.match(l)
        if m and not inf:
            flush()
            ind,mark,text=m.groups()
            if text.startswith('[') and '](#' in text:
                out.append(l); i+=1; continue
            cont=ind+' '*(len(mark)+1)
            parts=[text]; j=i+1
            while j<len(L) and L[j].strip() and not LIST.match(L[j]) and L[j].startswith(cont) and not L[j].startswith('```'):
                parts.append(L[j].strip()); j+=1
            item=' '.join(parts)
            first=ind+mark+' '
            lines=[]
            for sent in sentences(item): lines.extend(wrap(sent,MAXW-len(first)))
            out.append(first+lines[0])
            out.extend(cont+x for x in lines[1:])
            i=j; continue
        if EX.match(l): flush(); out.append(l); i+=1; continue
        buf = l if buf is None else buf+' '+l
        if END.search(l): flush()
        i+=1
    flush()
    open(p,'w').write('\n'.join(out))
for p in sys.argv[1:]: process(p)
