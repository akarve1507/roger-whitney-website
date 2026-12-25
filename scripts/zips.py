"""Files a visitor's browser would refuse are put in a zip, and two files that were never zips get their true names"""
import json,zipfile,os,shutil
O='/home/claude/one/';p=O+'files/list.json';l=json.load(open(p));gone=[];new=[]
for i in l:
    if i[4]!='zip' or len(i)<8: continue
    f=O+i[5];ext=i[7].rsplit('.',1)[-1].lower()
    if ext in('jar','gz','doc'):
        n='files/z/'+os.path.basename(i[5]).split('.')[0]+'-w.zip'
        with zipfile.ZipFile(O+n,'w',zipfile.ZIP_STORED if ext!='doc' else zipfile.ZIP_DEFLATED) as z: z.write(f,i[7])
        gone.append(i[5]);new.append(n);i[5]=n;i[6]=os.path.getsize(O+n);i[7]=i[7]+'.zip'
    elif i[5] in('files/z/43.zip','files/z/44.zip') and i[7].endswith('.zip'):
        n=i[5].replace('.zip','.txt');shutil.copy(f,O+n);gone.append(i[5]);new.append(n);i[5]=n;i[7]=i[7][:-4]+'.txt'
if new: json.dump(l,open(p,'w'),ensure_ascii=False,separators=(',',':'));json.dump({'gone':gone,'new':new},open('/tmp/zips.json','w'))
print(gone,new)
