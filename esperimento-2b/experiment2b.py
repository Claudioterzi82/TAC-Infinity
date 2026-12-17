"""TAC-002b: errori condivisi con tre regole di correzione dichiarate.

R0 blocco    : la prima copia ricevuta resta per sempre, anche se corrotta (regola del codice TAC-002).
R1 verifica  : ogni copia ricevuta viene verificata; ogni V verifiche costano un turno all'agente.
               Una copia corrotta viene scartata e puo' essere ricevuta di nuovo dal pool.
R2 gratuita  : come R1, ma verificare non costa nulla (limite superiore).
In tutte le regole: una scoperta propria fatta su prerequisiti validi e' valida; un agente
non riscopre un oggetto che possiede gia' come valido.
Semi di sviluppo 0-39. Semi confermativi 2000-2999, mai usati, solo dopo la firma.
"""
import argparse, json, random, statistics as st, sys, unittest
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent)); sys.path.insert(0, str(HERE.parent / "esperimento-2"))
from experiment import world, ROOTS, AGENTS
import experiment2 as E2

ERRORS = (0.0, 0.1, 0.2, 0.3)
DEV, CONF = range(0, 40), range(2000, 3000)

def run(seed, mode, rule="R0", error=0.0, per_turn=5):
    deps, held, stream = world(seed)
    noise = random.Random(seed * 7919 + 17)
    known = [{r: True for r in range(ROOTS)} for _ in range(AGENTS)]
    pool, debt = [], [0.0] * AGENTS
    def receive(a, i, valid):
        if i in known[a]:
            return
        copy_ok = valid and (noise.random() >= error)
        if rule == "R0":
            known[a][i] = copy_ok
            return
        if rule == "R1":
            debt[a] += 1.0 / per_turn
        if copy_ok:
            known[a][i] = True                      # copie corrotte scartate (R1, R2)
    for step, (a, i) in enumerate(stream):
        if debt[a] >= 1.0:
            debt[a] -= 1.0
            continue                                 # turno speso a verificare
        if mode == "live":
            for (j, v) in pool:
                receive(a, j, v)
        if i not in known[a] and all(d in known[a] for d in deps[i]):
            valid = all(known[a][d] for d in deps[i])
            known[a][i] = valid
            if mode == "live":
                pool.append((i, valid))
    return len({i for k in known for i, v in k.items() if v} - set(range(ROOTS)))

def advantage(seeds, rule, error, per_turn=5):
    return [run(s, "live", rule, error, per_turn) - run(s, "private", rule, error, per_turn) for s in seeds]

def ci95(xs, reps=10000, rseed=12345):
    r = random.Random(rseed); n = len(xs)
    m = sorted(st.mean(r.choices(xs, k=n)) for _ in range(reps))
    return [round(m[int(.025 * reps)], 3), round(m[int(.975 * reps)], 3)]

def analyse(seeds):
    seeds = list(seeds); out = {}
    for rule in ("R0", "R1", "R2"):
        curve = {str(e): round(st.mean(advantage(seeds, rule, e)), 3) for e in ERRORS}
        out[rule] = dict(curve=curve, ratio_0_3=round(curve["0.3"] / curve["0.0"], 3))
    out["R1_ci95_errore_0.3"] = ci95(advantage(seeds, "R1", 0.3))
    d = [a - b for a, b in zip(advantage(seeds, "R1", 0.3), advantage(seeds, "R0", 0.3))]
    out["R1_meno_R0_errore_0.3"] = dict(mean=round(st.mean(d), 3), ci95=ci95(d))
    out["R1_sensibilita_costo"] = {str(k): round(st.mean(advantage(seeds, "R1", 0.3, k)), 3) for k in (1, 2, 5, 10)}
    return out

class Tests(unittest.TestCase):
    def test_R0_equals_signed_tac002(self):
        for s in range(15):
            for e in ERRORS:
                for m in ("private", "live"):
                    self.assertEqual(run(s, m, "R0", e), E2.run(s, m, error=e)["valid"])
    def test_no_error_rules_equal_except_cost(self):
        for s in range(10):
            self.assertEqual(run(s, "live", "R0"), run(s, "live", "R2"))
    def test_private_rule_independent(self):
        for s in range(10):
            self.assertEqual(len({run(s, "private", r, .3) for r in ("R0", "R1", "R2")}), 1)
    def test_determinism(self):
        self.assertEqual(run(7, "live", "R1", .2), run(7, "live", "R1", .2))

if __name__ == "__main__":
    p = argparse.ArgumentParser(); p.add_argument("--test", action="store_true")
    p.add_argument("--dev", action="store_true"); p.add_argument("--confirm", action="store_true")
    a = p.parse_args()
    if a.test: unittest.main(argv=["x"], exit=False)
    elif a.dev or a.confirm:
        s = CONF if a.confirm else DEV
        res = {"seeds": [s.start, s.stop - 1], "analysis": analyse(s)}
        d = HERE / "results"; d.mkdir(exist_ok=True)
        (d / ("confirmatory.json" if a.confirm else "dev_pilot.json")).write_text(json.dumps(res, indent=2) + "\n", encoding="utf-8")
        print(json.dumps(res, indent=2))
    else: p.print_help()
