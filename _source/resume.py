# Prints resume.html to assets/Resume.pdf.
# Run after changing resume.html: python3 _source/resume.py (needs a Mac with Chrome). Then run build.py, for the resume window.
import os, re, subprocess, sys, tempfile
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CHROME="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
with tempfile.TemporaryDirectory() as t:
    subprocess.run([CHROME,"--headless","--no-pdf-header-footer",f"--print-to-pdf={t}/cv.pdf","file://"+os.path.abspath("_source/resume.html")],check=True,capture_output=True)
    pdf=open(t+"/cv.pdf","rb").read(); pages=len(re.findall(rb"/Type\s*/Page\b",pdf))
    if pages!=1: sys.exit(f"Nothing changed: the new resume is {pages} pages long, it should be 1")
    open("assets/Resume.pdf","wb").write(pdf)
