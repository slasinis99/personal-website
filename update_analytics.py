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
    games=[]
    for gid,b in re.findall(r'(?s)<a href="/games/(\d+)"[^>]*data-live-context="home"[^>]*>(.*?)</a>',s):
        if 'LIVE' in b: continue
        day,time=text(re.search(r'(?s)upcoming-game-meta">(.*?)</span>',b).group(1)).split(' · ')
        games.append({'id':gid,'day':day,'time':time,'game':text(re.search(r'(?s)<strong>(.*?)</strong>',b).group(1)),'tv':text((re.search(r'(?s)game-media-line">(.*?)</span>',b) or ['',''])[1])})
    if len(teams)<8: raise ValueError('ratings table not found')
    json.dump({'at':datetime.now(ZoneInfo('America/Chicago')).isoformat(timespec='minutes'),'teams':teams,'games':games[:5]},open(R+'/analytics.json','w'),indent=1)
    print('updated',len(teams),'teams',len(games),'games')
except Exception as e: print('kept the old data:',e,file=sys.stderr)
