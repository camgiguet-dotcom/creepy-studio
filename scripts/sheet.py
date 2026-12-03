from PIL import Image;import glob,sys
F=sorted(glob.glob('out/st/*.jpg'));n=11
for k in range(0,len(F),44):
    P=F[k:k+44];c=Image.new('RGB',(n*180,-(-len(P)//n)*320))
    for i,f in enumerate(P):c.paste(Image.open(f).resize((180,320)),(i%n*180,i//n*320))
    c.save(f'out/sheet{k//44}.jpg',quality=90)
