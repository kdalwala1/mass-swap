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
 go(out,()=>dist(pad.x,pad.z)<1.1);
 check(!(petals&pad.bit),'no walking credit');
 jump();jump();for(let j=0;j<12;j++)step();
 check((petals&pad.bit)&&grounded,'slam');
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
