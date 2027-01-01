"""Builds the static site into site/. Run: python3 build.py"""
import re,os,glob,html,json
from datetime import datetime
R=os.path.dirname(os.path.abspath(__file__)); O=R+'/site'
NAV=[('research','Research'),('projects','Projects'),('resume','Resume')]
def page(path,title,desc,body,head='',end=''):
    up='/' if path=='404' else '../'*path.count('/')
    nav=''.join(f'<a href="{up}{k}.html"{" aria-current=page" if path==k else ""}>{v}</a>' for k,v in NAV)
    t=title if title=='Stephen Lasinis' else f'{title} | Stephen Lasinis'
    s=f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{t}</title><meta name="claude:search" content="{desc}"><meta name="description" content="{desc}">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Schibsted+Grotesk:wght@400..800&display=swap">
<link rel="stylesheet" href="{up}style.css">{head}</head><body>
<header class="top"><div class="w"><a class="me" href="{up}index.html">Stephen Lasinis</a><nav aria-label="Main">{nav}</nav></div></header>
<main>{body}</main>
<footer><div class="w"><span>Stephen Lasinis, Milwaukee</span><a href="mailto:slasinis@uwm.edu">slasinis@uwm.edu</a><a href="https://github.com/slasinis99">GitHub</a><a href="https://arxiv.org/abs/2406.19562">arXiv</a></div></footer>
{end}</body></html>'''
    f=f'{O}/{path}.html'; os.makedirs(os.path.dirname(f),exist_ok=True); open(f,'w',encoding='utf8').write(s)

# ---- main pages ----
C='#0d4657';S='#ff5533'
def cell(x,y,t,f='#fff',c='#0b2a35',z=52): return f'<rect x="{x}" y="{y}" width="{z}" height="{z}" fill="{f}" stroke="#0b2a35" stroke-width="2"/><text x="{x+z/2}" y="{y+z/2+9}" text-anchor="middle" font-size="25" font-weight="700" fill="{c}">{t}</text>'
rsk='<svg viewBox="0 0 520 280" role="img" aria-label="The word 3 1 2 becomes a pair of tableaux, P and Q"><rect width="520" height="280" fill="#9ad7f2"/><g font-family="Schibsted Grotesk,sans-serif">'+cell(182,24,3,C,'#fff')+cell(234,24,1,C,'#fff')+cell(286,24,2,C,'#fff')+'<path d="M210 88L150 118M310 88L370 118" stroke="#0b2a35" stroke-width="3"/>'+cell(98,130,1)+cell(150,130,2)+cell(98,182,3,S)+cell(318,130,1)+cell(370,130,3)+cell(318,182,2,S)+'<text x="60" y="190" font-size="26" font-weight="800">P</text><text x="280" y="190" font-size="26" font-weight="800">Q</text></g></svg>'
import random; random.seed(4)
def pit(x,y,n):
    s=f'<circle cx="{x}" cy="{y+3}" r="27" fill="#7d3a1f"/><circle cx="{x}" cy="{y}" r="26" fill="#a04f2c"/>'
    for k in range(n):
        a,b=[(-9,-8),(9,-7),(-8,9),(10,9)][k]; s+=f'<circle cx="{x+a}" cy="{y+b}" r="7.5" fill="{["#ff5533","#9ad7f2","#ffffff","#ffd23f"][(k+x//61)%4]}"/>'
    return s
man='<svg viewBox="0 0 520 280" role="img" aria-label="A Mancala board with four seeds in each pit"><rect width="520" height="280" fill="#0d4657"/><rect x="22" y="66" width="476" height="160" rx="62" fill="#5e2a15"/><rect x="22" y="58" width="476" height="160" rx="62" fill="#d07a45"/><rect x="38" y="84" width="48" height="108" rx="24" fill="#a04f2c"/><rect x="434" y="84" width="48" height="108" rx="24" fill="#a04f2c"/>'+''.join(pit(118+57*i,y,4) for i in range(6) for y in (104,172))+'</svg>'
tex='<svg viewBox="0 0 520 280" role="img" aria-label="LaTeX source on the left and the typeset integral on the right"><rect width="520" height="280" fill="#eaf6fb"/><rect width="260" height="280" fill="#0b2a35"/><g font-family="ui-monospace,Menlo,monospace" font-size="19" fill="#bfe8f8"><text x="26" y="100">\\int_0^1</text><text x="26" y="134">\\frac{x^2}{2}</text><text x="26" y="168">\\, dx</text></g><g font-family="Georgia,serif" fill="#0b2a35"><text x="300" y="170" font-size="92">∫</text><text x="352" y="92" font-size="22">1</text><text x="334" y="190" font-size="22">0</text><text x="376" y="131" font-size="34" font-style="italic">x</text><text x="393" y="117" font-size="19">2</text><path d="M372 142H406" stroke="#0b2a35" stroke-width="2.5"/><text x="380" y="174" font-size="32">2</text><text x="418" y="153" font-size="34" font-style="italic">dx</text></g></svg>'
A=json.load(open(R+'/analytics.json')); at=datetime.fromisoformat(A['at']); E=html.escape
stamp=at.strftime('%B %-d, %Y at %-I:%M %p')+' CT'
mx=max(t['net'] for t in A['teams']); LA='https://lasinisanalytics.com'
bars=''.join(f'<li><span>{t["rank"]}</span><b>{E(t["team"])}</b><i><u style="width:{max(t["net"],0)/mx*100:.1f}%"></u></i><em>{t["net"]:+.1f}</em></li>' for t in A['teams'])
games=''.join(f'<li><a href="{LA}/games/{E(g["id"])}"><b>{E(g["game"])}</b><span>{E(", ".join(x for x in (g["day"],g["time"],g["tv"]) if x))}</span></a></li>' for g in A['games'])
analytics=f'''<section class="court" id="analytics"><div class="w band"><h2>Lasinis Analytics: college basketball, rated daily</h2>
<p>My ratings site estimates how many points better than an average opponent each team would be over 100 possessions, adjusted for who it has played.</p>
<div class="two"><div><h3>Top net ratings</h3><ol class="bars" id="bars">{bars}</ol></div><div><h3>Games to watch</h3>{'<ul class="plain" id="games">'+(games or '<li>No upcoming games are listed right now.</li>')+'</ul>'}
<p class="links"><a href="{LA}/ratings">All ratings</a><a href="{LA}/games">Full schedule</a><a href="{LA}/about">How it works</a></p></div></div>
<p class="stamp">From lasinisanalytics.com, <span id="stamp">{stamp}</span>. Data provided by collegebasketballdata.com.</p></div></section>'''
def proj(id,svg,t,d,links): return f'<article class="proj" id="{id}">{svg}<div><h2>{t}</h2>{d}<div class="links">{"".join(f"""<a href="{u}">{x}</a>""" for x,u in links)}</div></div></article>'
G='https://github.com/slasinis99/'
P=[proj('rsk',rsk,'RSK explorer','<p>The Robinson–Schensted–Knuth correspondence links matrices of nonnegative integers with pairs of tableaux. This app converts between the two, and two-rowed arrays, showing every step of row insertion or the matrix-ball construction.</p>',[('Open the app','http://rsk-webapp.stephenlasinis.com'),('Source code',G+'RSK-Web-App')]),
 proj('mancala',man,'Mancala','<p>Play Kalah in the browser against an AI whose search depth you set, or make two AIs play each other. You can undo turns and copy a game’s moves to replay it later.</p>',[('Play Mancala','https://mancala.stephenlasinis.com'),('Source code',G+'mancala-app')]),
 proj('latex',tex,'Hitchhiker’s Guide to LaTeX','<p>A beginner’s guide to typesetting mathematics, from packages to 3D plots. I wrote it for classmates learning to write up homework in Overleaf, and the MAA’s Math Values blog featured it in 2023.</p>',[('Get the guide',G+'latex_guide'),('Read the interview','https://maa.org/math-values/interview-with-undergraduate-stephen-lasinis-on-getting-started-with-latex/')])]
sch='<svg viewBox="0 0 520 280" role="img" aria-label="A weekly timetable with one course moved to a new time"><rect width="520" height="280" fill="#eaf6fb"/>'+''.join(f'<path d="M{30+92*i} 24V256" stroke="#9fc3d0" stroke-width="2"/>' for i in range(6))+''.join(f'<rect x="{36+92*c}" y="{y}" width="80" height="{h}" rx="6" fill="{k}"/>' for c,y,h,k in ((0,36,52,C),(2,36,52,C),(4,36,52,C),(1,56,78,'#4aa5c4'),(3,56,78,'#4aa5c4'),(0,104,52,'#4aa5c4'),(2,104,52,'#4aa5c4'),(1,180,60,C),(0,190,52,C),(4,190,52,S)))+'<rect x="312" y="190" width="80" height="52" rx="6" fill="none" stroke="#ff5533" stroke-width="3" stroke-dasharray="7 5"/></svg>'
clu='<svg viewBox="0 0 520 280" role="img" aria-label="Points sorted into three groups around their centers"><rect width="520" height="280" fill="#0b2a35"/>'+''.join(f'<circle cx="{x}" cy="{y}" r="66" fill="none" stroke="{k}" stroke-width="2" stroke-dasharray="6 6"/>'+''.join(f'<circle cx="{x+a}" cy="{y+b}" r="8" fill="{k}"/>' for a,b in ((-38,-12),(-14,-40),(22,-32),(42,6),(20,36),(-24,32),(-6,-10)))+f'<path d="M{x+2} {y+10}h16m-8-8v16" stroke="#fff" stroke-width="4"/>' for x,y,k in ((110,98,'#9ad7f2'),(264,186,'#ff5533'),(414,92,'#ffd23f')))+'</svg>'
page('projects','Projects','Web apps and guides by Stephen Lasinis: an RSK explorer, Mancala, college basketball ratings, a LaTeX guide, course scheduling and a hackathon entry.','<div class="w band"><h1>Projects</h1><p>Tools for exploring mathematics, sports analytics, and a few games.</p></div>'+analytics+'<div class="w band">'+''.join(P)+proj('scheduling',sch,'Course scheduling tool','<p>An internal tool for the UW–Milwaukee mathematics department that helps choose dates and times for faculty-taught courses. It takes faculty preferences and past schedules into account. When someone adjusts the result, it refits the other courses automatically.</p>',[])+proj('hackathon',clu,'Matching giveaways to home games','<p>Second place, business track, Milwaukee Bucks Analytics Hackathon, March 2023. Our team measured how different any two games were with a weighted L2 norm, then grouped similar games with k-means clustering. The groups help show which upcoming games would benefit from which kinds of giveaways.</p>',[('Source code',G+'bucks_hackathon_2023')])+'</div>')

ridge='''<script>{
const svg=document.getElementById('ridge'),out=document.getElementById('set'),N=12;
let lab=[4,9,6,2,7,11,5,3,12,8,1,10],cur=lab.slice(),raf=0;
const pin=a=>a.filter((v,i)=>v>(a[i-1]??0)&&v>(a[i+1]??0)).sort((x,y)=>x-y);
const draw=()=>{const W=svg.clientWidth,H=svg.clientHeight,m=Math.max(22,W*.05),r=W<600?13:20;
 const x=i=>m+i*(W-2*m)/(N-1),y=v=>H-24-(v-1)*(H-64)/(N-1);
 const hill=(a,c)=>`<path d="M0 ${H}${a.map((v,i)=>`L${i*W/(a.length-1)} ${H-H*v}`).join('')}L${W} ${H}Z" fill="${c}"/>`;
 const top=pin(lab),pts=cur.map((v,i)=>[x(i),y(v)]);
 svg.setAttribute('viewBox',`0 0 ${W} ${H}`);
 svg.innerHTML=hill([.5,.72,.55,.8,.6,.76,.5,.66,.86,.6,.7],'#bfe3f2')+hill([.3,.45,.62,.4,.5,.36,.58,.44,.3,.52,.4],'#7fbdd3')+
 `<path d="M0 ${H}L0 ${pts[0][1]+30}${pts.map(p=>`L${p[0]} ${p[1]}`).join('')}L${W} ${pts[N-1][1]+30}L${W} ${H}Z" fill="#0d4657"/>`+
 pts.map((p,i)=>i<N-1?`<path d="M${p[0]} ${p[1]}L${pts[i+1][0]} ${pts[i+1][1]}L${(p[0]+pts[i+1][0])/2} ${H}L${p[0]} ${H}Z" fill="#fff" opacity="${pts[i+1][1]>p[1]?0:.09}"/>`:'').join('')+
 `<polyline points="${pts.join(' ')}" fill="none" stroke="#fff" stroke-width="3" stroke-linejoin="round"/>`+
 pts.map((p,i)=>{const t=top.includes(lab[i]);return `<circle cx="${p[0]}" cy="${p[1]}" r="${t?r+2:r-2}" fill="${t?'#ff5533':'#fff'}" stroke="#0b2a35" stroke-width="2"/><text x="${p[0]}" y="${p[1]+(W<600?5:6)}" text-anchor="middle" font-size="${W<600?13:18}" font-weight="800" fill="#0b2a35">${lab[i]}</text>`}).join('');
 out.textContent='{'+top.join(', ')+'}'};
const ro=new ResizeObserver(draw);ro.observe(svg);
document.getElementById('shuffle').addEventListener('click',()=>{const from=cur.slice();for(let i=N-1;i;i--){const j=Math.floor(Math.random()*(i+1));[lab[i],lab[j]]=[lab[j],lab[i]]}
 cancelAnimationFrame(raf);if(matchMedia('(prefers-reduced-motion:reduce)').matches){cur=lab.slice();return draw()}
 const t0=performance.now(),go=t=>{const k=Math.min(1,Math.max(0,(t-t0)/600)),e=1-(1-k)**3;cur=lab.map((v,i)=>from[i]+(v-from[i])*e);draw();if(k<1)raf=requestAnimationFrame(go)};raf=requestAnimationFrame(go)});
}</script>'''
page('index','Stephen Lasinis','Personal site of Stephen Lasinis, a mathematics PhD student and instructor in Milwaukee, with an interactive picture of pinnacles on a graph.',
'''<section class="hero"><div class="w intro"><div><h1>I count things, study symmetry and teach calculus.</h1>
<p class="lead">I’m a mathematics PhD student at the University of Wisconsin–Milwaukee, working in enumerative combinatorics and representation theory. I like using code to explore hard problems.</p></div>
<img src="img/stephen-lasinis.jpg" width="720" height="900" alt="Stephen Lasinis"></div>
<svg id="ridge" role="img" aria-label="A path graph drawn as a mountain ridge, with labels 1 to 12 as heights and the pinnacles marked"></svg></section>
<section class="cap"><div class="w"><p>Twelve vertices in a row, labeled 1 to 12. A label larger than its neighbors is a pinnacle. This labeling’s pinnacle set is <b id="set" aria-live="polite">{9, 10, 11, 12}</b>.</p><button id="shuffle" type="button">Shuffle the labels</button></div></section>
<section class="band"><div class="w two"><div><h2>Which sets of pinnacles are possible?</h2><p>With Chassidy Bozeman, Christine Cheng, Pamela E. Harris and Shanise Walker, I coauthored a paper on that question. Together we studied graphs in general and counted the answers for paths and cycles.</p><p class="links"><a href="research.html">About the research</a><a href="https://arxiv.org/abs/2406.19562">Read the paper</a></p></div>
<div><h2>In the classroom</h2><p>I teach Math 212, Survey of Calculus and Analytic Geometry II, at UW–Milwaukee. I’ve also taught Precalculus and Algebraic Literacy I and II.</p><p class="links"><a href="resume.html">Teaching and education</a></p></div></div></section>
'''+analytics+'''<section class="soft"><div class="w band">'''+P[0]+P[1]+'''<p class="links"><a href="projects.html">All projects</a></p></div></section>
<section class="band"><div class="w"><h2>Away from the blackboard</h2><p>I’m engaged to Sara, and we’re getting married on March 19, 2027. I play Dungeons and Dragons with friends and live with two cats, Onyx and Ollie. I’m also the self-appointed Nostradamus of March Madness.</p></div></section>''',end=ridge)

page('research','Research','Research by Stephen Lasinis on pinnacle sets of graph labelings, with results, paper and talks.',
'''<div class="w band"><h1>Pinnacle sets of graphs</h1><p>Label the n vertices of a graph with 1 through n, using each number once. A label is a pinnacle if it is larger than the label on every neighboring vertex. For a given graph, which sets of numbers can be the pinnacles?</p>
<p>Take a cycle of five vertices. However you place the labels, only three pinnacle sets are possible: {5}, {3, 5} and {4, 5}.</p></div>
<section class="soft"><div class="w band"><h2>What we found</h2><div class="three">
<div><h3>Size comes from independence</h3><p>A connected graph has a pinnacle set of size k exactly when it has k vertices with no edges between them.</p></div>
<div><h3>The general question is hard</h3><p>Deciding whether a graph has a pinnacle set of a given size is NP-complete.</p></div>
<div><h3>Some families are fully described</h3><p>We found every pinnacle set of complete graphs, complete bipartite graphs, cycles and paths, and counted them for cycles and paths.</p></div></div></div></section>
<div class="w band two"><div><h2>Paper</h2><p>Chassidy Bozeman, Christine Cheng, Pamela E. Harris, Stephen Lasinis and Shanise Walker. <a href="https://arxiv.org/abs/2406.19562">The Pinnacle Sets of a Graph</a>. arXiv:2406.19562, 2024.</p><p><a href="https://github.com/slasinis99/Pinnacles">Python code</a> that counts the labelings of a graph with a chosen pinnacle set.</p></div>
<div><h2>Presentations</h2><p><a href="https://sites.uwm.edu/ug-research-symposium-24/2024/04/01/pinnacles-on-graphs/">Pinnacles on Graphs</a>, poster, UWM Undergraduate Research Symposium, 2024.</p><p>Talk, UWM Graduate Student Colloquium.</p><p>I began this work as an Undergraduate Research Fellow with Dr. Pamela Harris, from August 2023 to May 2024.</p></div></div>''')

page('resume','Resume','Resume of Stephen Lasinis: education, teaching, research, awards and skills.',
'''<div class="w band"><h1>Resume</h1><p class="links noprint"><a href="stephen-lasinis-resume.pdf">Download the PDF</a></p><h2>Education</h2><dl>
<dt>Fall 2026 to present</dt><dd><b>PhD, Mathematics</b>, University of Wisconsin–Milwaukee</dd>
<dt>Fall 2024 to May 2026</dt><dd><b>MS, Mathematics</b>, University of Wisconsin–Milwaukee<p>Abstract algebra, real analysis, topology, measure theory, mapping class groups</p></dd>
<dt>May 2024</dt><dd><b>BS, Applied Mathematics and Computer Science</b>, University of Wisconsin–Milwaukee<p>Math Club officer for two semesters</p></dd></dl></div>
<div class="soft"><div class="w band"><h2>Experience</h2><dl>
<dt>Fall 2024 to present</dt><dd><b>Graduate Teaching Assistant</b>, UW–Milwaukee<p>Teach Math 212. Previously taught Precalculus and Algebraic Literacy I and II.</p></dd>
<dt>Dec. 2025 to June 2026</dt><dd><b>Programming Support Tech</b>, UW–Milwaukee<p>Developed an internal tool that helps choose dates and times for faculty-taught courses.</p></dd>
<dt>Aug. 2023 to May 2024</dt><dd><b>Undergraduate Research Fellow</b>, UW–Milwaukee<p>Researched <a href="research.html">pinnacle sets of graphs</a> with Dr. Pamela Harris, leading to a coauthored paper.</p></dd></dl></div></div>
<div class="w band two"><div><h2>Awards</h2><p><b>Second place, Milwaukee Bucks Analytics Hackathon</b>, business track, 2023</p><p><b>84th Putnam Mathematical Competition</b>, 2023<br>11 points, in the top 1,500 participants</p></div><div><h2>Skills</h2><p><b>Languages:</b> Python, Java, C++, GML, LaTeX</p><p><b>Tools:</b> Visual Studio, Spyder, Eclipse</p></div></div>''')
page('404','Page not found','This page does not exist.','<div class="w band"><h1>That page isn’t here</h1><p>It may have moved. Start from the <a href="/">home page</a>.</p></div>')
for old,new in (('about-me','index.html'),('mancala','projects.html#mancala')):
    open(f'{O}/{old}.html','w').write(f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Moved</title><meta http-equiv="refresh" content="0;url={new}"><link rel="canonical" href="{new}"></head><body><a href="{new}">This page has moved</a></body></html>')
print(len(glob.glob(O+'/**/*.html',recursive=True)),'pages')
