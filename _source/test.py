# Uses the pages like a visitor would. Run after build.py: python3 _source/test.py (needs a Mac with Chrome)
import concurrent.futures, glob, http.server, os, queue, subprocess, sys, tempfile, threading
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CHROME="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
CONTACT='''const touch=$("#touch");press($("[popovertarget]:not(.shut)"));await wait(500);
ok(touch.matches(":popover-open")&&[...touch.querySelectorAll("a")].filter(a=>a.checkVisibility()).length==2,"Get in touch does not show email and LinkedIn");
press($(".shut"));await wait(300);ok(!touch.matches(":popover-open"),"the contact window does not close");
const wide=()=>document.documentElement.scrollWidth>innerWidth;for(let i=0;i<20&&wide();i++)await wait(100); // the window may still be settling
ok(!wide(),"the page scrolls sideways");'''
HOME='''for(const s of document.querySelectorAll("summary")){const d=s.parentNode;
press(s);await wait(800);ok(d.open&&s.nextElementSibling.offsetHeight>50,s.id+" does not open");
press(s);await wait(500);ok(!d.open,s.id+" does not close")}
$("#experience").scrollIntoView({behavior:"instant"});press($("#matsuko"));await wait(250);press($('.bar a[href="#about"]'));await wait(2500);
ok(Math.abs($("#about").getBoundingClientRect().top)<300,"the menu does not work while a dropdown opens");'''
OLD='ok(![...document.querySelectorAll("#touch,[popovertarget]")].some(e=>e.checkVisibility()),"the contact window shows in browsers without popover");'
visits,results={},{}
for page in glob.glob("*.html"):
    html=open(page).read()
    if 'id="touch"' not in html: continue # only forwards to the home page
    old=html.replace(" popover "," ").replace("</head>","<style>"+open("style.css").read().replace("selector(:popover-open)","selector(:unknown)").replace("url(assets","url(/assets")+"</style></head>")
    for name,steps,size,source in [("laptop",(HOME if page=="index.html" else "")+CONTACT,"1280,800",html),("phone",CONTACT,"500,844",html),("old browser",OLD,"1280,800",old)]:
        path=f"/{len(visits)}.test"; results[path]=queue.Queue()
        visits[path]=(f"{page}, {name}",size,source.replace("</body>",'''<script>addEventListener("load",async()=>{
const bad=[],$=s=>document.querySelector(s),wait=ms=>new Promise(r=>setTimeout(r,ms)),ok=(good,what)=>good||bad.push(what);
const press=e=>{e.dispatchEvent(new PointerEvent("pointerdown",{bubbles:true}));e.click()};
try{'''+steps+'''}catch(e){bad.push(String(e))}
fetch(location.pathname,{method:"POST",body:bad.join("; ")})})</script></body>'''))
class Server(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*x): pass
    def do_GET(self):
        if self.path not in visits: return super().do_GET()
        self.send_response(200); self.send_header("Content-Type","text/html"); self.end_headers(); self.wfile.write(visits[self.path][2].encode())
    def do_POST(self):
        results[self.path].put(self.rfile.read(int(self.headers["Content-Length"])).decode()); self.send_response(204); self.end_headers()
server=http.server.ThreadingHTTPServer(("127.0.0.1",0),Server)
server.handle_error=lambda *x: None # Chrome closes while a picture is still loading; a page that fails is reported below
threading.Thread(target=server.serve_forever,daemon=True).start()
def visit(path):
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as profile:
        chrome=subprocess.Popen([CHROME,"--headless","--remote-debugging-port=0","--user-data-dir="+profile,"--window-size="+visits[path][1],f"http://127.0.0.1:{server.server_port}{path}"],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
        try: return path,results[path].get(timeout=45)
        except queue.Empty: return path,"the test did not finish"
        finally: chrome.terminate(); chrome.wait()
with concurrent.futures.ThreadPoolExecutor(4) as pool: failed=[f"{visits[p][0]}: {r}" for p,r in pool.map(visit,visits) if r]
if failed: sys.exit("\n".join(failed))
print(f"All {len(visits)} visits work")
