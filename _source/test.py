# Uses every page in every language like a visitor would. It builds the pages first: python3 _source/test.py (needs a Mac with Chrome and pdftotext)
import glob, http.server, json, os, queue, re, subprocess, sys, tempfile, threading
from html import unescape
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
if subprocess.run([sys.executable,"_source/build.py"]).returncode: sys.exit(1)
words=lambda t:sorted(re.findall(r"\w+",t))
if words(unescape(re.sub("<[^>]*>"," ",open("_source/resume.html").read().split("<body>")[1])))!=words(subprocess.run(["pdftotext","assets/Resume.pdf","-"],capture_output=True,text=True,check=True).stdout): sys.exit("The PDF differs from resume.html: run python3 _source/resume.py")
CHROME="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
ALL='''ok(getComputedStyle(document.documentElement).scrollBehavior=="auto","arriving at a section scrolls instead of jumping");
document.body.style.overflowWrap="normal";const off=()=>[...document.querySelectorAll(".bar,main,footer")].every(e=>e.inert)&&getComputedStyle(document.documentElement).overflow=="hidden";
const touch=$("#touch"),cv=$("#cv"),lang=$("#lang"),bar=$(".bar").getBoundingClientRect(),title=$("h1").getBoundingClientRect(),first=($(".up")||$("h1")).getBoundingClientRect();
ok(first.top>=bar.bottom&&title.bottom<=innerHeight,"the title is not on the first screen");
ok(!wide(document.documentElement),"the page scrolls sideways");
for(const e of document.querySelectorAll(".tile h3,.tile .go"))ok(e.getBoundingClientRect().right<=e.closest(".tile").getBoundingClientRect().right,"a card cuts off: "+e.textContent.trim());
for(const e of document.querySelectorAll(".bar,.bar .btn,.bar nav,h1,h2,h3,.btn"))ok(!e.checkVisibility()||!wide(e),"text does not fit: "+(e.className||e.tagName)+" "+e.textContent.trim().slice(0,30));
const parts=[...document.querySelectorAll(".who,.bar nav a,.end .btn")].map(e=>e.getBoundingClientRect()).filter(r=>r.width);
ok(!parts.some((a,i)=>parts.some((b,j)=>i<j&&a.left<b.right-1&&b.left<a.right-1&&a.top<b.bottom-1&&b.top<a.bottom-1)),"the top bar overlaps itself");
press($("[popovertarget=touch]:not(.shut)"));await wait(500);
ok(touch.matches(":popover-open")&&[...touch.querySelectorAll("a")].filter(a=>a.checkVisibility()).length==2,"Get in touch does not show email and LinkedIn");
ok(off()&&touch.autofocus,"the page behind the contact window still works");
press($("#touch .shut"));await wait(300);ok(!touch.matches(":popover-open"),"the contact window does not close");ok(!$("main").inert,"the page stays off after a window closes");
for(const b of document.querySelectorAll("[data-cv]")){press(b);await wait(500);const s=$(".sheet"),text=s.shadowRoot.querySelector(".page");
ok(cv.matches(":popover-open")&&text.innerText.includes("Work Experience")&&text.offsetHeight>500&&!wide(s),"the resume does not show");ok(off()&&s.autofocus,"the page behind the resume window still works");
const r=cv.getBoundingClientRect(),d=$("#cv [download]").getBoundingClientRect();
ok(r.top>=0&&r.bottom<=innerHeight&&r.right<=innerWidth&&d.height&&d.bottom<=r.bottom&&s.clientHeight>60,"the resume window does not fit");
ok(r.width>=Math.min(900,innerWidth-32),"the resume is not at its big size");
press($("#cv .shut"));await wait(200);ok(!cv.matches(":popover-open"),"the resume window does not close")}
press($("[popovertarget=lang]"));await wait(400);const all=[...lang.querySelectorAll("a")].filter(a=>a.checkVisibility());
ok(all.length==4&&all.every(a=>a.getBoundingClientRect().right<=innerWidth),"the language menu does not show");
for(const a of all){const t=await(await fetch(a.href)).text();ok(t.includes(`<html lang="${a.lang}">`)&&(document.title.includes("not found")||a.pathname.split("/").pop()==PAGE.replace("index.html","")),"wrong page for "+a.lang)}
const v=$("video");if(v){const hear=$(".talk .btn"),pause=$(".talk .shut");ok(v.muted&&v.loop&&!v.controls,"the video is not silent at first");press(hear);
ok(!v.muted&&v.loop&&!v.controls&&!hear.checkVisibility()&&pause.checkVisibility(),"Hear her does not turn on the sound in place");touch.showPopover();await wait(100);ok(v.muted&&hear.checkVisibility(),"the sound goes on behind a window");touch.hidePopover();
press(hear);Object.defineProperty(document,"hidden",{value:true,configurable:true});document.dispatchEvent(new Event("visibilitychange"));ok(v.muted&&v.paused,"the sound goes on in another tab");delete document.hidden}
ok([...document.querySelectorAll("main *")].every(e=>getComputedStyle(e).viewTransitionName=="none"),"a picture can leave its card while the page changes");
ok(![...document.querySelectorAll('[href$=".pdf"]')].some(a=>!a.download),"a link leaves the site for the PDF");'''
HOME='''for(const s of document.querySelectorAll("summary")){const d=s.parentNode;
press(s);await wait(800);ok(d.open&&s.nextElementSibling.offsetHeight>50,s.id+" does not open");
press(s);await wait(500);ok(!d.open,s.id+" does not close")}
$("#experience").scrollIntoView({behavior:"instant"});press($("#matsuko"));await wait(250);press($('.bar a[href="#about"]'));await wait(2500);
ok(Math.abs($("#about").getBoundingClientRect().top)<300,"the menu does not work while a dropdown opens");
ok($(".bar [aria-current]")?.hash=="#about","the bar does not mark the section");
press($("[popovertarget=lang]"));const fr=$("#lang a[lang=fr]");fr.addEventListener("click",e=>e.preventDefault(),{once:true});fr.click();
ok(fr.hash=="#about"&&!lang.matches(":popover-open"),"another language does not open at the same section");
press($(".name"));await wait(1200);const fa=$(".name img");ok($(".name").getAttribute("aria-pressed")=="true"&&fa.naturalWidth&&getComputedStyle(fa).clipPath=="inset(0px)","the name does not turn into Persian");
location.hash="#dell";await wait(300);ok($("#dell").parentNode.open,"a link to a job does not open it");'''
OLD='ok(![...document.querySelectorAll(".pop,[popovertarget]")].some(e=>e.checkVisibility()),"the windows show in browsers without popover");ok($("[data-cv]").getAttribute("href").endsWith("Resume.pdf"),"no way to the resume");'
visits,sizes={},{}
def visit(page,name,steps,size,html):
    path=f"/{os.path.dirname(page)}/{len(visits)}.test".replace("//","/"); sizes[path]=size
    visits[path]=(f"{page}, {name}",html.replace("</body>",'''<script>addEventListener("load",async()=>{
const bad=[],$=s=>document.querySelector(s),wait=ms=>new Promise(r=>setTimeout(r,ms)),ok=(good,what)=>good||bad.push(what),wide=e=>e.scrollWidth>e.clientWidth+1&&e.clientWidth;
const press=e=>{e.dispatchEvent(new PointerEvent("pointerdown",{bubbles:true}));e.click()},PAGE="'''+os.path.basename(page)+'''";
try{await wait(200);'''+steps+'''}catch(e){bad.push(String(e))}
parent.postMessage([location.pathname,bad.join("; ")])})</script></body>'''))
for page in glob.glob("*.html")+glob.glob("??/*.html"):
    html=open(page).read()
    if 'id="touch"' not in html: continue # only forwards to the home page
    visit(page,"laptop",ALL+(HOME if page.endswith("index.html") else ""),[1280,800],html)
    visit(page,"phone",ALL,[390,844],html)
    visit(page,"small phone",ALL,[320,568],html)
    visit(page,"phone with larger text",ALL,[390,844],html.replace("<html ","<html style=font-size:130% "))
    visit(page,"phone sideways",ALL,[844,390],html)
    visit(page,"small phone sideways",ALL,[667,331],html)
    if "/" not in page: visit(page,"old browser",OLD,[1280,800],html.replace(" popover "," ").replace("</head>","<style>"+open("style.css").read().replace("selector(:popover-open)","selector(:unknown)").replace("url(assets","url(/assets")+"</style></head>"))
# One browser window opens the pages in frames, a few at a time.
RUN='''<script>const todo=Object.entries(%s),done={};let left=todo.length;
const next=()=>{const t=todo.shift();if(!t)return;const f=document.createElement("iframe");f.style="border:0;position:absolute;left:0;top:0;width:"+t[1][0]+"px;height:"+t[1][1]+"px";f.src=t[0];document.body.append(f);
const stop=setTimeout(()=>end("the test did not finish"),25000),end=r=>{clearTimeout(stop);removeEventListener("message",hear);done[t[0]]=r;f.remove();--left?next():fetch("/done",{method:"POST",body:JSON.stringify(done)})},hear=e=>e.data[0]==t[0]&&end(e.data[1]);addEventListener("message",hear)};
onload=()=>{for(let i=0;i<14;i++)next()}</script><body>'''%json.dumps(sizes)
results=queue.Queue()
class Server(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*x): pass
    def do_GET(self):
        page=RUN if self.path=="/run" else visits.get(self.path,(0,0))[1]
        if not page: return super().do_GET()
        self.send_response(200); self.send_header("Content-Type","text/html; charset=utf-8"); self.end_headers(); self.wfile.write(page.encode())
    def do_POST(self):
        results.put(json.loads(self.rfile.read(int(self.headers["Content-Length"])))); self.send_response(204); self.end_headers()
http.server.ThreadingHTTPServer.request_queue_size=256 # Chrome asks for many files at once
server=http.server.ThreadingHTTPServer(("127.0.0.1",0),Server)
server.handle_error=lambda *x: None # Chrome drops a picture when its page closes; a page that fails is reported below
threading.Thread(target=server.serve_forever,daemon=True).start()
with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as profile:
    chrome=subprocess.Popen([CHROME,"--headless","--remote-debugging-port=0","--user-data-dir="+profile,"--window-size=1400,1000",f"http://127.0.0.1:{server.server_port}/run"],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
    try: done=results.get(timeout=240)
    except queue.Empty: sys.exit("Chrome did not finish")
    finally: chrome.terminate(); chrome.wait()
failed=[f"{visits[p][0]}: {r}" for p,r in done.items() if r]
if failed: sys.exit("\n".join(sorted(failed))+f"\n{len(failed)} of {len(visits)} visits failed")
print(f"All {len(visits)} visits work")
