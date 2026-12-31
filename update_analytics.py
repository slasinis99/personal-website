"""Copies the top ratings and next games from lasinisanalytics.com into analytics.json.
Keeps the old file if the page can't be read or looks wrong."""
import re,json,html,sys,os,urllib.request
from datetime import datetime
from zoneinfo import ZoneInfo
R=os.path.dirname(os.path.abspath(__file__))
def text(s): return re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>','',s))).strip()
try:
    q=urllib.request.Request('https://lasinisanalytics.com/',headers={'User-Agent':'personal-site-refresh'})
    s=urllib.request.urlopen(q,timeout=30).read().decode()
    table=re.search(r'(?s)<table[^>]*ratings-data-table.*?</table>',s).group(0)
    rows=[[text(c) for c in re.findall(r'(?s)<td[^>]*>(.*?)</td>',r)] for r in re.findall(r'(?s)<tr>(.*?)</tr>',table)]
    teams=[{'rank':int(r[0]),'team':r[1],'net':float(r[2]),'off':float(r[3]),'def':float(r[4])} for r in rows if len(r)>=5][:8]
    day=re.search(r'[A-Z][a-z]{2} \d{1,2}\b',text((re.search(r'(?s)data-upcoming-section.*?<span class="muted tiny">(.*?)</span>',s) or ['',''])[1]))
    games=[]
    for attrs,gid,b in re.findall(r'(?s)<a\b([^>]*href="/games/(\d+)"[^>]*data-live-context="home"[^>]*)>(.*?)</a>',s):
        if re.search(r'class="live-now"(?![^>]*\bhidden\b)',b): continue
        names=re.findall(r'(?s)<strong>(.*?)</strong>',b); meta=[text(x) for x in re.findall(r'<span>([^<]*)</span>',b)]
        full=[]
        for side,n in zip(('away','home'),names):
            r=re.search(r'ap-rank">\s*#?(\d+)',n); full.append((f'#{r[1]} ' if r else '')+text(re.search(f'data-{side}-team="([^"]*)"',attrs)[1]))
        games.append({'id':gid,'day':day[0] if day else '','time':meta[0],'game':' at '.join(full),'tv':meta[1] if len(meta)>1 else ''})
    if len(teams)<8: raise ValueError('ratings table not found')
    json.dump({'at':datetime.now(ZoneInfo('America/Chicago')).isoformat(timespec='minutes'),'teams':teams,'games':games[:5]},open(R+'/analytics.json','w'),indent=1)
    print('updated',len(teams),'teams',len(games),'games')
except Exception as e: print('kept the old data:',e,file=sys.stderr)
