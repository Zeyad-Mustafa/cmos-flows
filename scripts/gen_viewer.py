#!/usr/bin/env python3
"""Build interactive/viewer.html: a step slider showing each figure and its
explanation, generated from steps.yaml and the flow pages."""
import json
import re
from pathlib import Path

import markdown
import yaml

ROOT = Path(__file__).resolve().parents[1]
H_RE = re.compile(r"^### ([A-Za-z0-9_]+)[: ]")


def sections(md_text):
    out, cur, buf = {}, None, []
    for line in md_text.splitlines():
        h = H_RE.match(line)
        if h or line.startswith("## ") or line.startswith("---"):
            if cur:
                out[cur] = "\n".join(buf)
            cur, buf = (h.group(1) if h else None), []
            continue
        if cur and not line.startswith("![cross-section]"):
            buf.append(line)
    if cur:
        out[cur] = "\n".join(buf)
    return out


def main():
    flows = yaml.safe_load(open(ROOT / "steps.yaml"))["flows"]
    data = {}
    for key, fl in flows.items():
        secs = sections((ROOT / fl["doc"]).read_text())
        data[key] = {"title": fl["title"], "steps": [
            {"id": s["id"], "name": s["name"], "implied": bool(s.get("implied")),
             "svg": f"../figures/{key}/{s['id']}.svg",
             "html": markdown.markdown(secs.get(s["id"], ""), extensions=["tables"])}
            for s in fl["steps"]]}
    html = TEMPLATE.replace("__DATA__", json.dumps(data, ensure_ascii=False))
    (ROOT / "interactive" / "viewer.html").write_text(html)
    print("wrote interactive/viewer.html", sum(len(v["steps"]) for v in data.values()), "steps")


TEMPLATE = r"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>CMOS process flows: step viewer</title>
<style>
:root{--fg:#1d1d1f;--mut:#6b6b70;--bd:#d9d9de;--acc:#1f5fa8;--bg:#fff;--panel:#f6f7f9}
*{box-sizing:border-box}body{margin:0;font:15px/1.5 system-ui,-apple-system,Segoe UI,Roboto,sans-serif;color:var(--fg);background:var(--bg)}
header{display:flex;flex-wrap:wrap;gap:12px;align-items:center;padding:12px 18px;border-bottom:1px solid var(--bd);position:sticky;top:0;background:var(--bg);z-index:2}
header h1{font-size:17px;margin:0 12px 0 0}
.tabs button{border:1px solid var(--bd);background:var(--bg);padding:6px 12px;border-radius:6px;cursor:pointer;font:inherit}
.tabs button.on{background:var(--acc);border-color:var(--acc);color:#fff}
.ctl{display:flex;align-items:center;gap:8px;flex:1;min-width:280px}
.ctl input[type=range]{flex:1}
.ctl button{border:1px solid var(--bd);background:var(--bg);border-radius:6px;padding:5px 10px;cursor:pointer;font:inherit}
select{font:inherit;padding:5px;border-radius:6px;border:1px solid var(--bd);max-width:280px}
main{display:grid;grid-template-columns:minmax(0,3fr) minmax(320px,2fr);gap:0;min-height:calc(100vh - 60px)}
.fig{padding:14px;border-right:1px solid var(--bd);display:flex;flex-direction:column;align-items:center}
.fig img{width:100%;height:auto;max-height:calc(100vh - 150px);object-fit:contain;background:#fff}
.cap{color:var(--mut);font-size:13px;margin-top:6px}
.txt{padding:14px 20px;overflow:auto;max-height:calc(100vh - 60px);background:var(--panel)}
.txt h2{margin:0 0 6px;font-size:20px}.badge{display:inline-block;font-size:12px;background:#fde8b0;border-radius:4px;padding:1px 6px;margin-left:6px}
.txt ul{padding-left:20px}.txt table{border-collapse:collapse}.txt td,.txt th{border:1px solid var(--bd);padding:3px 6px}
@media (max-width:900px){main{grid-template-columns:1fr}.fig{border-right:none;border-bottom:1px solid var(--bd)}.txt{max-height:none}}
</style></head><body>
<header>
 <h1>CMOS process flows</h1>
 <div class="tabs" id="tabs"></div>
 <div class="ctl">
  <button id="prev" title="Previous (left arrow)">&#9664;</button>
  <input type="range" id="slider" min="0" value="0">
  <button id="next" title="Next (right arrow)">&#9654;</button>
  <span id="count"></span>
 </div>
 <select id="jump" aria-label="Jump to step"></select>
</header>
<main>
 <section class="fig"><img id="img" alt="cross-section"><div class="cap">Figures © Zeyad. Magenta dashed: added or changed in this step; grey dotted: removed.</div></section>
 <section class="txt" id="txt"></section>
</main>
<script>
const DATA = __DATA__;
let flow = "A", idx = 0;
const $ = id => document.getElementById(id);
function tabs(){ $("tabs").innerHTML = Object.keys(DATA).map(k =>
  `<button class="${k===flow?'on':''}" data-k="${k}">Flow ${k}</button>`).join("");
  document.querySelectorAll("#tabs button").forEach(b => b.onclick = () => { flow = b.dataset.k; idx = 0; init(); }); }
function init(){ const st = DATA[flow].steps; $("slider").max = st.length - 1;
  $("jump").innerHTML = st.map((s,i) => `<option value="${i}">${s.id}: ${s.name}</option>`).join("");
  tabs(); show(); }
function show(){ const st = DATA[flow].steps, s = st[idx];
  $("img").src = s.svg; $("img").alt = `${s.id} ${s.name}`;
  $("slider").value = idx; $("jump").value = idx; $("count").textContent = `${idx+1} / ${st.length}`;
  $("txt").innerHTML = `<h2>${s.id}: ${s.name}${s.implied?'<span class="badge">implied</span>':''}</h2>` + s.html;
  $("txt").scrollTop = 0; location.hash = `${flow}-${s.id}`; }
$("slider").oninput = e => { idx = +e.target.value; show(); };
$("jump").onchange = e => { idx = +e.target.value; show(); };
$("prev").onclick = () => { if (idx > 0) { idx--; show(); } };
$("next").onclick = () => { if (idx < DATA[flow].steps.length - 1) { idx++; show(); } };
document.addEventListener("keydown", e => { if (e.target.tagName === "SELECT") return;
  if (e.key === "ArrowLeft") $("prev").click(); if (e.key === "ArrowRight") $("next").click(); });
const h = location.hash.slice(1).split("-");
if (h.length === 2 && DATA[h[0]]) { flow = h[0]; const i = DATA[flow].steps.findIndex(s => s.id === h[1]); if (i >= 0) idx = i; }
init();
</script></body></html>
"""

if __name__ == "__main__":
    main()
