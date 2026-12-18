from pathlib import Path
from urllib.request import Request, urlopen
import hashlib
import json
import subprocess
from datetime import datetime, timezone

root=Path(__file__).resolve().parent
worktree=Path(r"C:\Users\lenovo\Desktop\GitHubProjects\tmp\veritrail-r1-language-support-contract")
sha=json.loads((root/'source.json').read_bytes())['merge']
paths=['AGENTS.md','README.md','docs/208-r1-language-support-eligible-operation-projection-contract.md','docs/209-r1-language-support-eligible-operation-projection-contract-freeze-publication.md','docs/milestones.md']
rows=[]
for path in paths:
    url=f'https://raw.githubusercontent.com/NoctilumeDev/VeriTrail/{sha}/{path}'
    with urlopen(Request(url,headers={'User-Agent':'VeriTrail-exact-source-readback','Accept':'text/plain'}),timeout=30) as r:
        body=r.read(2_000_001)
        if r.status!=200 or r.url!=url or len(body)>2_000_000:
            raise RuntimeError('public source response failed boundary')
    target=root/'public-bytes'/path
    target.parent.mkdir(parents=True,exist_ok=True)
    with target.open('xb') as f:f.write(body)
    expected=subprocess.check_output(['git','-C',str(worktree),'show',f'{sha}:{path}'])
    if body!=expected:raise RuntimeError(f'public bytes mismatch: {path}')
    rows.append({'path':path,'url':url,'http_status':200,'captured_at':datetime.now(timezone.utc).isoformat(),'bytes':len(body),'sha256':hashlib.sha256(body).hexdigest(),'git_blob_sha1':hashlib.sha1(f'blob {len(body)}\0'.encode()+body).hexdigest()})
with (root/'public-bytes-check.json').open('x',encoding='utf-8',newline='\n') as f:
    json.dump({'kind':'ANONYMOUS_RAW_SOURCE_BYTE_CHECK_NOT_PRODUCT_EVIDENCE','target_commit_sha':sha,'files':rows},f,sort_keys=True,separators=(',',':'));f.write('\n')
print('5/5 anonymous exact-SHA public files equal Git blob bytes')
