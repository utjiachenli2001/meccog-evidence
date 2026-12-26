"""files.py PMCID... - list and download figures/supplements of open papers from the public PMC open-access bucket"""
import sys,re,os,time,urllib.request,urllib.parse
B="https://pmc-oa-opendata.s3.amazonaws.com/"
for p in sys.argv[1:]:
    x=urllib.request.urlopen(B+"?list-type=2&max-keys=100&prefix="+p+".",timeout=20).read().decode()
    K=re.findall(r"<Key>([^<]+)</Key>.*?<Size>(\d+)</Size>",x)
    print(p,len(K),"files")
    os.makedirs("files/"+p,exist_ok=True)
    for k,s in K:
        n=k.split("/",1)[1]; get=int(s)<25e6 and re.search(r"\.(jpg|jpeg|pdf|docx|xlsx|tif|png|xml|zip|doc|txt)$",n,re.I)
        print("   ",n,s,"" if get else "skip")
        f="files/%s/%s"%(p,n)
        if get and not os.path.exists(f):
            open(f,"wb").write(urllib.request.urlopen(B+urllib.parse.quote(k),timeout=40).read()); time.sleep(0.05)
