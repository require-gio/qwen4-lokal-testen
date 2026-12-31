"""Misst Einlesen und Schreiben eines lokalen Modells über die OpenAI-Schnittstelle.
Aufruf: tempo.py NAME http://localhost:8000/v1 MODELL [--laengen 1000,16000] [--wdh 3] [--aus datei.jsonl]
Jeder Prompt beginnt mit einer Zufallszahl, damit kein Zwischenspeicher hilft."""
import argparse,json,random,time,urllib.request,glob,os,subprocess
p=argparse.ArgumentParser();p.add_argument("name");p.add_argument("url");p.add_argument("modell")
p.add_argument("--laengen",default="1000,16000");p.add_argument("--wdh",type=int,default=3)
p.add_argument("--max",type=int,default=300);p.add_argument("--aus",default="tempo.jsonl")
p.add_argument("--extra",default='{"reasoning_effort":"none"}');a=p.parse_args()
quelle="".join(open(f,encoding="utf-8",errors="ignore").read() for f in sorted(glob.glob(os.path.dirname(os.__file__)+"/[a-m]*.py")))
def lauf(zeichen):
    text=f"Lauf {random.random()}\n```python\n{quelle[:zeichen]}\n```\nWrite a thread-safe LRU cache class in Python with type hints and pytest tests. Answer with code only."
    body={"model":a.modell,"messages":[{"role":"user","content":text}],"max_tokens":a.max,"temperature":0,"stream":True,"stream_options":{"include_usage":True},**json.loads(a.extra)}
    r=urllib.request.Request(a.url+"/chat/completions",json.dumps(body).encode(),{"Content-Type":"application/json"})
    t0=time.perf_counter();erst=letzt=None;use={}
    for z in urllib.request.urlopen(r,timeout=900):
        if not z.startswith(b"data: ") or b"[DONE]" in z: continue
        d=json.loads(z[6:]);use=d.get("usage") or use
        for c in d.get("choices",[]):
            x=c.get("delta",{})
            if x.get("content") or x.get("reasoning") or x.get("reasoning_content"):
                letzt=time.perf_counter();erst=erst or letzt
    n,pt=use["completion_tokens"],use["prompt_tokens"]
    return dict(prompt=pt,ausgabe=n,erstes_token_s=round(erst-t0,2),einlesen_tps=round(pt/(erst-t0),1),schreiben_tps=round((n-1)/(letzt-erst),1))
lauf(200)  # Aufwärmen: Modell laden
for l in map(int,a.laengen.split(",")):
    for i in range(a.wdh):
        e=dict(name=a.name,modell=a.modell,ziel=l,lauf=i+1,last=os.getloadavg()[0],zeit=time.strftime("%F %T"),**lauf(int(l*4.0)))
        print(json.dumps(e,ensure_ascii=False),flush=True);open(a.aus,"a").write(json.dumps(e,ensure_ascii=False)+"\n")
