"""Builder Agent: static mobile-first website."""
import os
def build(f,c,out="output"):
    os.makedirs(out,exist_ok=True)
    services="".join(f"<li>{s}</li>" for s in c["services"])
    html=f"""<!doctype html><html><head><meta name=viewport content='width=device-width,initial-scale=1'><title>{f['name']}</title><style>body{{font-family:system-ui;margin:0;padding:24px}}a.btn{{display:inline-block;background:#0a7;color:#fff;padding:12px 18px;border-radius:10px;text-decoration:none;margin:6px}}</style></head><body><h1>{c['hero']}</h1><p>{c['about']}</p><h2>Services</h2><ul>{services}</ul><a class=btn href='tel:{f.get('phone','')}'>Call</a><a class=btn href='https://wa.me/{''.join(ch for ch in f.get('phone','') if ch.isdigit())}'>WhatsApp</a><p>{f.get('area','')} · {f.get('email','')}</p></body></html>"""
    p=os.path.join(out,"index.html"); open(p,"w").write(html); return p
