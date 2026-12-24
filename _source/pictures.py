# Takes the pictures that show the site itself (assets/share/ and assets/portfolio.webp) and prints assets/Resume.pdf.
# Run after changing the text at the top of a page, or resume.html: python3 _source/pictures.py (needs a Mac with Chrome, and cwebp)
import os, re, subprocess, sys
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CHROME="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
# The top of each page, without buttons, sized for a 1200 x 630 preview.
SHARE="""<style>.bar,.up,.acts,.chapter .words p:last-child{display:none!important}
.open,.chapter{height:630px!important;min-height:0!important}.scene{animation:none!important}
.open{padding-bottom:52px!important}.open h1{font-size:104px!important}.open p{font-size:25px!important;max-width:36em!important}.me{top:-10px!important;height:92%!important}
.chapter{padding-bottom:64px!important}.chapter h1{font-size:88px!important}.chapter .meta{font-size:28px!important}
.flat .chapter{padding:0 64px!important}.flat h1{font-size:68px!important}.flat .chapter .words{width:400px!important}
.box{top:64px!important;bottom:64px!important;right:64px!important;width:640px!important}
.ward .phones{top:60px!important;right:64px!important}.chapter .phones img{width:250px!important}</style>"""
def shot(page,css,size,scale):
    html=open(page).read().replace(' loading="lazy"','').replace("</head>",css+"</head>")
    open("_shot.html","w").write(html)
    try: subprocess.run([CHROME,"--headless","--hide-scrollbars",f"--window-size={size}",f"--force-device-scale-factor={scale}","--virtual-time-budget=3000","--screenshot=_shot.png","file://"+os.path.abspath("_shot.html")],check=True,capture_output=True)
    finally: os.remove("_shot.html")
shot("index.html","","1280,820",1.25)
subprocess.run(["cwebp","-quiet","-q","82","_shot.png","-o","assets/portfolio.webp"],check=True)
for page in sorted(os.listdir(".")):
    if page.endswith(".html") and "assets/share/" in open(page).read():
        shot(page,SHARE,"1200,630",1)
        subprocess.run(["sips","-s","format","jpeg","-s","formatOptions","84","_shot.png","--out","assets/share/"+page[:-5]+".jpg"],check=True,capture_output=True)
os.remove("_shot.png")
subprocess.run([CHROME,"--headless","--no-pdf-header-footer","--print-to-pdf=assets/Resume.pdf","file://"+os.path.abspath("_source/resume.html")],check=True,capture_output=True)
pages=len(re.findall(rb"/Type\s*/Page\b",open("assets/Resume.pdf","rb").read()))
if pages!=1: sys.exit(f"The resume is {pages} pages long, it should be 1")
