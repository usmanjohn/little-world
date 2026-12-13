"""Cut a master recording into Bobo's voice clips and write ../../voices-<lang>.js.
Usage: python3 build.py <lang>. Segment groups per language are listed in GROUPS (index ranges
from segs.py output); EXTRA maps a key to a separately recorded file."""
import subprocess,sys,re,json,base64,os
KEYS="hello peekaboo comeplay up down whee red orange yellow green blue purple pink moo baa quack meow iseeyou tickles yummy numnum more full hi loveyou friend heehee clean knock night hop carrot alldone queen hooray wow ooh boo found again boom goodjob".split()
def segs(f):
    out=subprocess.run(['ffmpeg','-hide_banner','-i',f,'-af','silencedetect=noise=-38dB:d=0.45','-f','null','-'],capture_output=True,text=True).stderr
    h,m,s=re.search(r'Duration: (\d+):(\d+):([\d.]+)',out).groups();dur=int(h)*3600+int(m)*60+float(s)
    st=[float(x) for x in re.findall(r'silence_start: ([\d.]+)',out)];en=[float(x) for x in re.findall(r'silence_end: ([\d.]+)',out)]
    return [(x,y) for x,y in zip([0.0]+en,st+[dur]) if y-x>0.05]
std=[[i] for i in range(29)]+[[29,30]]+[[i] for i in range(31,43)]   # en/ru: night is split in two
GROUPS={'en':std,'ru':std,
 'uz':[[0],[1],[2,3]]+[[i] for i in range(4,27)]+[[28,29],[30,31]]+[[i] for i in range(32,44)]}
EXTRA={'uz':{'heehee':'uz-heehee.mp3','clean':'uz-clean.mp3'}}
lang=sys.argv[1];S=segs(f'master-{lang}.mp3');G=GROUPS[lang];ex=EXTRA.get(lang,{})
order=[k for k in KEYS if k not in ex];assert len(order)==len(G),(len(order),len(G))
os.makedirs('/private/tmp/claude-501/s/149257039708/scratchpad/lwclips',exist_ok=True);out={}
enc=['-ac','1','-ar','22050','-b:a','48k']
for k,g in zip(order,G):
    a=max(0,S[g[0]][0]-.08);b=S[g[-1]][1]+.12;f=f'/private/tmp/claude-501/s/149257039708/scratchpad/lwclips/{lang}-{k}.mp3'
    subprocess.run(['ffmpeg','-y','-loglevel','error','-ss',str(a),'-to',str(b),'-i',f'master-{lang}.mp3','-af',f'afade=t=in:d=0.03,afade=t=out:st={b-a-.06:.3f}:d=0.06',*enc,f],check=True)
    out[k]=base64.b64encode(open(f,'rb').read()).decode()
for k,src in ex.items():
    f=f'/private/tmp/claude-501/s/149257039708/scratchpad/lwclips/{lang}-{k}.mp3'
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',src,'-af','silenceremove=start_periods=1:start_threshold=-40dB,areverse,silenceremove=start_periods=1:start_threshold=-40dB,areverse,afade=t=in:d=0.02',*enc,f],check=True)
    out[k]=base64.b64encode(open(f,'rb').read()).decode()
out={k:out[k] for k in KEYS}
open(f'../../voices-{lang}.js','w').write(f"/* Bobo's {lang} voice clips (ElevenLabs \"Teddy Twinkle\"). Built by tools/voice/build.py */\n(window.LW_VOICE=window.LW_VOICE||{{}}).{lang}="+json.dumps(out)+";\n")
print(lang,len(out),os.path.getsize(f'../../voices-{lang}.js'))
