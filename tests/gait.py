"""Exercise the real walk cycle logic without rendering frames."""
import os
import re
from pathlib import Path
from playwright.sync_api import sync_playwright

game = Path(__file__).resolve().parents[1] / "mass-swap"
test="""
window.run=async()=>{
function check(ok,msg){if(!ok)throw Error(msg+' at '+pos.toArray()+' stage '+stage+':'+part+' time '+time+' state '+state)}
selectChapter(3);
const h=model.userData;
for(const big of [false,true]){
 let ref;
 for(const fps of [20,60,120]){
  reset();if(big)swap();
  visualScale=big?6.5:.2;
  const dt=1/fps, speed=big?4.1:4.9;
  heroFrame(0,dt,false);
  let strikes=0;
  for(let f=1;f<=fps*2;f++){
    pos.x+=speed*dt;
    const foot=h.foot;
    heroFrame(f*1000/fps,dt,true);
    if(foot!==h.foot)strikes++;
    for(const boot of feet){
      const bottom=boot.position.y-.17*Math.cos(boot.rotation.x)-.206*Math.abs(Math.sin(boot.rotation.x));
      check(bottom>=-1e-5,'sole underground');
    }
    check(h.legs.every(l=>l.scale.y>.1&&Number.isFinite(l.quaternion.x)),'leg rig');
  }
  check(strikes===(big?4:11),'strike count '+strikes);
  if(ref)check(Math.abs(h.stride-ref)<1e-5,'frame rate changes gait');
  ref=h.stride;
  for(let j=0;j<fps;j++)heroFrame(0,dt,true);
  check(h.run<.001&&h.stride===ref,'wall slide in place');
  jump();heroFrame(0,dt,true);
  check(h.stride===ref&&feet.every(f=>f.position.y>.18),'airborne');
 }
}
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
    print("Walk cycle tests passed")
    browser.close()
