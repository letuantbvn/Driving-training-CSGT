from pathlib import Path
from html.parser import HTMLParser
import re, subprocess
p=Path(__file__).resolve().parent
s=(p/'index.html').read_text(encoding='utf-8')
assert '<h1' in s and s.count('<table>')>=15
assert len(re.findall(r'<figure>',s))==18
imgs=re.findall(r'<img src="([^"]+)"',s)
assert all((p/i).is_file() for i in imgs)
ids=re.findall(r'\bid="([^"]+)"',s);assert len(set(ids))==len(ids)
js=re.search(r'<script>(.*?)</script>',s,re.S).group(1)
j=p/'qa-script.js';j.write_text(js,encoding='utf-8')
subprocess.run(['node','--check',str(j)],check=True)
j.unlink()
print('PASS: 18 figures, '+str(s.count('<table>'))+' tables, '+str(s.count('class="sim'))+' interactive panels, local image assets, unique ids, valid JavaScript.')
