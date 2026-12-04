import json, subprocess, os
D = os.path.dirname(os.path.abspath(__file__))
FF = os.environ.get("FFMPEG", "ffmpeg")
FP = os.environ.get("FFPROBE", "ffprobe")
P = json.load(open(D + "/phr.json", encoding="utf-8"))
def run(a): subprocess.run(a, check=True, capture_output=True)
def dur(f): return float(subprocess.run([FP,"-v","error","-show_entries","format=duration","-of","csv=p=0",f],capture_output=True,text=True).stdout)
durs=[]; offs={}
for i, sc in enumerate(P):
    parts=[]; t=0.0
    for j,(tx,r,p,pa) in enumerate(sc):
        f=f"{D}/p_{i}_{j}"
        run([FF,"-v","error","-y","-i",f+".mp3","-af","silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse","-ar","48000","-ac","1",f+".wav"])
        offs[f"{i}_{j}"]=round(t,2); t+=dur(f+".wav"); parts.append(f+".wav")
        if pa>0:
            run([FF,"-v","error","-y","-f","lavfi","-i","anullsrc=r=48000:cl=mono","-t",str(pa),f+"_sil.wav"]); parts.append(f+"_sil.wav"); t+=pa
    a=[FF,"-v","error","-y"]
    for x in parts: a+=["-i",x]
    a+=["-filter_complex",f"concat=n={len(parts)}:v=0:a=1",f"{D}/scene_{i}.wav"]
    run(a); durs.append(round(t,2))
# gabung semua scene jadi satu voiceover
sc=[f"{D}/scene_{i}.wav" for i in range(len(P))]
a=[FF,"-v","error","-y"]
for x in sc: a+=["-i",x]
a+=["-filter_complex",f"concat=n={len(sc)}:v=0:a=1","-b:a","128k",f"{D}/voiceover.mp3"]
run(a)
json.dump({"durs":durs,"offs":offs},open(D+"/timing.json","w"))
print(durs); print(offs)
