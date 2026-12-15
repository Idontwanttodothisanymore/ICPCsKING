"""Build the public library with only Markdown and local web assets."""
import json, shutil
from pathlib import Path
root=Path(__file__).resolve().parents[1]
out=root/'_site'
if out.exists(): shutil.rmtree(out)
shutil.copytree(root/'web',out)
data=[]
for p in sorted(root.rglob('*.md')):
    rel=p.relative_to(root)
    if p.is_symlink() or rel.parts[0] in ('web','scripts','README.md') or any(x.startswith(('.','_')) or x=='node_modules' for x in rel.parts): continue
    data.append(dict(path=rel.as_posix(),body=p.read_text(encoding='utf-8')))
(out/'library.js').write_text("window.library="+json.dumps(data,ensure_ascii=False)+";",encoding='utf-8')
(out/'.nojekyll').touch()
print(len(data),'notes')
