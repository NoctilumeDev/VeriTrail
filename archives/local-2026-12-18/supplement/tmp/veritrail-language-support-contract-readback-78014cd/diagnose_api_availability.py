import json
from datetime import datetime, timezone
from pathlib import Path
from urllib.request import Request, urlopen
from urllib.error import HTTPError

rows=[]
for url in ('https://api.github.com/repos/NoctilumeDev/VeriTrail','https://api.github.com/rate_limit'):
    try:
        r=urlopen(Request(url,headers={'User-Agent':'VeriTrail-readback-diagnostic','Cache-Control':'no-cache'}),timeout=20)
    except HTTPError as e:
        r=e
    with r:
        body=r.read(100_000)
        headers={k:r.headers.get(k) for k in ('Date','Age','Cache-Control','X-Cache','Via','X-RateLimit-Limit','X-RateLimit-Used','X-RateLimit-Remaining','X-RateLimit-Reset','X-RateLimit-Resource','X-GitHub-Request-Id')}
        rows.append({'url':url,'status':r.status,'headers':headers,'body':json.loads(body),'observed_at':datetime.now(timezone.utc).isoformat()})
result={'kind':'DIAGNOSTIC_ONLY_NON_QUALIFYING','responses':rows}
path=Path(__file__).parent/'api-preflight-02-diagnostic.json'
with path.open('x',encoding='utf-8',newline='\n') as f:json.dump(result,f,sort_keys=True,indent=2);f.write('\n')
print(json.dumps(result,indent=2))
