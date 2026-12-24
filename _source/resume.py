# Prints resume.html to assets/Resume.pdf, and takes the picture of it that the site shows: assets/resume.webp.
# Run after changing resume.html: python3 _source/resume.py (needs a Mac with Chrome, pdftoppm and cwebp)
import os, re, subprocess, sys, tempfile
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CHROME="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
with tempfile.TemporaryDirectory() as t:
    def run(*x): subprocess.run(x,check=True,capture_output=True)
    run(CHROME,"--headless","--no-pdf-header-footer",f"--print-to-pdf={t}/cv.pdf","file://"+os.path.abspath("_source/resume.html"))
    pdf=open(t+"/cv.pdf","rb").read(); pages=len(re.findall(rb"/Type\s*/Page\b",pdf))
    if pages!=1: sys.exit(f"Nothing changed: the new resume is {pages} pages long, it should be 1")
    run("pdftoppm","-r","150","-png","-singlefile",t+"/cv.pdf",t+"/cv")
    run("cwebp","-quiet","-q","80",t+"/cv.png","-o","assets/resume.webp")
    open("assets/Resume.pdf","wb").write(pdf)
