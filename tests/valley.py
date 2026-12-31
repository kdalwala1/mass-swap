"""Exercise the real free roam logic without rendering frames."""
import os
import re
from pathlib import Path
from playwright.sync_api import sync_playwright

game = Path(__file__).resolve().parents[1] / "mass-swap"
test="""
window.run=async()=>{
const step=()=>loop(last+50);
const key=(k,down)=>window.dispatchEvent(new KeyboardEvent(down?'keydown':'keyup',{key:k,bubbles:true,cancelable:true}));
function check(ok,msg){if(!ok)throw Error(msg+' at '+pos.toArray()+' stage '+stage+':'+part+' time '+time+' state '+state)}
const prior=localStorage.massSwapCampaign;
$('explore').click();
check(roaming&&player.parent===valley.world,'enter');
// Isolate the damage rules before walking the complete route.
const trial=valley.sites[7];
swap();time=beatLength*.5;moveFlowers();
pos.set(trial.x,0,trial.z);slamAt(0);
check(!trial.hits,'closed flower');
time=beatLength;moveFlowers();pos.set(trial.x+trial.range+.01,0,trial.z);slamAt(0);
check(!trial.hits,'outside ring');
pos.set(trial.x,0,trial.z);slamAt(0);moveFlowers();slamAt(0);
check(trial.hits===1&&petals===0,'one hit per opening');
swap();check(trial.hits===1,'keep progress after swap');
trial.hits=0;enterValley();
const go=(k,until)=>{
 key(k,true);
 for(let i=0;i<280&&!until();i++)step();
 key(k,false);check(until(),'travel '+k);step();
};
const wait=big=>{for(let i=0;i<320&&giant!==big;i++)step();check(giant===big,'swap')};
for(const [i,out,back] of [[0,'w','s'],[2,'s','w'],[1,'d','a'],[3,'a','d']]){
 const spring=valley.sites[2*i],pad=valley.sites[2*i+1];
 wait(false);
 go(out,()=>!grounded);
 check(vy>10,'spring');
 key(out,true);for(let j=0;j<5;j++)step();jump();
 check(gliding,'glide');
 go(out,()=>!!(petals&spring.bit));
 jump();wait(true);
 check(!(petals&pad.bit),'no walking credit');
 for(let n=0;n<3&&!(petals&pad.bit);n++){
   wait(true);
   // Follow the moving target and brake near the middle of its ring.
   for(let f=0;f<210;f++){
     const gap=(pad.x-pos.x)*pad.ux+(pad.z-pos.z)*pad.uz;
     if(giant&&pad.open&&pad.left>.46&&Math.abs(gap)<.82)break;
     const dir=gap>0?out:back;
     if(Math.abs(gap)>.42)key(dir,true);
     step();key(dir,false);
   }
   check(giant&&pad.open,'found opening');
   const before=pad.hits;
   jump();jump();for(let j=0;j<10;j++)step();
   check(grounded&&pad.hits===before+1,'timed impact '+i+' '+n);
 }
 check(petals&pad.bit,'slam sequence');
 go(back,()=>dist(0,0)<.5);
}
check(petals===255&&state==='play'&&taskLeft===TINY,'all seeds');
togglePause();$('leave').click();
check(!roaming&&player.parent===scene&&state==='menu','exit');
petals=0;$('explore').click();step();
check(petals===255&&localStorage.massSwapCampaign===prior,'save');
togglePause();$('leave').click();$('start').click();step();
check(!roaming&&taskLeft<TINY&&stage===0,'campaign restored');
return true
}
"""
with sync_playwright() as p:
    browser = p.chromium.launch(executable_path=os.getenv("CHROMIUM_PATH"), args=["--disable-webgl"])
    page = browser.new_page()
    html = (game / "index.html").read_text(encoding="utf-8")
    html = re.sub(r"requestAnimationFrame\(loop\);?", "", html)
    html = html.replace("renderer.render(valley.world,camera);", "")
    html = html.replace("</script></body>", test + "</script></body>")
    page.route("**/three.module.min.js", lambda route: route.fulfill(
        path=game / "three.module.min.js", content_type="application/javascript"))
    page.route("**/test.html", lambda route: route.fulfill(body=html, content_type="text/html"))
    page.goto("http://localhost/test.html")
    assert page.evaluate("run()") is True
    print("Free roam tests passed")
    browser.close()
