"""Replica di TAC-001 su semi mai usati (40-999) e ricerca del punto di pareggio
del costo di coordinamento. Eseguito il 17/12/2026 prima della preregistrazione."""
import json, statistics as st, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import experiment as T
seeds = range(40, 1000)
res = {"seeds": [40, 999], "mean_discoveries": {}}
for m in T.MODES:
    res["mean_discoveries"][m] = round(st.mean(T.run(s, m)["discoveries"] for s in seeds), 3)
d = [T.run(s, "live")["discoveries"] - T.run(s, "private")["discoveries"] for s in seeds]
res["live_minus_private"] = dict(mean=round(st.mean(d), 3), min=min(d), max=max(d),
                                 share_not_positive=round(sum(x <= 0 for x in d) / len(d), 4))
print(json.dumps(res, indent=2))
out = Path(__file__).resolve().parent / "results"; out.mkdir(exist_ok=True)
(out / "replica_tac001.json").write_text(json.dumps(res, indent=2) + "\n", encoding="utf-8")
