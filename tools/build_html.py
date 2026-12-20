#!/usr/bin/env python3
"""Builds a single-file, phone-friendly HTML version of the wiki: python3 tools/build_html.py out.html"""
import markdown, pathlib, sys, re, json
root = pathlib.Path(__file__).parent.parent / "docs"
NAV = [("Home","index"),("Getting started","getting-started"),
 ("Gameplay",[("Resources","gameplay/resources"),("Logistics","gameplay/logistics"),("Defense and waves","gameplay/waves"),("Research","gameplay/research"),("Fog and minimap","gameplay/fog"),("Game modes","gameplay/modes")]),
 ("Reference",[("Buildings","reference/buildings"),("Enemies","reference/enemies"),("Controls","reference/controls"),("Numbers and formulas","reference/formulas")]),
 ("Modding",[("Adding a building","modding/add-building"),("Project layout","modding/layout")]),
 ("FAQ","faq"),("Roadmap","roadmap")]
slug = lambda p: p.replace("/", "-")
pages, nav = {}, []
def render(p):
    t = (root / (p + ".md")).read_text()
    t = re.sub(r"\]\((?:\.\./|\./)?([a-z/-]+)\.md\)", lambda m: "](#" + slug(m.group(1).replace("../","")) + ")", t)
    return markdown.markdown(t, extensions=["tables", "fenced_code"])
for label, v in NAV:
    if isinstance(v, str):
        pages[slug(v)] = render(v); nav.append(f'<a href="#{slug(v)}" data-p="{slug(v)}">{label}</a>')
    else:
        nav.append(f'<div class="grp">{label}</div>')
        for l2, p in v:
            pages[slug(p)] = render(p); nav.append(f'<a href="#{slug(p)}" data-p="{slug(p)}">{l2}</a>')
sections = "\n".join(f'<section id="p-{k}" hidden>{h}</section>' for k, h in pages.items())
html = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><title>Foundry Frontier Wiki</title>
<meta name="claude:search" content="Wiki for the factory automation and tower defense game Foundry Frontier: getting started guide, resources, conveyors, waves, research, building and enemy reference tables, controls, formulas, modding and FAQ. Dark industrial documentation site.">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<style>
:root{{--bg:#15171a;--panel:#1d2024;--line:#363b42;--text:#e6e9ec;--dim:#9aa1aa;--acc:#e0894a;box-sizing:border-box;padding-top:env(safe-area-inset-top,0px);padding-bottom:env(safe-area-inset-bottom,0px)}}
@media (prefers-color-scheme:light){{:root:not([data-theme="dark"]){{--bg:#eceee6;--panel:#f7f8f3;--line:#b5baae;--text:#1b1e22;--dim:#59606a}}}}
:root[data-theme="dark"]{{--bg:#15171a}}
*{{box-sizing:border-box}}body{{margin:0;background:var(--bg);color:var(--text);font:16px/1.55 system-ui,sans-serif}}
header{{position:sticky;top:0;background:var(--panel);border-bottom:1px solid var(--line);display:flex;align-items:center;gap:10px;padding:10px 14px;z-index:5}}
header b{{color:var(--acc)}}button{{background:none;border:1px solid var(--line);color:var(--text);padding:6px 10px;border-radius:3px;font:inherit}}
.wrap{{display:flex;max-width:1100px;margin:0 auto}}nav{{width:240px;flex:none;padding:14px;border-right:1px solid var(--line);position:sticky;top:52px;align-self:flex-start;max-height:calc(100vh - 52px);overflow:auto}}
nav a{{display:block;padding:6px 8px;color:var(--text);text-decoration:none;border-radius:3px}}nav a.on{{background:var(--panel);color:var(--acc);font-weight:700}}
.grp{{margin:12px 0 2px;color:var(--dim);font-size:12px;text-transform:uppercase;letter-spacing:.06em}}
main{{flex:1;min-width:0;padding:18px 20px 60px}}h1{{margin-top:0}}h1,h2{{border-bottom:1px solid var(--line);padding-bottom:6px}}
a{{color:var(--acc)}}code{{background:var(--panel);padding:1px 5px;border-radius:3px;border:1px solid var(--line)}}pre{{background:var(--panel);border:1px solid var(--line);padding:12px;overflow-x:auto;border-radius:3px}}pre code{{border:0;padding:0}}
.tw{{overflow-x:auto}}table{{border-collapse:collapse;min-width:100%}}th,td{{border:1px solid var(--line);padding:6px 10px;text-align:left;vertical-align:top}}th{{background:var(--panel)}}
#menu{{display:none}}
@media (max-width:760px){{#menu{{display:inline-block}}nav{{display:none;position:fixed;inset:52px 0 0 0;width:auto;max-height:none;background:var(--bg);z-index:4;border:0}}nav.open{{display:block}}.wrap{{display:block}}}}
</style></head><body>
<header><button id="menu">Menu</button><b>Foundry Frontier</b><span style="color:var(--dim)">Wiki</span></header>
<div class="wrap"><nav id="nav">{''.join(nav)}</nav><main>{sections}</main></div>
<script>
const nav=document.getElementById('nav'),secs=[...document.querySelectorAll('section')];
document.querySelectorAll('table').forEach(t=>{{const w=document.createElement('div');w.className='tw';t.replaceWith(w);w.appendChild(t)}});
function show(){{let h=(location.hash||'#index').slice(1);if(!document.getElementById('p-'+h))h='index';
 secs.forEach(s=>s.hidden=s.id!=='p-'+h);nav.querySelectorAll('a').forEach(a=>a.classList.toggle('on',a.dataset.p===h));nav.classList.remove('open');window.scrollTo(0,0)}}
addEventListener('hashchange',show);show();
document.getElementById('menu').onclick=()=>nav.classList.toggle('open');
</script></body></html>"""
pathlib.Path(sys.argv[1]).write_text(html)
print("built", len(html), "bytes,", len(pages), "pages")
