from pathlib import Path
import json, hashlib, html, re, sys, xml.etree.ElementTree as ET
CHECK='--check' in sys.argv
REVIEW='--review-source' in sys.argv
ET.register_namespace('', 'http://www.w3.org/2000/svg')
p=Path(__file__).parent
catalog=json.loads((p/"locales.json").read_text(encoding="utf-8"))
langs=list(catalog)
e=html.escape
def write(name,s):
    f=p/name; b=s.encode("utf-8")
    if CHECK:
        if not f.is_file() or f.read_bytes()!=b: raise SystemExit("STALE: "+str(name))
    else:
        f.parent.mkdir(exist_ok=True,parents=True);f.write_bytes(b)
def alternate():
    base="https://claudioterzi82.github.io/TAC-Infinity/"
    return ''.join(f'<link rel="alternate" hreflang="{code}" href="{base}{"" if code=="it" else code+"/"}">' for code in langs)
def cultural(lang):
    return "https://terzosguardo.com/" + (lang+"/" if lang!="it" else "")
def nav(lang,sub):
    prefix="../" if sub else ""
    return '<div class="files language-nav" style="padding:10px 6vw" aria-label="Languages">'+''.join(f'<a href="{prefix}{"" if code=="it" else code+"/"}index.html"'+(' aria-current="page"' if lang==code else '')+f'>{e(catalog[code]["name"])}</a>' for code in langs)+'</div>'
def links(lang,sub):
    d=catalog[lang];prefix="../" if sub else ""
    return f'<div class="files"><a href="https://claudioterzi82.github.io/dimensione-infinito/universita/index.html">{e(d["univ"])}</a><a href="{cultural(lang)}">{e(d["news"])}</a><a href="{prefix}index.html">{e(d["original"])}</a></div>'
def academy_teaser(lang,sub):
    d=json.loads((p/"academy-locales.json").read_text(encoding="utf-8"))[lang]
    path=("../" if sub else "")+"academy/"+lang+"/index.html"
    return f'<section id="academy"><div class="eyebrow">OPEN ACADEMY / HUMANITAS</div><h2>{e(d["title"])}</h2><p>{e(d["subtitle"])}. {e(d["desc"])}</p><div class="files"><a href="{path}">{e(d["title"])} →</a></div></section>'
def potentia_teaser(lang, sub):
    d=json.loads((p/"potentia-locales.json").read_text(encoding="utf-8"))[lang]
    path=("../" if sub else "")+"potentia/"+lang+"/index.html"
    return f'<section id="potentia"><div class="eyebrow">{e(d["tag"])}</div><h2>{e(d["title"])}</h2><p class="lead">{e(d["lead"])}</p><p>{e(d["intro"])}</p><div class="files"><a href="{path}">{e(d["title"])} →</a></div></section>'
def case(lang):
    d=catalog[lang]
    return f'<section id="traccia"><div class="eyebrow">TRACCIA / CASE STUDY</div><h2>{e(d["caseTitle"])}</h2><p>{e(d["caseText"])}</p><p>{e(d["caseHyp"])}</p></section>'
def culture(lang,sub):
    d=catalog[lang]
    return f'<section id="cultura"><div class="eyebrow">CULTURA / HUMANITAS</div><h2>{e(d["links"])}</h2><p>{e(d["culture"])}</p>{links(lang,sub)}</section>'
base=(p/"index.html").read_text(encoding="utf-8")
# The original edition is retained verbatim apart from marked, reversible additions.
def strip(s):
    return re.sub(r'<!-- TAC-L10N START -->.*?<!-- TAC-L10N END -->','',s,flags=re.S)
original=strip(base)
expected=hashlib.sha256(original.encode()).hexdigest()
lock=p/"localization-source.json"
if lock.exists():
    old=json.loads(lock.read_text(encoding="utf-8"))
    if old["canonical_source_sha256"]!=expected and (CHECK or not REVIEW):
        raise SystemExit("Canonical source changed. Review all translations, then run --review-source.")
assert original.count("</nav>")==1 and original.count('<section id="prova">')==1
insertion='<!-- TAC-L10N START -->'+nav("it",False)+'<!-- TAC-L10N END -->'
sections='<!-- TAC-L10N START -->'+case("it")+culture("it",False)+'<!-- TAC-L10N END -->'
italian=original.replace("</head>","<!-- TAC-L10N START -->"+alternate()+"<!-- TAC-L10N END --></head>",1).replace("</nav>",'<!-- TAC-L10N START --><a href="#traccia">TRACCIA</a><a href="#cultura">CULTURA</a><!-- TAC-L10N END --></nav>'+insertion,1).replace('<section id="prova">',sections+'<section id="prova">',1)
italian=italian.replace("<main>","<main><!-- TAC-L10N START -->"+potentia_teaser("it",False)+academy_teaser("it",False)+"<!-- TAC-L10N END -->",1)
write("index.html",italian)
css=re.search(r'<style>(.*?)</style>',original,re.S).group(1)
css+="\n.language-nav{padding:10px 6vw;background:#f6f5f0}.language-nav [aria-current=page]{background:#006b64;color:white}.translated-figure{max-width:760px;margin:auto}.translated-figure img{width:100%;height:auto}.files a{overflow-wrap:anywhere} .language-nav a{font-weight:650} nav{position:static} .mathline{font-family:Georgia,serif}"
imgs={0:"02-analogy",1:"03-nine-dimensions",2:"04-feedback",4:"05-dimensione",5:"07-results-dependent",7:"09-evidence"}
labels=json.loads((p/"graphic-labels.json").read_text(encoding="utf-8"))
def graphic(name,lang):
    return f"graphics/{name}.svg"
for lang in langs:
    if lang=="it":continue
    for source in sorted((p/"graphics").glob("*.svg")):
        name=source.stem
        root=ET.parse(source).getroot()
        mapping=labels.get(name,{}).get(lang,{})
        found=set()
        for el in root.iter():
            if el.tag.endswith("}text") and el.text in mapping:
                old=el.text;new=mapping[old];found.add(old);el.text=new
                try:
                    size=float(el.get("font-size","15"))
                    if len(new)>len(old)*1.12:
                        el.set("font-size",str(round(size*max(.72,len(old)/len(new)),1)))
                except ValueError:pass
        assert set(mapping)==found,(name,lang,set(mapping)-found)
        root.set("aria-label",catalog[lang]["title"]+" — "+name)
        write(f"{lang}/graphics/{name}.svg",ET.tostring(root,encoding="unicode"))
def figure(i,lang):
    if i not in imgs:return ""
    return f'<figure class="translated-figure"><img src="{graphic(imgs[i],lang)}" alt="{e(catalog[lang]["chapters"][i][0])}"><figcaption>{e(catalog[lang]["chapters"][i][0])}</figcaption></figure>'
for lang in langs:
    if lang=="it":continue
    d=catalog[lang];body=potentia_teaser(lang,True)+academy_teaser(lang,True)
    for i,(title,para) in enumerate(d["chapters"]):
        body+=f'<section id="s{i+1}"><div class="eyebrow">{i+1:02d} / {e(d["nav"][i])}</div><h2>{e(title)}</h2><p>{e(para)}</p>{figure(i,lang)}'
        if i==4:
            body+=f'<figure class="translated-figure"><img src="graphics/10-human-substrate.svg" alt="HUMANITAS"><figcaption>HUMANITAS</figcaption></figure>'+links(lang,True)
        if i==5:
            body+='<figure class="translated-figure"><img src="graphics/06-conditions.svg" alt="TAC-001"><img src="graphics/08-results-independent.svg" alt="TAC-001 control"><figcaption>TAC-001</figcaption></figure><div class="files"><a href="../experiment.py">Python</a><a href="../results/runs.csv">CSV</a><a href="../results/summary.json">JSON</a><a href="../PROTOCOL.md">PROTOCOL (IT)</a></div>'
        body+="</section>"
        if i==4:body+=case(lang)+culture(lang,True)
    body+=f'<section id="sources"><h2>{e(d["nav"][8])}</h2><div class="files"><a href="../theory.json">TAC JSON</a><a href="../human-substrate.json">HUMANITAS JSON</a><a href="../REFERENCES.md">DOI / arXiv</a><a href="../INTENTIO.md">INTENTIO</a><a href="../SHA256SUMS.txt">SHA-256</a></div></section>'
    page=f'<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>T.A.C. ∞ — {e(d["title"])}</title>{alternate()}<style>{css}</style></head><body><header><div class="hero"><div><div class="kicker">R³∞ / R3-ATMOSFERA-001</div><h1>T.A.C. ∞</h1><h2>{e(d["title"])}</h2><p>{e(d["author"])}</p><p>{e(d["adapt"])}</p></div><img src="graphics/01-cover.svg" alt="T.A.C. ∞" style="width:100%;max-width:450px"></div></header>{nav(lang,True)}<nav>'+''.join(f'<a href="#s{i+1}">{e(label)}</a>' for i,label in enumerate(d["nav"][:8]))+f'<a href="#traccia">TRACCIA</a><a href="#cultura">CULTURA</a><a href="#sources">{e(d["nav"][8])}</a></nav><main>{body}</main><footer>{e(d["rights"])}</footer></body></html>'
    write(f"{lang}/index.html",page)
# Store the hash of the unmodified source edition, so that future changes require review.
expected=hashlib.sha256(original.encode()).hexdigest()
write("localization-source.json",json.dumps({"canonical_source_sha256":expected,"languages":langs,"status":"four localized reading adaptations; Italian canonical original; graphics localized; Latin identifiers preserved","update":"Run python build_locales.py after reviewed catalog updates; if canonical source changed use --review-source only after translation review. Run python build_locales.py --check to detect stale outputs. No external API or private-data access."},ensure_ascii=False,indent=2)+"\n")
write("CULTURA.md","# CULTURA — patrimonio pubblico\n\n"+catalog["it"]["culture"]+"\n\n"+"\n".join(f"- {catalog[k]['name']}: {cultural(k)}" for k in langs)+"\n\nUniversità: https://claudioterzi82.github.io/dimensione-infinito/universita/index.html\n\n"+catalog["it"]["caseTitle"]+"\n\n"+catalog["it"]["caseText"]+"\n\n"+catalog["it"]["caseHyp"]+"\n\n© 2026 Claudio Terzi.\n")
write("cultural-links.json",json.dumps({"schema":"TAC-CULTURE/1","author":"Claudio Terzi","role":"public cultural references, no data ingestion","terzo_sguardo":{k:cultural(k) for k in langs},"university":"https://claudioterzi82.github.io/dimensione-infinito/universita/index.html","historical_case":{"status":"partially_documented","user_reported_years":5,"full_corpus_verified":False,"local_import_folders":"placeholders only as observed on 2026-12-09","hypothesis":"deferred functional value of preserved artifacts; proposed, not tested"}},ensure_ascii=False,indent=2)+"\n")
print("Generated 5-language navigation, 4 localized reading editions, TRACCIA and CULTURA.")
