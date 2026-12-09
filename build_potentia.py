from pathlib import Path
import json,html,re,sys
p=Path(__file__).parent
spec=json.loads((p/"potentia.json").read_text(encoding="utf-8"))
locales=json.loads((p/"potentia-locales.json").read_text(encoding="utf-8"))
summary=json.loads((p/"results/potentia-summary.json").read_text(encoding="utf-8"))["summary"]
e=html.escape
check="--check" in sys.argv
def write(path,s):
    f=p/path
    b=s.encode("utf-8")
    if check: assert f.is_file() and f.read_bytes()==b, str(path)
    else: f.parent.mkdir(parents=True,exist_ok=True);f.write_bytes(b)
def chart(d):
    # SVG chart and a tabular alternative use the same observed numbers.
    colors=["#386c73","#b38236","#7767a2","#a4aaa9"]
    policies=["present","diverse","random","empty"];scenarios=["stable","uncertain","shift"]
    parts=['<svg viewBox="0 0 760 395" role="img" aria-label="'+e(d["metric"])+'" xmlns="http://www.w3.org/2000/svg" font-family="system-ui,sans-serif">']
    for v in range(0,51,10):
        y=310-v*5
        parts.append(f'<line x1="62" y1="{y}" x2="742" y2="{y}" stroke="#d3e2dd"/><text x="50" y="{y+4}" text-anchor="end" font-size="12" fill="#41585b">{v}%</text>')
    for i,sc in enumerate(scenarios):
        x=89+i*226
        for j,m in enumerate(policies):
            v=summary[sc]["0"]["mean_pct"][m];xx=x+j*43;y=310-v*5
            parts.append(f'<rect x="{xx}" y="{y}" width="34" height="{v*5}" fill="{colors[j]}"/><text x="{xx+17}" y="{y-5}" text-anchor="middle" font-size="10" fill="#172b32">{v:.1f}</text>')
        parts.append(f'<text x="{x+81}" y="334" text-anchor="middle" font-size="13" fill="#172b32">{e(d["scenarios"][i])}</text>')
    for j,label in enumerate(d["policies"]):
        x=76+(j%2)*320;y=355+(j//2)*20
        parts.append(f'<rect x="{x}" y="{y}" width="12" height="12" fill="{colors[j]}"/><text x="{x+19}" y="{y+11}" font-size="12" fill="#172b32">{e(label)}</text>')
    return ''.join(parts)+'</svg>'
def table(d):
    cols="".join("<th>"+e(x)+"</th>" for x in d["policies"])
    rows=""
    for i,sc in enumerate(["stable","uncertain","shift"]):
        rows+="<tr><th>"+e(d["scenarios"][i])+"</th>"+"".join("<td>"+f'{summary[sc]["0"]["mean_pct"][m]:.3f}'+"%</td>" for m in ["present","diverse","random","empty"])+"</tr>"
    return '<div class="tablewrap"><table><thead><tr><th>Q</th>'+cols+'</tr></thead><tbody>'+rows+'</tbody></table></div>'
def page(lang,d):
    old=(p/"index.html").read_text(encoding="utf-8")
    css=re.search(r'<style>(.*?)</style>',old,re.S).group(1)
    css+="\n.lang{display:flex;flex-wrap:wrap;gap:12px;padding:12px 6vw}.lang a{font-size:.9rem}.eq{white-space:normal} .source a{overflow-wrap:anywhere} .tablewrap{overflow:auto} .source{font-size:.92rem} header h1{font-size:clamp(2.9rem,8vw,5.6rem)}"
    nav='<div class="lang">'+''.join(f'<a href="../{code}/index.html"'+(' aria-current="page"' if code==lang else '')+f'>{name}</a>' for code,name in zip(locales,["Italiano","English","Français","Español","Русский"]))+'</div>'
    original="../../index.html" if lang=="it" else "../../"+lang+"/index.html"
    srcbase="https://github.com/claudioterzi/Claudio/blob/"+spec["public_source_commit"]+"/"
    cards=""
    # Evidence order in source differs from display order.
    ev=[spec["historical_evidence"][i] for i in [1,0,2,3,4]]
    for (title,para),evidence in zip(d["entries"],ev):
        cards+=f'<div class="panel"><h3>{e(title)}</h3><p>{e(para)}</p><a class="small" href="{srcbase}{evidence["path"]}">{e(evidence["path"])}</a></div>'
    claims="".join(f'<p class="panel">{e(x)}</p>' for x in d["claims"])
    bib="".join(f'<li><a href="{e(r["url"])}">{e(r["title"])}</a></li>' for r in spec["research_context"])
    return f'''<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{e(d["title"])} — Claudio Terzi</title><style>{css}</style></head><body><header><div class="hero"><div><div class="kicker">{e(d["tag"])}</div><h1>POTENTIA ∞</h1><h2>{e(d["title"].split(" — ",1)[1])}</h2><p class="lead">{e(d["lead"])}</p><p class="by">Claudio Terzi · 09/12/2026 · Europe/Brussels · TAC-POTENTIA-002</p></div><img src="../../graphics/01-cover.svg" alt="TAC Infinity" style="width:100%;max-width:460px"></div></header>{nav}<main><section><p><a href="{original}">{e(d["back"])}</a></p><h2>{e(d["lead"])}</h2><p>{e(d["intro"])}</p><div class="eq">R(E,C,B,L) · D = V(E,C,Q,B) − V(E₀,C,Q,B)</div><p>{e(d["model"])}</p><figure><svg viewBox="0 0 760 235" role="img" aria-label="{e(d["caption"])}" xmlns="http://www.w3.org/2000/svg"><g font-family="system-ui,sans-serif" text-anchor="middle" fill="#172b32"><rect x="22" y="69" width="172" height="90" rx="14" fill="#d9eae2" stroke="#90b5a9"/><text x="108" y="105" font-size="18" font-weight="700">E(t₀)</text><text x="108" y="132" font-size="14">TRACCIA</text><path d="M194 114 H265 M265 114 V55 H290 M265 114 V183 H290" stroke="#007d78" fill="none" stroke-width="2"/><rect x="290" y="15" width="200" height="80" rx="12" fill="#edf3ee" stroke="#90b5a9"/><text x="390" y="49" font-size="17">C₁ · Q₁</text><text x="390" y="73" font-size="13">t₁</text><rect x="290" y="143" width="200" height="80" rx="12" fill="#edf3ee" stroke="#90b5a9"/><text x="390" y="177" font-size="17">C₂ · Q₂</text><text x="390" y="201" font-size="13">t₂</text><path d="M490 55 H565 M490 183 H565" stroke="#007d78" stroke-width="2"/><rect x="565" y="15" width="173" height="80" rx="12" fill="#f3eee1" stroke="#b88a46"/><text x="651" y="62" font-size="20">R₁</text><rect x="565" y="143" width="173" height="80" rx="12" fill="#d5e9e1" stroke="#90b5a9"/><text x="651" y="190" font-size="20">R₂</text></g></svg><figcaption>{e(d["caption"])}</figcaption></figure></section><section><h2>{e(d["archive"])}</h2><div class="two">{cards}</div><p>{e(d["case"])}</p></section><section><h2>{e(d["claimsTitle"])}</h2>{claims}</section><section><h2>{e(d["experiment"])}</h2><p>{e(d["design"])}</p><figure>{chart(d)}<figcaption>{e(d["metric"])}</figcaption></figure>{table(d)}<p>{e(d["interpret"])}</p><div class="files"><a href="../../POTENTIA-PROTOCOL.md">Protocol</a><a href="../../potentia_experiment.py">Python</a><a href="../../results/potentia-summary.json">JSON</a><a href="../../results/potentia-runs.csv">CSV</a></div></section><section><h2>{e(d["research"])}</h2><p>{e(d["researchText"])}</p><p>{e(d["future"])}</p><h3>{e(d["source"])}</h3><ul>{bib}</ul><p class="source"><a href="../../potentia.json">{e(d["details"])}</a></p></section></main><footer>{e(d["rights"])}</footer></body></html>'''
for lang,d in locales.items():
    write(f"potentia/{lang}/index.html",page(lang,d))
print("POTENTIA:",len(locales),"language editions", "verified" if check else "generated")
