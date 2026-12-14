"""Build-time search index of every page (title, description, headings, short excerpt)."""
import glob, os, re, json, html as H
from tpl import ROOT
def strip(s): return H.unescape(re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',s))).strip()
def build():
    out=[]
    for f in sorted(glob.glob(os.path.join(ROOT,'**/*.html'),recursive=True)):
        rel=os.path.relpath(f,ROOT)
        if rel.startswith(('_build','film/','assets/')) or rel in('404.html','offline.html'): continue
        s=open(f,encoding='utf-8').read()
        url='/'+rel[:-5]; url=re.sub(r'/?index$','',url) or '/'
        t=re.search(r'<title>(.*?)</title>',s,re.S); title=strip(t.group(1)).split(' · ')[0] if t else url
        d=re.search(r'<meta name="description" content="([^"]*)"',s); desc=H.unescape(d.group(1)) if d else ''
        main=re.search(r'<main[^>]*>(.*)</main>',s,re.S); m=main.group(1) if main else s
        m=re.sub(r'<(script|style|svg|template)[\s\S]*?</\1>','',m)
        heads=[strip(x) for x in re.findall(r'<h[1-3][^>]*>(.*?)</h[1-3]>',m,re.S)]
        text=strip(m)
        out.append({'u':url,'t':title,'d':desc,'h':[h for h in heads if h][:12],'x':text[:1600]})
    with open(os.path.join(ROOT,'assets','search-index.json'),'w') as fh: json.dump(out,fh,ensure_ascii=False,separators=(',',':'))
    print('search index',len(out))
