# TAC-002 — Preregistrazione

**Teoria dell'Atmosfera Cognitiva · Esperimento 2 (sintetico)**
Ideazione della teoria: **Claudio Terzi**. Disegno e codice di questa estensione: redatti con Claude il 17 dicembre 2026, da approvare dall'autore.

> **Stato: FIRMATA il 17/12/2026.**
> È vincolante dall'unione al ramo `main`.
> Prima della firma i semi confermativi 1000–1999 **non devono essere eseguiti**.
> Dopo la firma ipotesi, soglie e codice non si cambiano: ogni deviazione si annota in fondo, con data.

---

## 1. Da dove parte

TAC-001 (9/12/2026) mostra che, a parità di budget, la condivisione in tempo reale di conoscenze validate produce più scoperte della memoria privata. Il 17/12/2026 questo risultato è stato:

- **riprodotto** sui 40 semi originali (stessa media, file integri secondo `SHA256SUMS.txt`);
- **replicato** su 960 semi mai usati (40–999): in media 33,1 scoperte in tempo reale contro 15,3 private; differenza appaiata media +17,7, mai negativa, nulla in 2 casi su 960 (`results/replica_tac001.json`).

**Il limite che motiva TAC-002.** In TAC-001 condividere è gratuito, istantaneo e senza errori. Parte del vantaggio è quindi già scritta nel disegno. TAC-002 introduce tre attriti: costo di coordinamento, errore nella trasmissione, ritardo.

## 2. Disegno

Stesso mondo di TAC-001 (`experiment.world`): 56 nodi, 8 radici, 5 agenti, 6 epoche, 8 turni, 240 unità di budget. Condizioni: `private`, `batched`, `live`.

| Parametro | Significato | Valori |
|---|---|---|
| `cost` | quota di turni spesi a coordinarsi (live, batched) | 0,0 – 1,0 a passi di 0,1 |
| `error` | probabilità che una copia ricevuta da un altro agente sia corrotta | 0,0 · 0,1 · 0,2 · 0,3 |
| `delay` | passi prima che un contributo condiviso diventi visibile (live) | 0 oppure 40 (un'epoca) |

Una scoperta fatta su un prerequisito corrotto è **non valida** e si propaga come tale. Si contano solo le **scoperte valide**.

Con `cost=0, error=0, delay=0` il modello coincide esattamente con TAC-001 (test `test_reduces_to_tac001`).

## 3. Semi

- **Sviluppo:** 0–39 (già usati da TAC-001). Pilota eseguito il 17/12/2026 → `results/dev_pilot.json`. Le soglie qui sotto sono state scelte guardando il pilota.
- **Confermativi:** 1000–1999. Mai eseguiti. Si eseguono una sola volta, dopo la firma, con `python experiment2.py --confirm`.

## 4. Ipotesi e soglie (congelate alla firma)

Tutte sulle scoperte valide, differenze appaiate per seme, intervallo al 95% bootstrap (10.000 ricampionamenti, seme 12345).

| | Ipotesi | Regge se | È smentita se | Pilota 0–39 |
|---|---|---|---|---|
| **H1** | Senza attriti, live batte private | media ≥ 10 **e** limite inferiore dell'intervallo > 0 | media < 10 oppure intervallo che tocca 0 | +16,25 [14,05; 18,40] |
| **H2** | Il costo di pareggio sta tra il 45% e il 65% | pareggio ∈ [0,45; 0,65] | pareggio fuori da quell'intervallo | 0,543 |
| **H3** | L'errore erode il vantaggio, e al 30% ne resta meno della metà | vantaggio decrescente su 0 → 0,1 → 0,2 → 0,3 **e** vantaggio(0,3) < 0,5 × vantaggio(0) | una sola risalita, oppure rapporto ≥ 0,5 | 16,25 → 10,40 → 6,28 → 3,35 (rapporto 0,21) |
| **H4** | Il tempo reale con un'epoca di ritardo non batte lo scambio periodico | limite superiore dell'intervallo < 0 | limite superiore ≥ 0 | −2,78 [−3,65; −1,98] |

**Cosa vorrebbe dire ciascun esito, detto prima di vederlo.**
- H1 smentita: il vantaggio di TAC-001 dipendeva dai semi di sviluppo.
- H2 smentita: il punto di pareggio non è una proprietà stabile del modello.
- H3 smentita: gli errori non si accumulano come previsto e la qualità della conoscenza conta meno del previsto.
- H4 smentita: "in tempo reale" vale anche quando arriva tardi, quindi conta la condivisione e non la tempestività.

## 5. Cosa questo esperimento non può dire

È un modello giocattolo con agenti simbolici. Non misura persone, organizzazioni né modelli linguistici. Un esito positivo dice che **nel modello** la tesi regge sotto questi attriti, e nient'altro. Per il mondo reale serve l'Esperimento 3 di `PROTOCOL.md`.

## 6. Come verificare

```bash
cd esperimento-2
python experiment2.py --test       # 5 test
python replica_tac001.py           # replica 40–999
python experiment2.py --dev        # pilota 0–39
sha256sum -c SHA256SUMS.txt
# solo dopo la firma:
python experiment2.py --confirm
```

## 7. Firma

- [x] Approvato da Claudio Terzi — 17 dicembre 2026, ore 22:40 (Bruxelles). Approvazione data a voce («Vai sul merge»); l'unione è stata eseguita da Claude su sua istruzione.

## 8. Deviazioni

(nessuna)

© 2026 Claudio Terzi — ideazione della teoria TAC.
