"""Check network isolation with simulated IP responses. No requests leave the browser."""
import os
from pathlib import Path
from playwright.sync_api import sync_playwright

game = Path(__file__).resolve().parents[1] / "mass-swap"
origin = "https://kdalwala1.github.io/mass-swap/mass-swap/"
html = (game / "index.html").read_text(encoding="utf-8")
html = html.replace("requestAnimationFrame(loop);", "").replace("</script></body>", """
window.probe=()=>[chapter,records[3],wingMask,Number(readSave('massSwapBloom1')),state];
window.award=()=>{reset();score=21;wingStep=2;finish();writeSave('massSwapBloom1','6')};
</script></body>""")
with sync_playwright() as p:
    browser = p.chromium.launch(executable_path=os.getenv('CHROMIUM_PATH'),args=['--disable-webgl'])
    page = browser.new_page(has_touch=True, is_mobile=True, viewport={'width':390,'height':790})
    calls=[]
    def serve(route):
        req=route.request
        if req.url==origin:
            route.fulfill(body=html,content_type="text/html")
        elif req.url==origin+"three.module.min.js":
            route.fulfill(path=game/"three.module.min.js",content_type="application/javascript")
        elif req.url=="https://api64.ipify.org/?format=json":
            assert not req.headers.get('referer') and not req.headers.get('cookie')
            calls.append(address)
            if address is None:
                route.abort()
            else:
                route.fulfill(json={"ip":address},headers={"Access-Control-Allow-Origin":"*"})
        else:
            route.abort()
    page.route("**/*",serve)
    page.add_init_script("""if(!localStorage.seeded){
      localStorage.seeded='yes';localStorage.massSwapCampaign='[0,0,0,27,0]';
      localStorage.massSwapWings1='8';localStorage.massSwapBloom1='65';
    }""")
    def open_profile(ip, expected):
        global address
        address=ip
        count=len(calls)
        page.goto(origin,timeout=90000)
        page.wait_for_function('!!window.probe',timeout=90000)
        result=page.evaluate('probe()')
        print(result,flush=True)
        assert result==expected+['menu'] and len(calls)==count+1
        assert not page.evaluate('document.querySelector("#menu").inert')
    open_profile("192.0.2.1",[4,27,8,65])
    for w,h in [(320,568),(844,390),(1280,720),(390,790)]:
        page.set_viewport_size(dict(width=w,height=h))
        assert page.evaluate("""()=>{
          const [a,b]=['start','restartGame'].map(id=>document.getElementById(id).getBoundingClientRect());
          return a.right<=b.left&&b.right<=innerWidth&&a.width>95&&b.width>55
        }""")
    page.locator("#restartGame").tap()
    assert page.evaluate("probe()")==[3,27,8,65,'play']
    open_profile("2001:db8::2",[3,0,0,0])
    page.evaluate("award()")
    open_profile("192.0.2.1",[4,27,8,65])
    open_profile(None,[3,0,0,0])
    page.evaluate("award()")
    open_profile("2001:0db8:0:0:0:0:0:2",[4,21,8,6])
    assert page.evaluate("""!JSON.stringify(localStorage).includes('192.0.2.1')&&!JSON.stringify(localStorage).includes('2001:')""")
    print("Profiles, failure recovery and main menu restart passed")
    browser.close()
