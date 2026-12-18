from pathlib import Path
from urllib.parse import unquote,urlsplit
import hashlib,json,re,subprocess

root=Path(r'C:\Users\lenovo\Desktop\GitHubProjects\tmp\veritrail-r1-language-support-contract')
base='78014cd32cf539c3141ae066f6a7c40c0ac707ab'
files=['AGENTS.md','README.md','docs/198-r1-language-support-qualification-contract.md','docs/199-r1-language-support-qualification-contract-freeze-publication.md','docs/milestones.md']
def git(*args):return subprocess.check_output(['git','-C',str(root),*args])
assert git('diff','--cached','--name-only').decode().splitlines()==files
assert not git('diff','--name-only').strip()
subprocess.run(['git','-C',str(root),'diff','--cached','--check'],check=True)
links=headings=0
rows=[]
for rel in files:
    data=(root/rel).read_bytes();text=data.decode('utf-8')
    assert not data.startswith(b'\xef\xbb\xbf') and b'\r' not in data and '\t' not in text,rel
    assert text.count('R1_LANGUAGE_SUPPORT_QUALIFICATION_CONTRACT_FROZEN')>=1,rel
    assert not re.search(r'(?:[A-Z]:[\\/]|github_pat_[A-Za-z0-9_]+|ghp_[A-Za-z0-9_]+|sk-[A-Za-z0-9]{20})',text),rel
    inside=False;names=[]
    for line in text.splitlines():
        if line.startswith('```'):inside=not inside
        elif not inside and re.match(r'^#{1,6} ',line):names.append(line)
    assert not inside and len(names)==len(set(names)),rel
    headings+=len(names)
    for m in re.finditer(r'(?<!!)\[[^\]]+\]\(([^\s)]+)\)',text):
        target=m.group(1)
        if target.startswith('#') or urlsplit(target).scheme:continue
        path=unquote(target.split('#')[0])
        assert ((root/rel).parent/path).exists(),(rel,path)
        links+=1
    rows.append({'path':rel,'sha256_bytes':hashlib.sha256(data).hexdigest(),'bytes':len(data)})
prior=git('show',f'{base}:docs/198-r1-language-support-qualification-contract.md').decode('utf-8')
now=(root/'docs/198-r1-language-support-qualification-contract.md').read_text(encoding='utf-8')
assert prior[prior.index('## 1.'):prior.index('## 13.')]==now[now.index('## 1.'):now.index('## 13.')]
for rel in ['docs/assets/veritrail-architecture.dot','docs/assets/veritrail-architecture.svg']:
    assert git('show',f'{base}:{rel}')==(root/rel).read_bytes()
report={'result':'PASS','files':rows,'relative_links':links,'headings':headings,'contract_sections_1_12_bytes_unchanged':True,'architecture_bytes_unchanged':True,'scope':'FIVE_DOCS_ONLY'}
(Path(__file__).parent/'static-gate.json').write_text(json.dumps(report,sort_keys=True,indent=2)+'\n',encoding='utf-8')
print(json.dumps({k:v for k,v in report.items() if k!='files'}))
