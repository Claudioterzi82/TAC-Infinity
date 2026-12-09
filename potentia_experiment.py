"""TAC-002. Synthetic preservation-policy comparison. Offline; no AI agents."""
import csv,json,random,statistics,unittest
from pathlib import Path
N=100
TASKS=120
ITEMS=tuple((d,i) for d in range(8) for i in range(12))
POLICIES=("present","diverse","random","empty")
SCENARIOS=("stable","uncertain","shift")
def setup(seed):
    r=random.Random(seed)
    archives={"present":{(d,i) for d in range(3) for i in r.sample(range(12),8)},
              "diverse":{(d,i) for d in range(8) for i in r.sample(range(12),3)},
              "random":set(r.sample(ITEMS,24)), "empty":set()}
    q=random.Random(100000+seed)
    scenarios={"stable":tuple(range(3)),"uncertain":tuple(q.sample(range(8),3)),
               "shift":tuple(q.sample(range(3,8),3))}
    tasks={s:[tuple((d,q.randrange(12)) for d in q.sample(ds,2)) for _ in range(TASKS)] for s,ds in scenarios.items()}
    degraded={x for x in ITEMS if q.random()<.2}
    return archives,tasks,degraded
def rows(seed):
    ar,tasks,lost=setup(seed)
    return [{"seed":seed,"scenario":s,"loss":loss,"policy":m,"capacity":len(ar[m]),
             "score":sum(all(x in ar[m] and (not loss or x not in lost) for x in t) for t in tasks[s])/TASKS}
            for s in SCENARIOS for loss in (0,1) for m in POLICIES]
def ci(values):
    r=random.Random(6291)
    bs=sorted(statistics.mean(r.choices(values,k=len(values))) for _ in range(2000))
    return [round(100*bs[49],3),round(100*bs[1949],3)]
def collect():
    data=[x for seed in range(N) for x in rows(seed)]
    out={}
    for s in SCENARIOS:
        out[s]={}
        for loss in (0,1):
            groups={m:[x["score"] for x in data if x["scenario"]==s and x["loss"]==loss and x["policy"]==m] for m in POLICIES}
            dif=[a-b for a,b in zip(groups["diverse"],groups["present"])]
            out[s][str(loss)]={"mean_pct":{m:round(100*statistics.mean(v),3) for m,v in groups.items()},
              "diverse_minus_present_pp":round(100*statistics.mean(dif),3),"bootstrap95_pp":ci(dif)}
    return data,out
class Tests(unittest.TestCase):
    def test_capacity(self):
        for seed in range(20):
            a,_,_=setup(seed)
            self.assertTrue(all(len(a[m])==24 for m in POLICIES[:3]))
    def test_determinism(self): self.assertEqual(rows(2),rows(2))
    def test_shift_control(self):
        self.assertTrue(all(x["score"]==0 for x in rows(7) if x["scenario"]=="shift" and x["policy"]=="present"))
    def test_no_archive(self):
        self.assertTrue(all(x["score"]==0 for x in rows(3) if x["policy"]=="empty"))
    def test_loss(self):
        v={(x["scenario"],x["policy"],x["loss"]):x["score"] for x in rows(12)}
        self.assertTrue(all(v[s,m,1]<=v[s,m,0] for s in SCENARIOS for m in POLICIES))
    def test_tasks_unseen(self):
        a,t,l=setup(8)
        self.assertTrue(all(len(x)==TASKS for x in t.values()))
        self.assertTrue(all(u[0]!=v[0] for tasks in t.values() for u,v in tasks))
if __name__=="__main__":
    data,summary=collect()
    p=Path(__file__).parent/"results";p.mkdir(exist_ok=True)
    (p/"potentia-summary.json").write_text(json.dumps({"seeds":N,"tasks_per_scenario":TASKS,"summary":summary},indent=2)+"\n",encoding="utf-8",newline="\n")
    with (p/"potentia-runs.csv").open("w",encoding="utf-8",newline="") as f:
        w=csv.DictWriter(f,fieldnames=data[0],lineterminator="\n");w.writeheader();w.writerows(data)
    print(json.dumps(summary,indent=2))
