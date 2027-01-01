// Free animatic from existing photos: node montage/build.js
const {chromium}=require('playwright'),fs=require('fs'),path=require('path'),{execFileSync}=require('child_process');
const root=path.join(__dirname,'..'),tmp=fs.mkdtempSync(path.join(require('os').tmpdir(),'montage-'));
const uri=f=>'data:image/png;base64,'+fs.readFileSync(path.join(root,'refs',f)).toString('base64');
const base='<meta charset="utf-8"><style>*{box-sizing:border-box;margin:0}body{width:1080px;height:1920px;overflow:hidden;font-family:Inter,Helvetica,Arial,sans-serif;background:#0f2a2c;display:flex;align-items:center;justify-content:center;color:#111}</style>';
const typing=t=>`${base}<style>body{background:#f4f3ef;flex-direction:column}</style><h1 style="font-size:70px;margin-bottom:60px">Where should we start?</h1><div style="width:940px;height:170px;background:#fff;border-radius:40px;box-shadow:0 20px 60px #0002;display:flex;align-items:center;padding:0 50px;font-size:48px">${t}<span style="width:4px;height:60px;background:#111;margin-left:4px"></span></div>`;
const site=s=>`${base}<div style="width:880px;height:1700px;background:${s.bg};border-radius:80px;border:18px solid #111;overflow:hidden;text-align:center">
<div style="padding:50px 40px 34px;font-size:42px;font-weight:700">${s.name}</div>
<div style="height:760px;background:url(${uri(s.img)}) center ${s.pos}/${s.size} no-repeat"></div>
<h1 style="font-size:78px;line-height:1.08;padding:55px 40px 20px">${s.head}</h1><p style="font-size:38px;color:#555">${s.sub}</p>
<div style="display:inline-block;margin-top:50px;background:${s.btn};color:#fff;font-size:44px;font-weight:600;padding:34px 100px;border-radius:99px">${s.cta}</div></div>`;
const biz=[
 {img:'Image1_store.png',name:'Home Cupcake Co.',head:'Made in our kitchen',sub:'Custom boxes for any day',cta:'Order now',bg:'#fff7f1',btn:'#b4475d',pos:'38%',size:'cover'},
 {img:'barber.png',name:'Corner Barbershop',head:'Your chair is ready',sub:'Cuts and shaves, all week',cta:'Book a cut',bg:'#f3efe7',btn:'#1f3a34',pos:'30%',size:'cover'},
 {img:'baker_shop.png',name:'Neighborhood Bakery',head:'Baked this morning',sub:'Bread and pastry, made here',cta:'See the menu',bg:'#fbf6ec',btn:'#8a4b1f',pos:'40%',size:'cover'},
 {img:'daycare.png',name:'Little House Daycare',head:'Now enrolling',sub:'Come visit our new space',cta:'Book a visit',bg:'#f1f6f2',btn:'#2f6f8f',pos:'30%',size:'cover'}];
const end=`${base}<style>body{flex-direction:column;color:#fff;text-align:center;background:radial-gradient(circle at 30% 20%,#2f7d6d,#123238 55%,#0a1518)}</style><h1 style="font-size:104px;line-height:1.08">Free websites<br>for all<br>businesses.</h1><div style="margin-top:80px;background:#fff;color:#111;font-size:46px;font-weight:600;padding:36px 110px;border-radius:99px">Start free</div>`;
(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:1920}}),shots=[];
 const snap=async(html,sec,zoom)=>{const f=path.join(tmp,shots.length+'.png');await p.setContent(html);await p.screenshot({path:f});shots.push({f,sec,zoom})};
 const q='I need a website';for(let i=1;i<=q.length;i++)await snap(typing(q.slice(0,i)),i===q.length?0.8:0.08,0);
 for(const s of biz){shots.push({f:path.join(root,'refs',s.img),sec:1.6,zoom:1});await snap(site(s),1.2,1)}
 await snap(end,2.6,0);await b.close();
 const parts=shots.map((s,i)=>{const out=path.join(tmp,'p'+i+'.mp4'),n=Math.max(2,Math.round(s.sec*30));
  const vf=s.zoom?`scale=2160:3840:force_original_aspect_ratio=increase,crop=2160:3840,zoompan=z='1+0.06*on/${n}':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d=${n}:s=1080x1920:fps=30`:'scale=1080:1920';
  const input=s.zoom?['-i',s.f]:['-loop','1','-framerate','30','-i',s.f];
  execFileSync('ffmpeg',['-v','error','-y',...input,'-vf',vf,'-frames:v',String(n),'-c:v','libx264','-pix_fmt','yuv420p','-crf','20',out]);return `file '${out}'`});
 fs.writeFileSync(path.join(tmp,'list.txt'),parts.join('\n'));
 const final=path.join(__dirname,'montage.mp4');
 execFileSync('ffmpeg',['-v','error','-y','-f','concat','-safe','0','-i',path.join(tmp,'list.txt'),'-c','copy',final]);
 execFileSync('ffmpeg',['-v','error','-y','-i',final,'-vf','fps=1,scale=270:-1,tile=5x3','-frames:v','1',path.join(tmp,'sheet.jpg')]);
 console.log(path.join(tmp,'sheet.jpg'))})();
