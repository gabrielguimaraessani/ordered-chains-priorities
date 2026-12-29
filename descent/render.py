"""Run from this directory with Pandoc 3.1.11.1 and typst 0.15.2 (Python)."""
from pathlib import Path
from subprocess import run
import re,typst
src=Path('DESCENT.md').read_text()
src=src[src.index('\n'):]
# The author line under the Markdown title is already part of header.typ.
author='**Gabriel Magalhães Nunes Guimarães** · ORCID [0000-0001-6289-2233](https://orcid.org/0000-0001-6289-2233) · Version 1.0.1'
if src.lstrip('\n').startswith(author):
    src=src.lstrip('\n')[len(author):]
def render(s):
    return run(['pandoc','-f','markdown','-t','typst','--wrap=none'],input=s,text=True,capture_output=True,check=True).stdout
tags=[]
def inv(m):
    val=render('$$\n'+m[1].strip()+'\n$$').strip()
    tags.append(val[:-2]+' quad "('+m[2]+')" $')
    return '\n\nΩ'+m[2]+'Ω\n\n'
src=re.sub(r'\$\$([^$]+?)\\tag\{([0-9])\}\s*\$\$',inv,src)
s=render(src)
for i,tag in enumerate(tags,1):
    s=s.replace('Ω'+str(i)+'Ω',tag)
assert len(tags)==7 and 'Ω' not in s
s=s.replace('e^(‾)','overline(e)').replace('#h(2em)','quad').replace('quad quad','quad')
s=s.replace('#scale(x: 120%, y: 120%)[\\|]','|')
s=s.replace('I = 12 a e - 3 b d + c^2 , quad','I = 12 a e - 3 b d + c^2 , quad').replace(' , quad j = 6912',' , $ \n$ j = 6912')
s=re.sub(r'(?m)^<[^<>]+>\n','',s)
s=s.replace('No rational second sheet','Rational identification')
s=s.replace("diff_w","partial_w").replace(" prime","'")
s=s.replace(" sect K"," ∩ K")
s=s.replace("angle.l","⟨").replace("angle.r","⟩")
s=Path('header.typ').read_text()+'\n'+s
Path('rational-identification.typ').write_text(s)
typst.compile('rational-identification.typ',output='rational-identification.pdf')
