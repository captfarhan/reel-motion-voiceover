
import asyncio,json,edge_tts,sys
D=sys.argv[1]; P=json.load(open(D+"/phr.json",encoding="utf-8"))
async def main():
    for i,sc in enumerate(P):
        for j,(t,r,p,_) in enumerate(sc):
            await edge_tts.Communicate(t,"id-ID-ArdiNeural",rate=r,pitch=p).save(f"{D}/p_{i}_{j}.mp3")
asyncio.run(main())
