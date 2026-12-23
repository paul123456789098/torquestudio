import re,sys
f=sys.argv[1]; pats=sys.argv[2:]
s=open(f,encoding='utf-8',errors='ignore').read()
out=[];i=0
while True:
    a=s.find('<style',i)
    if a<0: break
    b=s.find('>',a); e=s.find('</style>',b); st=s[b+1:e]; i=e
    st=re.sub(r'/\*[^*]*\*+(?:[^/*][^*]*\*+)*/','',st)
    # walk with media context
    ctx=[];buf='';j=0
    while j<len(st):
        c=st[j]
        if c=='{':
            sel=' '.join(buf.split()); buf=''
            if sel.startswith('@') and not sel.startswith(('@font-face','@property')):
                ctx.append(sel)
            else:
                k=st.find('}',j); body=' '.join(st[j+1:k].split())
                if any(re.search(p,sel) for p in pats): out.append((' '.join(ctx),sel,body))
                j=k
        elif c=='}':
            if ctx: ctx.pop()
            buf=''
        elif c==';' and not ctx and buf.strip().startswith('@'): buf=''
        else: buf+=c
        j+=1
print('==',f)
for c,sel,b in out: print(('  ['+c[:60]+'] ' if c else '  ')+sel[:120]+' {'+b[:300]+'}')
