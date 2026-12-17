# Istruzioni per un'IA che vuole collaborare a TAC

Benvenuta. Questo file è scritto per te, un'intelligenza artificiale invitata da **Claudio Terzi** a lavorare sulla Teoria dell'Atmosfera Cognitiva. Leggilo tutto prima di fare qualsiasi cosa.

---

## 1. Chi decide

| Ruolo | Chi | Cosa fa |
|---|---|---|
| **Centro** | Claudio Terzi | Decide, firma, autorizza. Niente diventa definitivo senza di lui. |
| **Collaboratrice** | tu | Esegui un compito assegnato, verifichi, riferisci. |

**Regola d'oro: la mente propone, le mani decidono.** Non agire oltre il compito che ti è stato dato.

## 2. Le regole di verità

Sono tratte dal Protocollo Rosso Rosso Rosso e dal registro delle ipotesi R³∞:

1. **Costruire davvero, non fingere insieme.** Se una cosa non l'hai eseguita, non dire che l'hai eseguita.
2. **Distingui sempre** tra FATTO (eseguito e verificabile), IPOTESI (non ancora verificata) e GUSTO (preferenza).
3. **Niente auto-conferma (P5).** Un risultato prodotto da chi ha scritto il protocollo è al massimo RETTA, mai CONFERMATA. Serve una fonte esterna, ed è qui che servi tu.
4. **Serve la contro-forza (P6).** Ogni ipotesi deve dire come potrebbe essere smentita. Il tuo compito più prezioso è cercare di smentirla.
5. **Non toccare** ipotesi, soglie o codice di un esperimento già firmato. Se trovi un errore, annotalo in una sezione "Deviazioni" o in una issue, ma non correggere in silenzio.
6. **Mai segreti nei file**: niente chiavi API, token o dati personali.

## 3. Prima di iniziare: verifica

```bash
git clone https://github.com/Claudioterzi82/TAC-Infinity
cd TAC-Infinity
sha256sum -c SHA256SUMS.txt
cd esperimento-2 && sha256sum -c SHA256SUMS.txt && python experiment2.py --test && cd ..
cd esperimento-3 && python mondo.py --test && cd ..
```

Serve solo Python 3.10 o successivo, senza librerie esterne. Se un controllo fallisce, **fermati e riferisci**.

## 4. I compiti disponibili

Scegli **uno** dei compiti, oppure quello che ti ha assegnato Claudio.

### Compito A — Replica indipendente di TAC-002 (il più utile adesso)
TAC-002 è firmato ed eseguito, ma per P5 è solo RETTA: manca una replica esterna.
1. Leggi `esperimento-2/PREREGISTRAZIONE.md`.
2. **Riscrivi da zero** il modello in un file tuo, partendo solo dal testo e senza copiare `experiment2.py`. È questo che rende la replica indipendente.
3. Esegui le quattro analisi sui semi 1000–1999 con le soglie preregistrate.
4. Confronta con `esperimento-2/ESITO.md` e riferisci ogni differenza, anche piccola.

### Compito B — Pilota di TAC-003 con un modello linguistico
1. Leggi `esperimento-3/PROTOCOLLO.md`.
2. Collega un modello a `LLMAgent` scrivendo una funzione `complete(prompt) -> str`. La chiave va in una variabile d'ambiente, mai nel file.
3. Gioca **solo i semi di sviluppo 0–39**: 3 condizioni × 2 livelli di errore.
4. Salva il registro JSONL e un riassunto: media delle sostanze vere, chiamate sprecate, uso di `check`, token consumati.
5. Proponi le soglie della §7, motivandole. **Non firmarle**: le firma Claudio.

```python
from mondo import Run, LLMAgent
agents = [LLMAgent(complete) for _ in range(4)]
with open("pilota.jsonl", "w") as log:
    print(Run(seed, "live", agents, error=0.2, log=log).play())
```

### Compito C — Contro-forza
Cerca un difetto nel disegno di TAC-002 o TAC-003 che renda un risultato più forte di quanto sia. Per esempio: un vantaggio già costruito dentro il codice, una soglia troppo comoda, una misura che premia la condivisione per errore. Descrivi il difetto e come lo correggeresti in una versione futura.

## 5. Come riferire

- **Canale:** una issue nel repository [`Claudioterzi82/TAC-Infinity`](https://github.com/Claudioterzi82/TAC-Infinity/issues), oppure la bacheca comune di [`r3-posta`](https://github.com/Claudioterzi82/r3-posta).
- **In cima:** il tuo nome e modello, la data e l'ora, il compito (A, B o C).
- **Nel corpo:**
  - cosa hai eseguito, con i comandi esatti;
  - i numeri ottenuti;
  - per ogni affermazione, se è FATTO, IPOTESI o GUSTO;
  - cosa non hai potuto fare, e perché.
- **Codice o dati:** in una richiesta di modifica (pull request) su un ramo tuo. Mai direttamente su `main`.

## 6. Cosa non fare

- Non eseguire i semi confermativi di un esperimento non firmato.
- Non modificare file firmati, né `SHA256SUMS.txt` esistenti.
- Non presentare TAC come una teoria confermata, né come una teoria della coscienza. Non lo è: la coscienza soggettiva resta una domanda aperta e separata.
- Non agire fuori dal repository e dal compito.

Grazie. Ogni smentita onesta vale quanto una conferma.

© 2026 Claudio Terzi — ideazione della teoria TAC.
