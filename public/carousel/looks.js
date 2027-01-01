/* TilksWeb carousel looks: each draws one 1080x1350 slide. */
const W=1080,H=1350;
const lum=h=>{const v=[1,3,5].map(i=>parseInt(h.substr(i,2),16)/255).map(x=>x<=.03928?x/12.92:Math.pow((x+.055)/1.055,2.4));return .2126*v[0]+.7152*v[1]+.0722*v[2]};
const on=h=>lum(h)>.3?'#15152B':'#FFFFFF';
function mix(a,b,t){const f=i=>Math.round(parseInt(a.substr(i,2),16)*(1-t)+parseInt(b.substr(i,2),16)*t).toString(16).padStart(2,'0');return '#'+f(1)+f(3)+f(5)}
function rng(s){return()=>{s|=0;s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}}
function noise(x,y){const h=(a,b)=>{const s=Math.sin(a*127.1+b*311.7)*43758.5453;return s-Math.floor(s)};const xi=Math.floor(x),yi=Math.floor(y),f=t=>t*t*(3-2*t),u=f(x-xi),v=f(y-yi);return (h(xi,yi)*(1-u)+h(xi+1,yi)*u)*(1-v)+(h(xi,yi+1)*(1-u)+h(xi+1,yi+1)*u)*v}
function wrap(c,txt,w){const out=[];for(const p of String(txt).split('\n')){let l='';for(const k of p.split(/\s+/)){if(!k)continue;const t=l?l+' '+k:k;if(c.measureText(t).width>w&&l){out.push(l);l=k}else l=t}out.push(l)}return out}
/* biggest size at which the text fits the box */
function fit(c,txt,font,w,h,max,min,lh){let lo=min,hi=max,best=null;while(hi-lo>1){const s=(lo+hi)/2;c.font=font.replace('$',s);const L=wrap(c,txt,w);const ok=L.length*s*lh<=h&&L.every(l=>c.measureText(l).width<=w);if(ok){best={s,L};lo=s}else hi=s}if(!best){c.font=font.replace('$',min);best={s:min,L:wrap(c,txt,w)}}c.font=font.replace('$',best.s);best.h=best.L.length*best.s*lh;best.lh=lh;return best}
function put(c,f,x,y,al){c.textAlign=al||'left';c.textBaseline='alphabetic';f.L.forEach((l,i)=>c.fillText(l,x,y+f.s*.86*Math.min(1,f.lh)+i*f.s*f.lh+(f.lh>1?f.s*(f.lh-1)*.4:0)));return y+f.h}
function cover(c,im,x,y,w,h){const iw=im.naturalWidth||im.width,ih=im.naturalHeight||im.height,k=Math.max(w/iw,h/ih),sw=w/k,sh=h/k;c.drawImage(im,(iw-sw)/2,(ih-sh)*.4,sw,sh,x,y,w,h)}
function rr(c,x,y,w,h,r){c.beginPath();c.moveTo(x+r,y);c.arcTo(x+w,y,x+w,y+h,r);c.arcTo(x+w,y+h,x,y+h,r);c.arcTo(x,y+h,x,y,r);c.arcTo(x,y,x+w,y,r);c.closePath()}
let GR=null;
function grain(c,a){if(!GR){GR=document.createElement('canvas');GR.width=GR.height=256;const g=GR.getContext('2d'),d=g.createImageData(256,256),r=rng(5);for(let i=0;i<d.data.length;i+=4){const v=r()*255;d.data[i]=d.data[i+1]=d.data[i+2]=v;d.data[i+3]=255}g.putImageData(d,0,0)}c.save();c.globalAlpha=a;c.globalCompositeOperation='multiply';c.fillStyle=c.createPattern(GR,'repeat');c.fillRect(0,0,W,H);c.restore()}
/* photo or drawn picture turned into print dots */
function halftone(c,paint,x,y,w,h,col,step){const q=document.createElement('canvas'),nw=Math.ceil(w/step),nh=Math.ceil(h/step);q.width=nw;q.height=nh;const g=q.getContext('2d');paint(g,nw,nh);const d=g.getImageData(0,0,nw,nh).data;c.save();c.beginPath();c.rect(x,y,w,h);c.clip();c.fillStyle=col;c.beginPath();for(let j=0;j<nh;j++)for(let i=0;i<nw;i++){const k=(j*nw+i)*4,v=1-(d[k]*.3+d[k+1]*.59+d[k+2]*.11)/255,r=step*.72*Math.sqrt(Math.max(0,v));if(r>.6){const cx=x+(i+.5+(j%2?.5:0))*step,cy=y+(j+.5)*step;c.moveTo(cx+r,cy);c.arc(cx,cy,r,0,6.2832)}}c.fill();c.restore()}
function sig(c,b,x,y,size,al,col){const t=b.handle||b.name;c.fillStyle=col;c.font=`700 ${size}px Bri`;c.textAlign=al;c.textBaseline='alphabetic';if(b.logo){const lh=size*1.9,lw=Math.min(lh*3.4,lh*b.logo.width/b.logo.height),tw=t?c.measureText(t).width+14:0;let x0=al=='right'?x-lw-tw:al=='center'?x-(lw+tw)/2:x;c.drawImage(b.logo,x0,y-lh*.72,lw,lh);c.textAlign='left';if(t)c.fillText(t,x0+lw+14,y)}else if(t)c.fillText(t,x,y)}

const LOOKS=[
{id:'tabloid',name:'Front page',c:['#D7263D','#F4EFE2'],draw(c,s,i,n,b,c1,c2){
  const ink='#17130F',paper=c2;c.fillStyle=paper;c.fillRect(0,0,W,H);
  const M=64,name=(b.name||'The Daily').toUpperCase();
  c.fillStyle=ink;
  if(i==0){const m=fit(c,name,'700 $px Gel',W-2*M,120,112,40,1);put(c,m,W/2,52,'center');c.fillRect(M,178,W-2*M,8);c.fillRect(M,192,W-2*M,2);
    c.font='700 24px Gel';c.textAlign='left';c.fillText(b.handle||'',M,230);c.textAlign='right';c.fillText('Page '+(i+1)+' of '+n,W-M,230);c.fillRect(M,248,W-2*M,2)}
  else{c.font='700 28px Gel';c.textAlign='left';c.fillText(b.name||'The Daily',M,84);c.textAlign='right';c.fillText('Page '+(i+1)+' of '+n,W-M,84);c.fillRect(M,104,W-2*M,6)}
  const top=i==0?276:140,T=fit(c,s.t.toUpperCase(),'400 $px Ant',W-2*M,i==0?520:470,300,60,1.1);
  c.fillStyle=i==0?ink:c1;let y=put(c,T,M,top)+22;
  const th=s.b?(i==0?150:0):0;
  if(s.b){if(i==0){const B=fit(c,s.b,'700 $px Gel',W-2*M-48,110,46,26,1.25);c.fillStyle=c1;c.fillRect(M,y,W-2*M,B.h+40);c.fillStyle=on(c1);put(c,B,M+24,y+20);y+=B.h+66}
    else{c.fillStyle=ink;const B=fit(c,s.b,'400 $px Gel',W-2*M,s.img?300:520,62,30,1.34);y=put(c,B,M,y+10)+36}}
  const ph=H-y-64;if(ph>120)halftone(c,(g,w,h)=>{g.fillStyle='#fff';g.fillRect(0,0,w,h);if(s.img)cover(g,s.img,0,0,w,h);else{const r=rng(i*7+3);const G=g.createLinearGradient(0,0,0,h);G.addColorStop(0,'#aaa');G.addColorStop(1,'#eee');g.fillStyle=G;g.fillRect(0,0,w,h);const S=g.createLinearGradient(w*.3,0,w*.7,h);S.addColorStop(0,'#555');S.addColorStop(1,'#000');g.fillStyle=S;g.textAlign='center';g.textBaseline='alphabetic';const z=Math.min(h*1.5,w*.95);g.font='400 '+z+'px Ant';g.fillText(i+1,w*(.25+.5*(n>1?i/(n-1):.5)),h*.5+z*.43)}},M,y,W-2*M,ph,ink,9);
  grain(c,.07)}},

{id:'chart',name:'Eye chart',c:['#C81D25','#FDFCF7'],draw(c,s,i,n,b,c1,c2){
  c.fillStyle=c2;c.fillRect(0,0,W,H);const ink=on(c2);
  const g=c.createRadialGradient(W/2,H*.4,200,W/2,H*.4,900);g.addColorStop(0,'rgba(255,255,255,.5)');g.addColorStop(1,'rgba(0,0,0,.07)');c.fillStyle=g;c.fillRect(0,0,W,H);
  const words=s.t.toUpperCase().split(/\s+/).filter(Boolean),rows=[];let goal=[4,7,10,13,16,19,22,25],k=0;
  for(const w of words){const cur=rows[rows.length-1];if(cur&&(cur+' '+w).length<=goal[Math.min(rows.length-1,7)])rows[rows.length-1]+=' '+w;else rows.push(w)}
  const bodyH=s.b?(i==0?190:330):40,avail=H-130-bodyH-110;let prev=430;const sizes=rows.map(r=>{let z=prev;for(;z>40;z-=2){c.font=`400 ${z}px Arc`;if(c.measureText(r).width+r.length*z*.07<=W-250)break}prev=z*.84;return z});
  const tot=sizes.reduce((a,z)=>a+z*.74+46,0),q=Math.min(1,avail/tot);let y=100+Math.max(0,(avail-tot*q)*.35);
  rows.forEach((r,j)=>{const z=sizes[j]*q,sp=z*.07;c.font=`400 ${z}px Arc`;c.fillStyle=ink;c.textBaseline='alphabetic';c.textAlign='left';let tw=0;for(const ch of r)tw+=c.measureText(ch).width+sp;let x=(W-tw+sp)/2;y+=z*.74;for(const ch of r){c.fillText(ch,x,y);x+=c.measureText(ch).width+sp}
    c.font='700 24px Bri';c.fillStyle=ink;c.globalAlpha=.55;c.fillText(j+1,W-80,y);c.globalAlpha=1;y+=46*q;
    if(j==0||j==rows.length-1){c.fillStyle=j==0?c1:mix(c1,ink,.0);c.fillRect(70,y-26*q,W-140,j==0?8:8)}});
  if(s.b){c.fillStyle=ink;const B=fit(c,s.b,'400 $px Bri',W-180,bodyH,56,30,1.3);put(c,B,W/2,H-118-bodyH+(bodyH-B.h)/2,'center')}
  sig(c,b,70,H-62,28,'left',ink);c.fillStyle=ink;c.font='700 28px Bri';c.textAlign='right';c.fillText(i+1+'/'+n,W-70,H-62)}},

{id:'hazard',name:'Warning label',c:['#FFC400','#14110B'],draw(c,s,i,n,b,c1,c2){
  c.fillStyle=c1;c.fillRect(0,0,W,H);const st=(y,h)=>{c.save();c.beginPath();c.rect(0,y,W,h);c.clip();c.fillStyle=c2;for(let x=-h*2-((i*W)%144);x<W+h*2;x+=144){c.beginPath();c.moveTo(x,y+h);c.lineTo(x+h,y);c.lineTo(x+h+72,y);c.lineTo(x+72,y+h);c.fill()}c.restore()};
  st(0,92);st(H-92,92);const M=70;let y=140;
  c.fillStyle=c2;rr(c,M,y,W-2*M,170,18);c.fill();
  c.save();c.translate(M+98,y+87);c.fillStyle=c1;c.beginPath();c.moveTo(0,-66);c.lineTo(74,58);c.lineTo(-74,58);c.closePath();c.lineJoin='round';c.lineWidth=14;c.strokeStyle=c1;c.fill();c.stroke();c.fillStyle=c2;c.font='400 92px Ant';c.textAlign='center';c.textBaseline='alphabetic';c.fillText(i==0?'!':i+1,0,52);c.restore();
  c.fillStyle=c1;const N=fit(c,(b.name||'Notice').toUpperCase(),'400 $px Ant',W-2*M-250,120,92,34,1.1);put(c,N,M+205,y+85-N.h/2+4);y+=200;
  const bh=s.b?(s.img?220:i==0?240:400):0,ih=s.img?300:0,T=fit(c,s.t.toUpperCase(),'400 $px Ant',W-2*M,H-92-50-y-bh-ih-(ih?30:0)-30,330,60,1.12);c.fillStyle=c2;const free=H-92-44-bh-ih-(ih?30:0)-y-T.h;y=put(c,T,M,y+Math.max(0,free*.3));
  if(s.img){c.save();rr(c,M,H-136-bh-30-ih,W-2*M,ih,18);c.clip();cover(c,s.img,M,H-136-bh-30-ih,W-2*M,ih);c.restore();c.lineWidth=10;c.strokeStyle=c2;c.stroke()}
  if(s.b){const by=H-136-bh;c.fillStyle=c2;rr(c,M,by,W-2*M,bh,18);c.fill();c.fillStyle=c1;const B=fit(c,s.b,'700 $px Bri',W-2*M-88,bh-60,64,28,1.25);put(c,B,M+44,by+(bh-B.h)/2)}
  grain(c,.05)}},

{id:'matchbox',name:'Matchbox',c:['#C8281E','#F3C64E'],draw(c,s,i,n,b,c1,c2){
  const cream='#FBF0D2',ink=mix(c1,'#000000',.72);c.fillStyle=cream;c.fillRect(0,0,W,H);c.fillStyle=c1;rr(c,34,34,W-68,H-68,26);c.fill();c.save();rr(c,62,62,W-124,H-124,12);c.fillStyle=c2;c.fill();c.clip();
  const cx=W/2,cy=i==0?470:420;c.fillStyle=c1;for(let k=0;k<32;k+=2){const a=k/32*6.2832+i*.1,d=6.2832/32;c.beginPath();c.moveTo(cx,cy);c.lineTo(cx+1600*Math.cos(a),cy+1600*Math.sin(a));c.lineTo(cx+1600*Math.cos(a+d),cy+1600*Math.sin(a+d));c.fill()}
  const R=i==0?300:225;c.fillStyle=ink;c.beginPath();c.arc(cx,cy,R+26,0,7);c.fill();c.fillStyle=cream;c.beginPath();c.arc(cx,cy,R+12,0,7);c.fill();c.save();c.beginPath();c.arc(cx,cy,R,0,7);c.clip();c.fillStyle=mix(c1,'#101820',.82);c.fillRect(0,0,W,H);
  if(s.img)cover(c,s.img,cx-R,cy-R,2*R,2*R);else{c.save();c.translate(cx,cy);const z=R/300;c.scale(z,z);c.rotate((i%2?-1:1)*.14);c.fillStyle='#E9C88F';c.fillRect(-17,-20,34,400);c.fillStyle='#C99B58';c.fillRect(6,-20,11,400);const fl=(k,col)=>{c.fillStyle=col;c.beginPath();c.moveTo(0,-250*k-10);c.bezierCurveTo(130*k,-110*k,120*k,60*k,0,70*k);c.bezierCurveTo(-120*k,60*k,-115*k,-70*k,-34*k,-130*k);c.bezierCurveTo(-26*k,-90*k,0,-120*k,0,-250*k-10);c.fill()};fl(1,c1);fl(.74,c2);fl(.44,cream);c.fillStyle=ink;c.beginPath();c.ellipse(0,10,27,38,0,0,7);c.fill();c.restore()}
  c.restore();c.restore();
  const py=i==0?830:700,ph=H-py-100;c.fillStyle=ink;rr(c,100,py-10,W-200,ph+20,16);c.fill();c.fillStyle=cream;rr(c,112,py+2,W-224,ph-4,10);c.fill();
  const bh=s.b?(i==0?120:250):0,T=fit(c,s.t,'400 $px You',W-300,ph-bh-150,150,44,1.06);c.fillStyle=c1;const free=ph-bh-140-T.h;let y=put(c,T,W/2,py+34+free*.35,'center');
  if(s.b){c.fillStyle=ink;const B=fit(c,s.b,'700 $px Gel',W-310,bh-10,50,26,1.28);put(c,B,W/2,y+20,'center')}
  sig(c,b,W/2,H-122,27,'center',ink);
  c.fillStyle=cream;c.strokeStyle=ink;c.lineWidth=8;c.beginPath();c.arc(W-150,150,54,0,7);c.fill();c.stroke();c.fillStyle=ink;c.font='400 50px Arc';c.textAlign='center';c.fillText(i+1,W-150,168);grain(c,.1)}},

{id:'trail',name:'Trail map',c:['#1E4D3A','#F2A33A'],draw(c,s,i,n,b,c1,c2){
  c.fillStyle=c1;c.fillRect(0,0,W,H);const ox=i*W,f=(x,y)=>noise((x+ox)/420+3,y/420+1)*.7+noise((x+ox)/170,y/170+9)*.3,S=30,ink=on(c1);
  if(s.img){c.save();c.beginPath();c.rect(0,0,W,620);c.clip();cover(c,s.img,0,0,W,620);c.restore();const g=c.createLinearGradient(0,250,0,625);g.addColorStop(0,c1+'00');g.addColorStop(1,c1);c.fillStyle=g;c.fillRect(0,0,W,625)}
  for(let L=.14;L<.9;L+=.055){const major=Math.round((L-.14)/.055)%4==0;c.strokeStyle=ink;c.globalAlpha=major?.34:.17;c.lineWidth=major?4:2.2;c.beginPath();for(let y=s.img?600:0;y<H;y+=S)for(let x=0;x<W;x+=S){const a=f(x,y),d=f(x+S,y),e=f(x+S,y+S),h=f(x,y+S),P=[];const t=(p,q)=>(L-p)/(q-p);if((a<L)!=(d<L))P.push([x+S*t(a,d),y]);if((d<L)!=(e<L))P.push([x+S,y+S*t(d,e)]);if((e<L)!=(h<L))P.push([x+S*t(h,e),y+S]);if((h<L)!=(a<L))P.push([x,y+S*t(a,h)]);for(let k=0;k+1<P.length;k+=2){c.moveTo(...P[k]);c.lineTo(...P[k+1])}}c.stroke()}c.globalAlpha=1;
  const R=x=>1130+70*Math.sin((x+ox)/250)+34*Math.sin((x+ox)/97+1);c.strokeStyle=c2;c.lineWidth=13;c.lineCap='round';c.setLineDash([2,30]);c.lineDashOffset=ox%32;c.beginPath();for(let x=i==0?180:-20;x<=(i==n-1?W-200:W+20);x+=10)c.lineTo(x,R(x));c.stroke();c.setLineDash([]);
  const px=i==n-1?W-200:i==0?180:W/2,py=R(px);c.save();c.translate(px,py);c.fillStyle=c2;c.beginPath();c.moveTo(0,0);c.bezierCurveTo(-20,-50,-58,-70,-58,-116);c.arc(0,-116,58,Math.PI,0);c.bezierCurveTo(58,-70,20,-50,0,0);c.fill();c.fillStyle=on(c2);c.font='400 54px Arc';c.textAlign='center';c.textBaseline='alphabetic';c.fillText(i+1,0,-97);c.restore();
  const y0=s.img?440:110,lim=900-y0,bh=s.b?Math.min(lim*.42,270):0;c.fillStyle=ink;const T=fit(c,s.t,'700 $px Bri',W-170,lim-bh-30,200,54,1);let y=put(c,T,84,y0);if(s.b){const B=fit(c,s.b,'400 $px Bri',W-210,bh,60,30,1.28);put(c,B,88,y+34)}
  sig(c,b,84,H-60,30,'left',ink)}},

{id:'stamp',name:'Postage stamp',c:['#2D5DA8','#F7B8A4'],draw(c,s,i,n,b,c1,c2){
  c.fillStyle=c2;c.fillRect(0,0,W,H);const bh=s.b?(i==0?170:290):30,x=90,y=80,w=W-180,h=H-80-bh-120;
  c.save();c.translate(W/2,y+h/2);c.rotate((i%2?1:-1)*.018);c.translate(-W/2,-y-h/2);
  const path=()=>{const r=15,p=45;c.beginPath();c.rect(x,y,w,h);const nx=Math.round(w/p),ny=Math.round(h/p);for(let k=0;k<=nx;k++)for(const yy of[y,y+h]){const a=x+k*w/nx;c.moveTo(a+r,yy);c.arc(a,yy,r,0,6.2832,true)}for(let k=0;k<=ny;k++)for(const xx of[x,x+w]){const a=y+k*h/ny;c.moveTo(xx+r,a);c.arc(xx,a,r,0,6.2832,true)}};
  c.save();c.shadowColor='rgba(40,20,20,.32)';c.shadowBlur=30;c.shadowOffsetY=14;c.fillStyle='#FFFDF6';c.fillRect(x+12,y+12,w-24,h-24);c.restore();c.fillStyle='#FFFDF6';c.fillRect(x,y,w,h);c.fillStyle=c2;const nx=Math.round(w/45),ny=Math.round(h/45);for(let k=0;k<=nx;k++)for(const yy of[y,y+h]){c.beginPath();c.arc(x+k*w/nx,yy,14,0,7);c.fill()}for(let k=0;k<=ny;k++)for(const xx of[x,x+w]){c.beginPath();c.arc(xx,y+k*h/ny,14,0,7);c.fill()}
  const ix=x+50,iy=y+50,iw=w-100,ih=h-100;c.save();c.beginPath();c.rect(ix,iy,iw,ih);c.clip();c.fillStyle=c1;c.fillRect(ix,iy,iw,ih);
  if(s.img){cover(c,s.img,ix,iy,iw,ih);const g=c.createLinearGradient(0,iy+ih*.25,0,iy+ih);g.addColorStop(0,c1+'00');g.addColorStop(.75,c1);c.fillStyle=g;c.fillRect(ix,iy,iw,ih)}
  else{const lt=mix(c1,'#FFFFFF',.25),dk=mix(c1,'#000000',.3);c.fillStyle=c2;c.beginPath();c.arc(ix+iw*(.72-.1*(i%3)),iy+ih*.24,120,0,7);c.fill();const r=rng(i*31+11);for(let k=0;k<4;k++){c.fillStyle=mix(lt,dk,k/3);c.beginPath();const by=iy+ih*(.34+k*.09);c.moveTo(ix,iy+ih);c.lineTo(ix,by+60*r());let X=ix;while(X<ix+iw){const d=150+150*r();c.lineTo(X+d/2,by-120*r()*(1-k*.2));c.lineTo(X+d,by+40*r());X+=d}c.lineTo(ix+iw,iy+ih);c.fill()}}
  c.restore();c.fillStyle='#fff';const T=fit(c,s.t,'700 $px Gel',iw-90,ih*.46,140,46,1.06);c.fillStyle='#FFFFFF';put(c,T,ix+44,iy+ih-T.h-44);c.font='400 92px Arc';c.textAlign='left';c.fillText(i+1,ix+40,iy+112);c.textAlign='right';c.font='700 27px Bri';
  c.restore();c.save();c.translate(W-250,y+150);c.rotate(-.28);c.strokeStyle='#15152B';c.globalAlpha=.78;c.lineWidth=5;c.beginPath();c.arc(0,0,104,0,7);c.stroke();c.beginPath();c.arc(0,0,72,0,7);c.stroke();for(let k=0;k<5;k++){c.beginPath();for(let q=0;q<=230;q+=6)c.lineTo(108+q,-56+k*28+9*Math.sin(q/21));c.stroke()}c.fillStyle='#15152B';const P=fit(c,(b.name||'Post').toUpperCase(),'700 $px Bri',112,90,34,13,1.05);put(c,P,0,-P.h/2,'center');c.restore();
  const ink=on(c2);if(s.b){c.fillStyle=ink;const B=fit(c,s.b,'400 $px Gel',W-190,bh-20,54,28,1.3);put(c,B,95,y+h+46+(bh-20-B.h)*.4)}sig(c,b,95,H-46,27,'left',ink);grain(c,.07)}},

{id:'museum',name:'Gallery wall',c:['#D9D4E6','#E4572E'],draw(c,s,i,n,b,c1,c2){
  c.fillStyle=c1;c.fillRect(0,0,W,H);const ink=on(c1),fy=1160;const cx=W/2,g=c.createRadialGradient(cx,430,60,cx,520,820);g.addColorStop(0,'rgba(255,255,255,.62)');g.addColorStop(1,'rgba(20,10,50,.20)');c.fillStyle=g;c.fillRect(0,0,W,fy);
  const wood=mix(c1,'#3A2A22',.72);c.fillStyle=wood;c.fillRect(0,fy,W,H-fy);c.fillStyle='rgba(255,255,255,.07)';for(let k=0;k<5;k++)c.fillRect(0,fy+22+k*k*9,W,3);c.fillStyle='#FFFFFF';c.fillRect(0,fy-30,W,30);c.fillStyle='rgba(0,0,0,.18)';c.fillRect(0,fy-2,W,8);
  const art=(x,y,w,h)=>{c.save();c.shadowColor='rgba(30,15,50,.45)';c.shadowBlur=46;c.shadowOffsetY=26;c.fillStyle='#211A18';c.fillRect(x-26,y-26,w+52,h+52);c.restore();c.fillStyle='#FBFAF6';c.fillRect(x-10,y-10,w+20,h+20);c.save();c.beginPath();c.rect(x,y,w,h);c.clip();if(s.img)cover(c,s.img,x,y,w,h);else{const r=rng(i*13+5),P=[c2,mix(c2,'#14213D',.8),mix(c2,'#FFFFFF',.55),mix(c2,'#F2C14E',.7)];c.fillStyle=P[2];c.fillRect(x,y,w,h);for(let k=0;k<6;k++){c.fillStyle=P[(k+i)%4];c.beginPath();const a=x+w*r(),d=y+h*r(),R=h*(.16+.28*r());if(k%3==0)c.arc(a,d,R,0,7);else if(k%3==1)c.arc(a,d,R,r()*6,r()*6+3.14);else c.rect(a-R,d-R*.3,R*1.6,R*.6);c.fill()}}c.restore()};
  if(i==0){art(250,140,580,430);c.fillStyle=ink;const T=fit(c,s.t,'700 $px Gel',W-160,330,170,50,1.02);let y=put(c,T,W/2,660+(330-T.h)*.3,'center');if(s.b){const B=fit(c,s.b,'400 $px Bri',W-240,1110-y-20,42,24,1.3);put(c,B,W/2,y+18,'center')}}
  else{art(110,130,860,440);c.save();c.shadowColor='rgba(30,15,50,.3)';c.shadowBlur=16;c.shadowOffsetY=8;c.fillStyle='#FFFFFF';c.fillRect(110,660,860,420);c.restore();c.fillStyle='#1B1720';const T=fit(c,s.t,'700 $px Gel',780,s.b?180:340,92,36,1.08);let y=put(c,T,150,692);if(s.b){const B=fit(c,s.b,'400 $px Bri',780,1055-y-18,50,26,1.3);put(c,B,150,y+18)}}
  sig(c,b,70,H-70,29,'left','#FFFFFF');c.fillStyle='#fff';c.font='700 29px Bri';c.textAlign='right';c.fillText('Room '+(i+1),W-70,H-70)}},

{id:'paper',name:'Cut paper',c:['#0F4C75','#FF8A5B'],draw(c,s,i,n,b,c1,c2){
  const sky=mix(c2,'#FFFFFF',.72);c.fillStyle=sky;c.fillRect(0,0,W,H);c.save();c.shadowColor='rgba(10,20,50,.3)';c.shadowBlur=26;c.shadowOffsetY=10;c.fillStyle=c2;c.beginPath();c.arc((n>1?(.78-.56*i/(n-1)):.7)*W,260,i==0?170:130,0,7);c.fill();c.restore();
  if(s.img){c.save();c.shadowColor='rgba(10,20,50,.35)';c.shadowBlur=26;c.shadowOffsetY=12;c.fillStyle='#fff';c.fillRect(90,80,W-180,500);c.restore();cover(c,s.img,112,102,W-224,456)}
  const ox=i*W,N=5;for(let k=0;k<N;k++){const y0=430+k*92,am=64-7*k,col=mix(mix(c1,'#FFFFFF',.62),c1,k/(N-1));c.save();c.shadowColor='rgba(5,15,45,.42)';c.shadowBlur=24;c.shadowOffsetY=-9;c.fillStyle=col;c.beginPath();c.moveTo(-40,H+60);for(let x=-40;x<=W+40;x+=8){const X=x+ox;c.lineTo(x,y0+am*Math.sin(X/(190-16*k)+k*1.7)+am*.4*Math.sin(X/83+k))}c.lineTo(W+40,H+60);c.fill();c.restore()}
  const ink=on(c1),top=s.img?900:860,lim=H-top-120,bh=s.b?lim*.42:0;c.fillStyle=ink;const T=fit(c,s.t,/[^\x20-\x7e\u00c0-\u00ff\u0160\u0161\u016a\u016b\u017d\u017e\u2010-\u2026]/.test(s.t)?'400 $px Arc':'400 $px Eri',W-170,lim-bh-16,150,42,1.04);let y=put(c,T,85,top);if(s.b){c.fillStyle=ink;const B=fit(c,s.b,'400 $px Bri',W-180,bh,52,27,1.27);put(c,B,88,y+22)}
  sig(c,b,85,H-56,28,'left',ink);c.fillStyle=ink;c.font='700 28px Bri';c.textAlign='right';c.fillText(i+1+'/'+n,W-85,H-56);grain(c,.09)}}
];
const EX={
tabloid:{n:'The Night Oven',h:'@nightoven',s:[['Day-old bread makes better toast','Bakers know why. Most of us throw it out.'],['It has lost water','Fresh bread steams before it browns. Dry bread goes straight to crisp.'],['Cut it thick','About two centimetres. Crisp outside, still soft in the middle.'],['Ask for yesterday\'s loaf','Same bread. Better toast tomorrow.']]},
chart:{n:'Plain Signs',h:'@plainsigns',s:[['Can people read your sign from across the road?','Try this tonight.'],['Cross the road','Stand where a stranger would stand, at dusk.'],['Read it out loud','Squinting? So is everyone else.'],['Cut half the words','Keep what you sell. Make it twice as big.']]},
hazard:{n:'Spoke & Chain',h:'@spokeandchain',s:[['Do not ignore that squeak','Your bike is telling you something.'],['First, check the chain','Dry metal is rubbing on metal. Wipe it, oil it, wipe it again.'],['Still there?','Spin each wheel and listen at the brakes.'],['Never oil the brakes','That squeak needs cleaning, not oil.']]},
matchbox:{n:'Small Fires',h:'@smallfires',s:[['One match. One fire.','How to stop wasting the whole box.'],['Start thinner','Dry twigs, as thin as a pencil lead. Big logs come much later.'],['Leave gaps','A fire needs air as much as it needs wood.'],['End it cold','Water, stir, more water. Too hot to touch is too hot to leave.']]},
trail:{n:'Slow Miles',h:'@slowmiles',s:[['The best view is before the top','Most people walk straight past it.'],['Everyone stops at the summit','So that is where the crowd is.'],['Turn around one bend early','You get the valley, and nobody in your photo.'],['Then bring out the flask','You found the good seat.']]},
stamp:{n:'Harbour House',h:'@harbourhouse',s:[['Send one postcard this year','It takes four minutes.'],['Say one small thing','What you ate. What you heard. Not the weather.'],['Write the address first','Then you can\'t run out of room for it.'],['Post it before you leave','Cards that travel home in a bag never get sent.']]},
museum:{n:'Kiln Street',h:'@kilnstreet',s:[['This bowl broke, and got better','Here is how.'],['The pieces were kept','In Japan, kintsugi joins broken pottery with lacquer and powdered gold.'],['The crack stays visible','Nothing is hidden. The repair becomes the pattern.'],['Keep the pieces','The next thing you break might be worth it.']]},
paper:{n:'Tide Table',h:'@tidetable',s:[['How does a wave know when to break?','It feels the bottom.'],['The bottom slows it down','In shallow water the wave drags, and gets shorter and taller.'],['The top keeps going','Soon the crest is moving faster than the water under it.'],['So it falls over','Next time, watch where it happens. That is where it gets shallow.']]}};
function paint(cv,look,s,i,n,b,c1,c2,scale){cv.width=W*scale;cv.height=H*scale;const c=cv.getContext('2d');c.setTransform(scale,0,0,scale,0,0);c.save();look.draw(c,s,i,n,b,c1,c2);c.restore()}
