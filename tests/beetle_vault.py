"""Exercise the real movement and beetle logic without rendering frames."""
import os
import re
from pathlib import Path
from playwright.sync_api import sync_playwright

game = Path(__file__).resolve().parents[1] / "mass-swap"
test="""
window.run=async()=>{
let clock=performance.now(),step=()=>loop(clock+=50);
const key=(k,down)=>window.dispatchEvent(new KeyboardEvent(down?'keydown':'keyup',{key:k,bubbles:true,cancelable:true}));
function check(ok,msg){if(!ok)throw Error(msg+' at '+pos.toArray()+' stage '+stage+':'+part+' time '+time+' state '+state)}
let results=[];
for(const c of [3,4,0,1,2]){
 selectChapter(c);reset();let q=patrols[0],p=pos;
 p.set(q.x,0,q.z);
 const old=score;
 if(c%2) $('jump').dispatchEvent(new PointerEvent('pointerdown',{button:0,pointerType:'touch'}));
 else {key(' ',true);key(' ',false)}
 for(let j=0;j<23;j++)step();
 check(shieldReady&&q.claimed&&grounded&&loss===0,'clean vault');
 check($('formLabel').textContent.includes('SHIELD')&&old===score,'hud');
 swap();check(shieldReady,'giant carry');swap();
 function collide(){
  patrolTick(0);p.copy(q.root.position);
  const before=taskLeft;patrolTick(.01);return before-taskLeft
 }
 const penalty=number(c)<3?2:3;
 check(collide()===0&&secondsSaved===penalty&&!shieldReady&&loss===0,'block');
 renderStats(false);check($('runStats').textContent.includes('saved '+penalty+'s'),'results');
 grace=0;q.sleep=0;time=0;p.set(q.x,0,q.z);jump();
 for(let j=0;j<23;j++)step();
 check(!shieldReady,'no farming');
 check(collide()===penalty&&loss===penalty,'damage after shield');
 reset();check(!shieldReady&&!q.claimed&&secondsSaved===0,'retry');
 p.set(q.x,0,q.z+1.2);jump();for(let j=0;j<23;j++)step();check(!shieldReady,'near miss');
 reset();p.set(q.x,0,q.z);jump();for(let j=0;j<10;j++)step();check(vaulted===q,'above');
 swap();for(let j=0;j<16;j++)step();check(!shieldReady,'swap in air');
 results.push(c);
}
return results
}
"""
with sync_playwright() as p:
    browser = p.chromium.launch(executable_path=os.getenv("CHROMIUM_PATH"), args=["--disable-webgl"])
    page = browser.new_page()
    html = (game / "index.html").read_text(encoding="utf-8")
    html = re.sub(r"requestAnimationFrame\(loop\);?", "", html)
    html = html.replace("renderer.render(scene, camera);", "")
    html = html.replace("</script></body>", test + "</script></body>")
    page.route("**/three.module.min.js", lambda route: route.fulfill(
        path=game / "three.module.min.js", content_type="application/javascript"))
    page.route("**/test.html", lambda route: route.fulfill(body=html, content_type="text/html"))
    page.goto("http://localhost/test.html")
    assert page.evaluate("run()") == [3, 4, 0, 1, 2]
    print("Beetle vault tests passed in all five chapters")
    browser.close()
