"""Genera las 12 fichas gratis (WebP de vista previa + PDF A4 con título y pregunta) y el pack.
Originales: Descargas/kdp1-espana-de-antes.zip del ordenador de Diego (no se suben al repo, carpeta src/)."""
from PIL import Image, ImageDraw, ImageFont
import os, json, zipfile
ROOT=os.path.dirname(os.path.abspath(__file__)); SRC=os.path.join(ROOT,"src"); OUT=os.path.join(ROOT,"site","static","fichas")
F="/usr/share/fonts/truetype/google-fonts/"
SERIF=F+"ofl/gelasio/Gelasio[wght].ttf" if os.path.exists(F+"ofl/gelasio/Gelasio[wght].ttf") else "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS=F+"Poppins-Bold.ttf"; SANSM=F+"Poppins-Medium.ttf"
FICHAS=json.load(open(os.path.join(ROOT,"fichas.json"),encoding="utf-8"))
A4=(1240,1754)
def font(p,s): return ImageFont.truetype(p,s)
def centrado(d,y,txt,f,w,fill=(0,0,0)):
    # parte en líneas si no cabe
    palabras=txt.split(); lineas=[]; cur=""
    for p in palabras:
        t=(cur+" "+p).strip()
        if d.textlength(t,font=f)<=w: cur=t
        else: lineas.append(cur); cur=p
    lineas.append(cur)
    for l in lineas:
        tw=d.textlength(l,font=f); d.text(((A4[0]-tw)/2,y),l,font=f,fill=fill); y+=int(f.size*1.25)
    return y
def main():
    os.makedirs(OUT,exist_ok=True); pdfs=[]
    for i,fi in enumerate(FICHAS,1):
        descargable = i <= 6  # solo 6 PDF gratis; las otras 6 solo vista previa
        im=Image.open(os.path.join(SRC,fi["src"])).convert("RGB")
        # vista previa web
        pv=im.copy(); pv.thumbnail((600,750)); pv.save(os.path.join(OUT,fi["slug"]+".webp"),quality=82)
        # PDF A4
        pg=Image.new("RGB",A4,"white"); d=ImageDraw.Draw(pg)
        y=centrado(d,70,fi["titulo"].upper(),font(SANS,64),1100)+20
        maxw,maxh=1080,1754-y-330
        sc=min(maxw/im.width,maxh/im.height); dib=im.resize((int(im.width*sc),int(im.height*sc)),Image.LANCZOS)
        pg.paste(dib,((A4[0]-dib.width)//2,y)); y+=dib.height+40
        y=centrado(d,y,fi["pregunta"],font(SANSM,52),1100)
        d.text((60,1690),"Del libro «Colorea y recuerda: la España de antes» · Cuadernos del Recuerdo",font=font(SANSM,22),fill=(90,90,90))
        if descargable:
            p=os.path.join(OUT,fi["slug"]+".pdf"); pg.save(p,"PDF",resolution=150); pdfs.append(p)
    with zipfile.ZipFile(os.path.join(OUT,"fichas-colorear-mayores-espana-de-antes.zip"),"w",zipfile.ZIP_DEFLATED) as z:
        for p in pdfs: z.write(p,os.path.basename(p))
    print("ok",len(pdfs))
if __name__=="__main__": main()
