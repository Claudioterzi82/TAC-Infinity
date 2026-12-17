"""TAC-002: estensione sintetica di TAC-001 con costo, errore e ritardo.

Modello giocattolo delimitato. Non e' un modello di coscienza ne' di
organizzazioni reali. Semi di sviluppo: 0-39 (gia' usati da TAC-001).
Semi confermativi: 1000-1999, da eseguire SOLO dopo la firma della
preregistrazione (PREREGISTRAZIONE.md).
"""
import argparse, json, random, statistics, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from experiment import world, N, ROOTS, AGENTS, EPOCHS, TURNS  # stesso mondo di TAC-001

MODES = ("private", "batched", "live")
STEPS = AGENTS * EPOCHS * TURNS          # 240 unita' di budget
EPOCH_STEPS = AGENTS * TURNS             # 40 passi per epoca
DEV_SEEDS = range(0, 40)
CONF_SEEDS = range(1000, 2000)

def run(seed, mode, cost=0.0, error=0.0, delay=0):
    """cost: quota di turni spesi a coordinarsi (solo live/batched).
    error: probabilita' che una copia ricevuta da un altro agente sia corrotta.
    delay: passi prima che un contributo condiviso diventi visibile (solo live)."""
    deps, held, stream = world(seed)
    noise = random.Random(seed * 7919 + 17)
    # known[a][i] = True se la copia di a e' valida, False se corrotta
    known = [{r: True for r in range(ROOTS)} for _ in range(AGENTS)]
    pool = []                                # (passo_pubblicazione, item, valido)
    lost = int(round(cost * 10))
    def receive(a, i, valid):
        if i in known[a]:
            return
        known[a][i] = valid and (noise.random() >= error)
    for step, (a, i) in enumerate(stream):
        if mode != "private" and step % 10 < lost:
            pass                             # turno speso a coordinarsi
        else:
            if mode == "live":
                for (t, j, v) in pool:
                    if t + delay <= step:
                        receive(a, j, v)
            if i not in known[a] and all(d in known[a] for d in deps[i]):
                valid = all(known[a][d] for d in deps[i])
                known[a][i] = valid
                if mode == "live":
                    pool.append((step, i, valid))
        if mode == "batched" and (step + 1) % EPOCH_STEPS == 0:
            snapshot = [dict(k) for k in known]
            for b in range(AGENTS):
                for c in range(AGENTS):
                    if b != c:
                        for j, v in snapshot[c].items():
                            receive(b, j, v)
    valid_items = {i for k in known for i, v in k.items() if v} - set(range(ROOTS))
    held_items = {i for k in known for i in k} - set(range(ROOTS))
    return dict(seed=seed, mode=mode, cost=cost, error=error, delay=delay,
                valid=len(valid_items), corrupted=len(held_items - valid_items))

def paired(seeds, a, b):
    """differenza appaiata a - b sulle scoperte valide"""
    return [run(s, **a)["valid"] - run(s, **b)["valid"] for s in seeds]

def ci95(xs, reps=10000, rseed=12345):
    r = random.Random(rseed); n = len(xs)
    means = sorted(statistics.mean(r.choices(xs, k=n)) for _ in range(reps))
    return round(means[int(0.025 * reps)], 3), round(means[int(0.975 * reps)], 3)

def breakeven(seeds):
    priv = statistics.mean(run(s, "private")["valid"] for s in seeds)
    prev = None
    for k in range(0, 11):
        v = statistics.mean(run(s, "live", cost=k / 10)["valid"] for s in seeds)
        if v <= priv:
            if prev is None:
                return 0.0
            pv = prev[1]
            return round((prev[0] + (pv - priv) / (pv - v) * 0.1), 3)
        prev = (k / 10, v)
    return 1.0

def analyse(seeds):
    seeds = list(seeds)
    out = {}
    d = paired(seeds, dict(mode="live"), dict(mode="private"))
    out["H1_live_minus_private"] = dict(mean=round(statistics.mean(d), 3), ci95=ci95(d))
    out["H2_breakeven_cost"] = breakeven(seeds)
    out["H3_error_curve"] = {}
    for e in (0.0, 0.1, 0.2, 0.3):
        d = paired(seeds, dict(mode="live", error=e), dict(mode="private", error=e))
        out["H3_error_curve"][str(e)] = round(statistics.mean(d), 3)
    d = paired(seeds, dict(mode="live", delay=EPOCH_STEPS), dict(mode="batched"))
    out["H4_live_delay_epoch_minus_batched"] = dict(mean=round(statistics.mean(d), 3), ci95=ci95(d))
    return out

class Tests(unittest.TestCase):
    def test_determinism(self):
        self.assertEqual(run(3, "live", 0.2, 0.1, 5), run(3, "live", 0.2, 0.1, 5))
    def test_reduces_to_tac001(self):
        import experiment as T1
        for s in range(10):
            for m in MODES:
                self.assertEqual(run(s, m)["valid"], T1.run(s, m)["discoveries"])
    def test_private_ignores_sharing_params(self):
        for s in range(10):
            self.assertEqual(run(s, "private"), {**run(s, "private", 0.5, 0.3, 9), "cost": 0.0, "error": 0.0, "delay": 0})
    def test_no_corruption_without_error(self):
        for m in MODES:
            self.assertEqual(run(5, m)["corrupted"], 0)
    def test_full_cost_kills_sharing(self):
        self.assertEqual(run(2, "live", cost=1.0)["valid"], 0)

if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--test", action="store_true")
    p.add_argument("--dev", action="store_true", help="semi di sviluppo 0-39")
    p.add_argument("--confirm", action="store_true", help="semi 1000-1999: solo dopo la firma")
    p.add_argument("--out", default=str(Path(__file__).resolve().parent / "results"))
    a = p.parse_args()
    if a.test:
        unittest.main(argv=["experiment2"], exit=False)
    elif a.dev or a.confirm:
        seeds = CONF_SEEDS if a.confirm else DEV_SEEDS
        res = {"seeds": [seeds.start, seeds.stop - 1], "analysis": analyse(seeds)}
        d = Path(a.out); d.mkdir(parents=True, exist_ok=True)
        name = "confirmatory.json" if a.confirm else "dev_pilot.json"
        (d / name).write_text(json.dumps(res, indent=2) + "\n", encoding="utf-8")
        print(json.dumps(res, indent=2))
    else:
        p.print_help()
