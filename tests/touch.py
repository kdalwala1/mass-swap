from pathlib import Path
from playwright.sync_api import sync_playwright
from threading import Thread
import http.server,re
class Handler(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*args):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),Handler)
Thread(target=srv.serve_forever,daemon=True).start()
test="""
window.run=async()=>{
let clock=performance.now(),step=()=>loop(clock+=50);
const key=(k,down)=>window.dispatchEvent(new KeyboardEvent(down?'keydown':'keyup',{key:k,bubbles:true,cancelable:true}));
function check(ok,msg){if(!ok)throw Error(msg+' at '+pos.toArray()+' stage '+stage+':'+part+' time '+time+' state '+state)}

function fire(el,kind,x,y){
 el.dispatchEvent(new PointerEvent('pointer'+kind,{pointerType:'touch',pointerId:1,clientX:x,clientY:y,bubbles:true,cancelable:true}))
}
joy.setPointerCapture=$('act').setPointerCapture=cv.setPointerCapture=()=>{};
function walk(x,z){
 for(let i=0;i<120&&dist(x,z)>.16;i++){
 const r=joy.getBoundingClientRect();
 const a=Math.atan2(x-pos.x,pos.z-z)+yaw;
 fire(joy,'down',r.x+r.width/2+45*Math.sin(a),r.y+r.height/2-45*Math.cos(a));step();
 }
 fire(joy,'up',0,0);step();check(dist(x,z)<.25,'touch travel '+x+' '+z);
}
function waitForm(g){
 for(let i=0;giant!==g&&i<600;i++)step();
 check(giant===g,'phase stalled');
}
function act(){
 const s=stage,p=part,k=actionKeys[s];
 waitForm(!!(s%2));
 if(s===3){
 for(let i=0;i<3;i++){fire($('act'),'down',1,1);step();fire($('act'),'up',1,1);step()}
 }else{
 fire($('act'),'down',1,1);for(let i=0;i<65&&stage===s&&part===p;i++)step();fire($('act'),'up',1,1);
 }
 check(stage!==s||part!==p,'interaction failed '+k);
 console.log('Chapter '+number(chapter)+' step '+s+'.'+p+' '+k+' at '+time.toFixed(2));
}
$('start').click();step();

fire(cv,'down',100,200);fire(cv,'move',120,230);fire(cv,'up',120,230);
check(yaw!==0,'swipe failed');
$('pauseMobile').click();check(paused,'pause');$('resume').click();
$('mute').click();check(muted,'mute');
$('lookMode').click();
await new Promise(r=>setTimeout(r,150));console.log(lookBtn.textContent,desktop,navigator.maxTouchPoints,$('hint').textContent);
check(gyroOn||$('hint').textContent.includes('unavailable'),'gyro fallback');
function hop(x,z){
 $('jump').click();check(!grounded,'jump start');walk(x,z);for(let i=0;i<20&&!grounded;i++)step();check(grounded&&pos.y>.3,'missed jump');
}
for(const c of [3,4,0,1,2]){
 check(chapter===c&&stage===0&&state==='play','chapter not started');

 if(c===4){
  walk(-9,3);walk(-9,6);act();walk(-9,3);walk(-3.25,-3);act();walk(0,2);walk(5,2);walk(9,2);waitForm(false);walk(9,-3.69);act();walk(12,-3);walk(13,-6.3);act();walk(12,-3);walk(11,1);act();walk(13,4);
 }else{
 if(c===0||c===3){walk(-10,-3);walk(-10,-5.5);act();walk(-10,-3)}
 if(c===1){walk(-11,4.4);walk(-9,6);act();walk(-5.9,4.6);walk(-5.9,1.2);walk(-4,1);act()}
 if(c===2){walk(-12,2);hop(-12,5);act();walk(-7,4);hop(-4,4);act();walk(-4,-3);hop(-4,-6);act()}
 walk(-3.25,-3);act();walk(0,2);walk(5,2);check(pos.y>.2,'bridge');walk(9,2);
 waitForm(false);walk(9,4);act();
 if(c===1){walk(13,1);act();walk(11,1);walk(11,5)}
 if(c===2){walk(9,-4);hop(9,-7);act();walk(9,1);walk(11,2);hop(14,2);act()}
 walk(12,5.25);act();walk(11,3);walk(9,2);waitForm(false);
 for(const pt of routes[c][2]){walk(...pt);act()}
 if(c===0||c===3){walk(13,-1.7)}
 else{if(c===2){walk(9,-9);hop(9,-7)}walk(9,2);waitForm(true);walk(1,2);check(pos.x<3,'return crossing');if(c===2){walk(0,0);walk(-9,0);walk(-9,-2);hop(-9,-6.25)}else{walk(-3,5);walk(-6,5)}}
 }
 act();check(won&&state==='end'&&stage===6&&records[c]>=20,'finish');
 await new Promise(resolve=>setTimeout(resolve,1350));
 check($('end').style.display==='grid','result');
 if(c!==2)$('retry').click();
}
return [records,localStorage.massSwapCampaign]
}
"""
with sync_playwright() as p:
 b=p.chromium.launch(args=['--enable-unsafe-swiftshader'])
 page=b.new_page(viewport={'width':390,'height':844},has_touch=True,is_mobile=True)
 page.on('pageerror',lambda e:print('error',e))
 page.on('console',lambda msg: print(msg.text[:160],flush=True))
 s=Path('mass-swap/index.html').read_text(encoding='utf-8')
 s=re.sub(r'requestAnimationFrame\(loop\);?', '', s)
 s=re.sub(r'renderer.render\(scene,\s*camera\)','scene.updateMatrixWorld()',s)
 s=s.replace('</script></body>',test+'</script></body>')
 page.route("**/test.html",lambda r:r.fulfill(body=s,content_type="text/html"))
 page.goto("http://127.0.0.1:"+str(srv.server_port)+"/mass-swap/test.html")
 print(page.evaluate('run()'))
