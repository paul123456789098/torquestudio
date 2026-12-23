import re,sys
# rules.py file regex [maxlen]   css rules whose selector matches
s=open(sys.argv[1],encoding='utf-8',errors='ignore').read()
css=s if sys.argv[1].endswith('.css') else '\n'.join(re.findall(r'<style[^>]*>(.*?)</style>',s,re.S))
css=re.sub(r'/\*.*?\*/','',css,flags=re.S); pat=sys.argv[2]; ml=int(sys.argv[3]) if len(sys.argv)>3 else 420
stack=[]
for m in re.finditer(r'([^{}]*)([{}])',css):
    t,b=m.groups()
    if b=='{': stack.append(t.strip().split(';')[-1].strip())
    elif stack:
        sel=stack.pop()
        if not sel.startswith('@') and re.search(pat,sel): print((' '.join(x for x in stack if x.startswith('@')))[:70],'|',sel[-160:].replace('\n',' '),'{',t.strip()[:ml].replace('\n',' '),'}')
