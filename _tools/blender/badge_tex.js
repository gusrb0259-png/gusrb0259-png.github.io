// 배지 45개: 에나멜 바탕(그림 없이) PNG + 아이콘 점들 → JSON
const {chromium}=require('playwright'),fs=require('fs');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:600,height:600}});
const src=fs.readFileSync('/home/claude/site/assets/app.js','utf8');
const cut=(a,z)=>{const i=src.indexOf(a),j=src.indexOf(z,i);if(i<0||j<0)throw a;return src.slice(i,j)};
const code='var bgUid=0;'+cut('var BG_IC = {','function bgMix')+cut('function bgPts','function bgIcon(');
await p.setContent('<body style="margin:0"></body>');
const out=await p.evaluate(({code})=>{(0,eval)(code);const res={};
 for(const id in BG_ST){const [k,ic,fx,sh,lv]=BG_ST[id];const c=BG_EN[k];let h=0;for(let i=0;i<id.length;i++)h=(h*31+id.charCodeAt(i))%997;
  const R=(sh==='circle'||sh==='scallop')?29:27.6,W='#E3B341';
  const tex='<svg xmlns="http://www.w3.org/2000/svg" viewBox="8 -4 68 68" width="512" height="512"><rect x="8" y="-4" width="68" height="68" fill="'+c[0]+'"/>'+bgFields(h%6,Math.min(3,lv),c,30,R,W)+'</svg>';
  const pts=(html,per)=>{const s=document.createElementNS('http://www.w3.org/2000/svg','svg');s.innerHTML=html;document.body.appendChild(s);const L=[];
   s.querySelectorAll('path,circle,rect,polygon,ellipse').forEach(e=>{
     const run=(el)=>{const len=el.getTotalLength(),n=Math.max(2,Math.min(120,Math.round(len/per))),a=[];for(let i=0;i<=n;i++){const q=el.getPointAtLength(len*i/n);a.push([+q.x.toFixed(2),+q.y.toFixed(2)])}
       const d0=Math.hypot(a[0][0]-a[n][0],a[0][1]-a[n][1]);L.push({p:a,c:d0<.15})};
     if(e.tagName==='path'){const d=e.getAttribute('d');const parts=d.match(/[Mm][^Mm]*/g);let ab='';if(parts.length===1)return run(e);
       // 나눠진 선: 누적 길이로 끊기
       let prev=0,acc='';parts.forEach(q=>{acc+=q;const t=document.createElementNS('http://www.w3.org/2000/svg','path');t.setAttribute('d',acc);const L1=t.getTotalLength(),n=Math.max(2,Math.min(120,Math.round((L1-prev)/per))),a=[];
         for(let i=0;i<=n;i++){const z=t.getPointAtLength(prev+.01+(L1-prev-.01)*i/n);a.push([+z.x.toFixed(2),+z.y.toFixed(2)])}
         prev=L1;const d0=Math.hypot(a[0][0]-a[n][0],a[0][1]-a[n][1]);L.push({p:a,c:d0<.15})})}
     else run(e)});s.remove();return L};
  res[id]={k,sh,lv,tex,icon:pts(BG_IC[ic],.45),out:pts(bgSh(sh,R,30,'#000'),.8)[0].p}}
 return res},{code});
fs.mkdirSync('/home/claude/work/b3d/tex',{recursive:true});
for(const id in out){await p.setContent('<body style="margin:0">'+out[id].tex+'</body>');await p.screenshot({path:'/home/claude/work/b3d/tex/'+id+'.png',clip:{x:0,y:0,width:512,height:512}});delete out[id].tex}
fs.writeFileSync('/home/claude/work/b3d/tex/bd.json',JSON.stringify(out));console.log(Object.keys(out).length,out.att1.icon.length,out.dawn.icon.map(l=>l.p.length));await b.close()})().catch(e=>{console.log(e);process.exit(1)})
