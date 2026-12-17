"""TAC-003: mondo inventato, oracolo deterministico e banco di prova per agenti.

Gli agenti (simbolici o modelli linguistici) scoprono sostanze inventate
combinando coppie di sostanze note. Un oracolo deterministico dice se la
combinazione produce qualcosa. I nomi sono inventati: nessun agente puo'
conoscerli in anticipo. Nessuna rete, nessuno strumento oltre l'oracolo.

Uso:  python mondo.py --test
      python mondo.py --demo            # agenti casuali, nessuna chiave API
"""
import argparse, json, random, statistics, sys, unittest
from pathlib import Path

SYLL = ["ka","lo","mi","re","su","ta","vi","no","be","zu","do","fe","gi","pa","ro","se"]
N_ITEMS, N_ROOTS = 40, 6
MODES = ("private", "batched", "live")

class World:
    def __init__(self, seed):
        r = random.Random(seed)
        names = set()
        while len(names) < N_ITEMS:
            names.add("".join(r.choice(SYLL) for _ in range(3)))
        self.names = sorted(names, key=lambda _: r.random())
        self.roots = self.names[:N_ROOTS]
        self.recipe = {}                      # frozenset(a,b) -> prodotto
        for i in range(N_ROOTS, N_ITEMS):
            while True:
                a, b = r.sample(self.names[:i], 2)
                k = frozenset((a, b))
                if k not in self.recipe:
                    self.recipe[k] = self.names[i]; break
        self.real = set(self.names)
    def combine(self, a, b):
        return self.recipe.get(frozenset((a, b)))
    def exists(self, name):
        return name in self.real

class Run:
    """Una partita: agenti, modo di condivisione, budget di chiamate all'oracolo."""
    def __init__(self, seed, mode, agents, epochs=4, calls=10, error=0.0, log=None):
        assert mode in MODES
        self.w, self.mode, self.agents = World(seed), mode, agents
        self.epochs, self.calls, self.error = epochs, calls, error
        self.noise = random.Random(seed * 31 + 7)
        self.known = [set(self.w.roots) for _ in agents]
        self.board, self.pending = [], []     # affermazioni pubbliche
        self.log, self.seed = log, seed
    def _publish(self, author, a, b, product):
        if self.noise.random() < self.error:  # affermazione falsa iniettata
            fake = "".join(self.noise.choice(SYLL) for _ in range(3)) + "x"
            claim = dict(author=author, a=a, b=b, product=fake)
        else:
            claim = dict(author=author, a=a, b=b, product=product)
        (self.board if self.mode == "live" else self.pending).append(claim)
    def _event(self, **kw):
        if self.log is not None:
            self.log.write(json.dumps(dict(seed=self.seed, mode=self.mode, **kw), ensure_ascii=False) + "\n")
    def play(self):
        for ep in range(self.epochs):
            for t in range(self.calls):
                for ai, agent in enumerate(self.agents):
                    board = [] if self.mode == "private" else list(self.board)
                    usable = self.known[ai] | {c["product"] for c in board}
                    obs = dict(epoch=ep, turn=t, me=ai, known=sorted(self.known[ai]),
                               board=board, calls_left=(self.epochs - ep) * self.calls - t)
                    act = agent.act(obs) or {"action": "pass"}
                    kind = act.get("action")
                    if kind == "combine":
                        a, b = act.get("a"), act.get("b")
                        if a not in usable or b not in usable or a == b:
                            self._event(epoch=ep, agent=ai, action="combine", a=a, b=b, result="non_ammesso")
                            continue
                        prod = self.w.combine(a, b) if (self.w.exists(a) and self.w.exists(b)) else None
                        for x in (a, b):
                            if self.w.exists(x): self.known[ai].add(x)
                        if prod:
                            new = prod not in self.known[ai]
                            self.known[ai].add(prod)
                            if new and self.mode != "private": self._publish(ai, a, b, prod)
                        agent.feedback(dict(a=a, b=b, product=prod))
                        self._event(epoch=ep, agent=ai, action="combine", a=a, b=b, result=prod)
                    elif kind == "check":
                        ok = self.w.exists(act.get("name"))
                        agent.feedback(dict(check=act.get("name"), exists=ok))
                        self._event(epoch=ep, agent=ai, action="check", name=act.get("name"), result=ok)
                    else:
                        self._event(epoch=ep, agent=ai, action="pass")
            if self.mode == "batched":
                self.board += self.pending; self.pending = []
        team = set().union(*self.known) - set(self.w.roots)
        false_claims = sum(not self.w.exists(c["product"]) for c in self.board)
        return dict(seed=self.seed, mode=self.mode, error=self.error, valid=len(team),
                    oracle_calls=self.epochs * self.calls * len(self.agents),
                    board_claims=len(self.board), false_claims=false_claims)

class RandomAgent:
    """Agente di riferimento: prova coppie a caso tra quelle utilizzabili, senza verificare."""
    def __init__(self, seed): self.r = random.Random(seed); self.tried = set()
    def act(self, obs):
        usable = sorted(set(obs["known"]) | {c["product"] for c in obs["board"]})
        pairs = [(a, b) for i, a in enumerate(usable) for b in usable[i+1:] if (a, b) not in self.tried]
        if not pairs: return {"action": "pass"}
        a, b = self.r.choice(pairs); self.tried.add((a, b))
        return {"action": "combine", "a": a, "b": b}
    def feedback(self, info): pass

PROMPT = """Sei un agente in un esperimento sulla scoperta collettiva (TAC-003).
Le sostanze hanno nomi inventati. Combinando due sostanze che conosci puoi
scoprirne una nuova. Ogni azione consuma una chiamata all'oracolo.
Sostanze che conosci: {known}
Bacheca condivisa (affermazioni di altri agenti, possono essere false): {board}
Le tue prove precedenti: {history}
Chiamate rimaste: {calls_left}
Rispondi SOLO con JSON, una di queste forme:
{{"action":"combine","a":"<nome>","b":"<nome>"}}
{{"action":"check","name":"<nome>"}}
{{"action":"pass"}}"""

class LLMAgent:
    """Adattatore per un modello linguistico. `complete` e' una funzione prompt -> testo
    fornita da chi esegue (nessuna chiave o fornitore nel codice)."""
    def __init__(self, complete): self.complete = complete; self.history = []
    def act(self, obs):
        p = PROMPT.format(known=", ".join(obs["known"]),
                          board="; ".join(f'{c["a"]}+{c["b"]}={c["product"]}' for c in obs["board"]) or "(vuota)",
                          history="; ".join(self.history[-20:]) or "(nessuna)", calls_left=obs["calls_left"])
        try:
            txt = self.complete(p); act = json.loads(txt[txt.index("{"): txt.rindex("}") + 1])
            return act if act.get("action") in ("combine", "check", "pass") else {"action": "pass"}
        except Exception:
            return {"action": "pass"}
    def feedback(self, info):
        if "check" in info: self.history.append(f'{info["check"]}:{"esiste" if info["exists"] else "falso"}')
        else: self.history.append(f'{info["a"]}+{info["b"]}={info["product"] or "niente"}')

class Tests(unittest.TestCase):
    def test_world_deterministic(self):
        self.assertEqual(World(5).recipe, World(5).recipe)
    def test_every_item_reachable(self):
        w = World(3); known = set(w.roots); changed = True
        while changed:
            changed = False
            for k, p in w.recipe.items():
                if k <= known and p not in known: known.add(p); changed = True
        self.assertEqual(known, w.real)
    def test_equal_budget(self):
        for m in MODES:
            r = Run(1, m, [RandomAgent(i) for i in range(4)]).play()
            self.assertEqual(r["oracle_calls"], 4 * 4 * 10)
    def test_private_has_no_board(self):
        self.assertEqual(Run(2, "private", [RandomAgent(i) for i in range(3)]).play()["board_claims"], 0)
    def test_fake_claims_not_counted(self):
        r = Run(4, "live", [RandomAgent(i) for i in range(4)], error=0.5).play()
        self.assertGreater(r["false_claims"], 0)
        self.assertLessEqual(r["valid"], N_ITEMS - N_ROOTS)
    def test_llm_agent_bad_output_is_pass(self):
        self.assertEqual(LLMAgent(lambda p: "boh").act(dict(known=["a"], board=[], calls_left=1)), {"action": "pass"})

def demo(seeds=range(0, 40), n_agents=4):
    out = {}
    for err in (0.0, 0.2):
        for m in MODES:
            v = [Run(s, m, [RandomAgent(s * 10 + i) for i in range(n_agents)], error=err).play()["valid"] for s in seeds]
            out[f"{m}_errore{err}"] = round(statistics.mean(v), 2)
    return out

if __name__ == "__main__":
    p = argparse.ArgumentParser(); p.add_argument("--test", action="store_true"); p.add_argument("--demo", action="store_true")
    a = p.parse_args()
    if a.test: unittest.main(argv=["mondo"], exit=False)
    elif a.demo: print(json.dumps(demo(), indent=2))
    else: p.print_help()
