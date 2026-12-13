import subprocess,sys,re
f=sys.argv[1];d=float(sys.argv[2]) if len(sys.argv)>2 else .45
out=subprocess.run(['ffmpeg','-hide_banner','-i',f,'-af',f'silencedetect=noise=-38dB:d={d}','-f','null','-'],capture_output=True,text=True).stderr
dur=float(re.search(r'Duration: (\d+):(\d+):([\d.]+)',out).group(3))+60*int(re.search(r'Duration: (\d+):(\d+)',out).group(2))
st=[float(x) for x in re.findall(r'silence_start: ([\d.]+)',out)];en=[float(x) for x in re.findall(r'silence_end: ([\d.]+)',out)]
a=[0.0]+en;b=st+[dur]
segs=[(x,y) for x,y in zip(a,b) if y-x>0.05]
for i,(x,y) in enumerate(segs):print(i,round(x,2),round(y,2),round(y-x,2))
