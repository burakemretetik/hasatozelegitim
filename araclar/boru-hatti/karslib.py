import re, html, difflib, importlib.util, json
def load(p):
    s=importlib.util.spec_from_file_location(p,p); m=importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
def txt(x):
    x=re.sub(r'<li>','\n• ',x); x=re.sub(r'</(p|ul|li)>','\n',x)
    x=html.unescape(re.sub(r'<[^>]+>','',x)); return re.sub(r'\n\s*\n+','\n\n',x).strip()
def blocks(m):
    b=[("Giriş", txt(m.INTRO))]
    for i,(sid,h,k,body) in enumerate(m.SECTIONS,1):
        b.append((f"{i:02d} {h}", "Kısaca: "+k+"\n\n"+txt(body)))
    b.append(("Kaynaklar","\n".join("• "+t for u,t in m.SOURCES)))
    b.insert(0,("Başlık ve künye", m.TITLE+"\n"+m.LEAD+"\n"+" · ".join(m.BYLINE)))
    return b
def esc(s): return html.escape(s).replace("\n","<br>")
def diff(a,b):
    ta=re.findall(r'\S+\s*',a); tb=re.findall(r'\S+\s*',b)
    sm=difflib.SequenceMatcher(None,ta,tb,autojunk=False); L=[];R=[]
    for op,i1,i2,j1,j2 in sm.get_opcodes():
        A=esc(''.join(ta[i1:i2])); B=esc(''.join(tb[j1:j2]))
        if op=='equal': L.append(A); R.append(B)
        else:
            if A.strip(): L.append(f'<del>{A}</del>')
            if B.strip(): R.append(f'<ins>{B}</ins>')
    return ''.join(L),''.join(R), sm.ratio()
