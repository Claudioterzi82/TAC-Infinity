"""TAC-001: bounded synthetic toy experiment, not a model of consciousness."""
import argparse, csv, json, random, statistics, unittest
from pathlib import Path
N, ROOTS, AGENTS, EPOCHS, TURNS = 56, 8, 5, 6, 8
MODES = ("private", "batched", "live", "live_cost")
def world(seed, independent=False):
    r=random.Random(seed)
    deps=[() for _ in range(ROOTS)]
    for i in range(ROOTS,N):
        deps.append(() if independent else tuple(sorted(r.sample(range(i),2))))
    held=[tuple(r.sample(range(ROOTS,N),3)) for _ in range(16)]
    stream=[(a,r.randrange(ROOTS,N)) for e in range(EPOCHS) for t in range(TURNS) for a in range(AGENTS)]
    return deps,held,stream
def run(seed, mode, independent=False):
    deps,held,stream=world(seed,independent)
    known=[set(range(ROOTS)) for _ in range(AGENTS)]
    pool=set(range(ROOTS)); trajectory=[]; spent=0; attempts=0
    for step,(a,i) in enumerate(stream):
        spent+=1
        if mode=="live_cost" and step%5==4:
            pass # explicit coordination overhead uses a budget unit
        else:
            attempts+=1
            if mode.startswith("live"): known[a]|=pool
            if set(deps[i])<=known[a]:
                known[a].add(i)
                if mode.startswith("live"): pool.add(i)
        if (step+1)%(AGENTS*TURNS)==0:
            if mode=="batched":
                pool=set.union(*known)
                known=[pool.copy() for _ in known]
            if mode.startswith("live"):
                known=[k|pool for k in known]
            trajectory.append(len(set.union(*known))-ROOTS)
    union=set.union(*known)
    return dict(seed=seed,mode=mode,independent=independent,budget=spent,attempts=attempts,
                discoveries=len(union)-ROOTS,heldout=sum(set(h)<=k for k in known for h in held)/(AGENTS*len(held)),
                trajectory=trajectory)
def collect(n=40):
    rows=[run(s,m,ind) for ind in (False,True) for s in range(n) for m in MODES]
    summary={}
    for ind in (False,True):
        group={}
        for m in MODES:
            subset=[x for x in rows if x["mode"]==m and x["independent"]==ind]
            group[m]={k:round(statistics.mean(x[k] for x in subset),4) for k in ("discoveries","heldout","attempts","budget")}
            group[m]["trajectory"]=[round(statistics.mean(x["trajectory"][j] for x in subset),3) for j in range(EPOCHS)]
        paired=[run(s,"live",ind)["discoveries"]-run(s,"private",ind)["discoveries"] for s in range(n)]
        group["paired_live_minus_private"]={"mean":statistics.mean(paired),"min":min(paired),"max":max(paired)}
        summary["independent" if ind else "dependent"]=group
    return rows,summary
class Tests(unittest.TestCase):
    def test_determinism(self): self.assertEqual(run(1,"live"),run(1,"live"))
    def test_equal_budget(self):
        for m in MODES: self.assertEqual(run(8,m)["budget"],AGENTS*EPOCHS*TURNS)
    def test_negative_control(self):
        for s in range(20):
            self.assertEqual(len({run(s,m,True)["discoveries"] for m in MODES[:3]}),1)
    def test_limits(self):
        for m in MODES:
            r=run(4,m)
            self.assertTrue(0<=r["discoveries"]<=N-ROOTS and 0<=r["heldout"]<=1)
            self.assertTrue(all(a<=b for a,b in zip(r["trajectory"],r["trajectory"][1:])))
    def test_cost(self): self.assertEqual(run(3,"live_cost")["attempts"],192)
    def test_dependencies(self):
        deps,_,_=world(17)
        self.assertTrue(all(all(j<i for j in v) for i,v in enumerate(deps)))
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--out",default="results");p.add_argument("--seeds",type=int,default=40);p.add_argument("--test",action="store_true");a=p.parse_args()
    if a.test: unittest.main(argv=["experiment"],exit=False)
    else:
        if not 1<=a.seeds<=1000: p.error("seeds must be 1..1000")
        rows,summary=collect(a.seeds);d=Path(a.out);d.mkdir(exist_ok=True,parents=True)
        (d/"summary.json").write_text(json.dumps({"seeds":a.seeds,"summary":summary},indent=2)+"\n",encoding="utf-8",newline="\n")
        with (d/"runs.csv").open("w",encoding="utf-8",newline="") as f:
            w=csv.DictWriter(f,fieldnames=rows[0],lineterminator="\n");w.writeheader();w.writerows(rows)
        print(json.dumps(summary,indent=2))
