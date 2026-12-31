"""Exercise the real movement and trick logic without rendering frames."""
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
selectChapter(3);
check($('brief').textContent.includes('paperclip')&&$('brief').textContent.includes('mug'),'instructions');
reset();
function frames(n){for(let i=0;i<n;i++)step()}
function press(){key(' ',true);key(' ',false)}
function tap(){$('jump').dispatchEvent(new PointerEvent('pointerdown',{button:0,pointerType:'touch'}))}
// Quick second presses must obey the same time and clearance limits as later ones.
for(const hit of [tap,press]){
  for(const big of [false,true]){
    reset();if(big)swap();
    hit();hit();frames(2);
    check(!gliding&&!slamming,'no early trick');
    frames(1);
    check(big?slamming:gliding,'fast double press');
    if(big){frames(5);check(grounded&&smashCount===0,'slam lands once')}
    else{hit();frames(1);check(!gliding,'drop stays closed')}
  }
}
for(const hz of [20,30,60,120]){
  reset();press();press();
  while(time<.12){
    check(!gliding,'premature glide at '+hz);
    loop(last+1000/hz);
  }
  check(gliding,'missing glide at '+hz);
}
reset();
solids.push({x:pos.x,z:pos.z,hx:1,hz:1,lo:bodyHeight()+.3,hi:bodyHeight()+.5});
press();press();frames(3);
check(!gliding&&!pendingTrick,'low ceiling cancels trick');
solids.pop();
reset();tap();tap();phaseLeft=.01;frames(4);
check(giant&&!slamming&&!gliding,'no trick across swap');
reset();press();press();togglePause();togglePause();frames(4);
check(!gliding,'pause cancels pending trick');
reset();press();press();reset();press();frames(4);
check(!gliding,'retry cancels pending trick');
reset();press();vertical(0);check(!grounded,'zero frame');frames(4);check(canTrick(),'can glide');press();frames(16);
check(gliding&&canopy.visible&&pos.y>0&&vy>=-2.36,'glide');
tap();frames(20);check(!gliding&&grounded&&!canopy.visible,'drop');
reset();tap();frames(4);tap();phaseLeft=.01;step();
check(giant&&!gliding&&!canopy.visible,'swap stops glide');
reset();swap();tap();frames(5);tap();check(slamming&&vy<0,'slam');
frames(6);check(!slamming&&grounded&&shock.visible&&slamHits===1,'wave');
frames(12);check(!shock.visible&&patrols[0].sleep>time+8,'stun duration');
reset();stage=3;swap();pos.set(12,0,5.25);press();frames(4);press();frames(6);
check(smashCount===1,'one strike per slam');
reset();
function star(i){pos.set(stars[i].x,0,stars[i].z);starTick(.05)}
star(0);time+=5;star(1);
check(score===2&&magnetUntil===10,'magnet activation');
pos.set(0,0,-5);
for(let j=0;j<6;j++)starTick(.05);
check(stars[4].taken&&score===3,'magnet attraction');
time=11;starTick(.05);check($('bonus').hidden,'expired');
reset();star(0);time=7;star(1);check(magnetUntil===0,'late combo');
function travel(hz,big){
 reset();if(big)swap();
 for(let i=0;i<hz/2;i++)walkPhysics(1/hz,1,0);
 const before=pos.x;
 for(let i=0;i<hz/2;i++)walkPhysics(1/hz,0,0);
 check(velocity.length()<.001,'braking');
 return [before,pos.x-before]
}
const tiny=travel(60,false),big=travel(60,true);
check(big[1]>tiny[1]&&tiny[1]>0,'inertia');
for(const fps of [30,120])check(Math.abs(travel(fps,true)[0]-big[0])<.001,'fps');
reset();pos.set(-16.9,0,0);walkPhysics(.05,-1,1);
check(pos.x>=-17+bodyRadius()&&pos.z>0,'wall slide');
let q=shards[0];q.life=1;q.spin=4;q.o.position.set(-13,.1,0);q.v.set(2,-5,0);
debrisStep(q,.02);check(q.v.y>0&&q.v.y<5&&q.o.position.y>=.06,'bounce');
reset();stage=2;bridgeReady=true;pos.set(5.12,1.65,2);grounded=false;
tickGate(4.9,1.65,2);check(wingStep===0,'ordinary jump');
gliding=true;pos.z=3.04;tickGate(4.9,1.65,3.04);check(wingStep===0,'outside hoop');
pos.z=2;tickGate(4.9,1.65,2);check(wingStep===1&&!wingGate.visible,'through hoop');
swap();stage=3;pos.set(12,0,5.25);slamAt(0);
check(wingStep===2&&wingMask===0,'pending badge');
reset();check(wingStep===0&&wingMask===0,'retry clears pending badge');
return true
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
    assert page.evaluate("run()") is True
    print("Movement, tricks and combo tests passed")
    browser.close()
