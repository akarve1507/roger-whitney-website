"""Course PDFs, made lighter and joined course by course, so a lecture opens inside our site."""
import fitz,json,os,sys,collections
from multiprocessing import Pool
from urllib.parse import unquote
fitz.TOOLS.mupdf_display_errors(False)
SRC='/home/claude/roger-whitney-website/data/original-site/';W='/tmp/lite/';OUT='/tmp/cpdf/'
js=open('/home/claude/one/data.js').read();D=json.loads(js[js.index('window.DOCS=')+12:].strip().rstrip(';'))
P=[(n,d) for n,d in enumerate(D) if d[2]>=0 and d[4]=='p' and d[3]!=4]
def lite(a):
    n,d=a;o=W+str(n)+'.pdf'
    if os.path.exists(o):return None
    f=SRC+d[0];f=f if os.path.exists(f) else SRC+unquote(d[0])
    try:
        x=fitz.open(f)
        if x.needs_pass:x.authenticate('')
        try:x.rewrite_images(dpi_threshold=170,dpi_target=130,quality=72)
        except Exception as e:pass
        x.scrub(metadata=True,xml_metadata=True,attached_files=True,embedded_files=True,javascript=True,hidden_text=False,redactions=False,remove_links=False,reset_fields=False,reset_responses=False,thumbnails=True,clean_pages=False)
        x.save(o+'.t',garbage=3,deflate=True);x.close()
        if os.path.getsize(o+'.t')>os.path.getsize(f):
            y=fitz.open(f);y.set_metadata({});y.save(o+'.t2',garbage=2,deflate=True);y.close()
            if os.path.getsize(o+'.t2')<os.path.getsize(o+'.t'):os.replace(o+'.t2',o+'.t')
            else:os.remove(o+'.t2')
        os.replace(o+'.t',o);return None
    except Exception as e:return (d[0],str(e)[:90])
def join(c):
    L=[(n,d) for n,d in P if d[2]==c];out=[];i=0;part=0
    while i<len(L):
        part+=1;x=fitz.open();sz=0;rows=[]
        while i<len(L) and (sz<15e6 or not rows):
            n,d=L[i];s=os.path.getsize(W+str(n)+'.pdf')
            if rows and sz+s>19e6:break
            y=fitz.open(W+str(n)+'.pdf');rows.append((d[0],part,x.page_count,y.page_count));x.insert_pdf(y,links=False,annots=True);sz+=s;i+=1;y.close()
        o=f'{OUT}{c}-{part}.pdf';x.save(o,garbage=4,deflate=True,use_objstms=1);out+=rows
    return c,out
if __name__=='__main__':
    os.makedirs(W,exist_ok=True);os.makedirs(OUT,exist_ok=True)
    with Pool(2) as p:
        bad=[b for b in p.imap_unordered(lite,P,8) if b];print('light',len(P),'bad',bad,flush=True)
        r=dict(p.imap_unordered(join,sorted({d[2] for n,d in P})))
    json.dump({q:[a,b,c] for k in r for q,a,b,c in r[k]},open('/tmp/pdfmap.json','w'))
    s=[os.path.getsize(OUT+f) for f in os.listdir(OUT)];print('bundles',len(s),'MB',sum(s)/1e6,'largest',max(s)/1e6,flush=True)
