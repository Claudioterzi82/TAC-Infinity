# TAC-003 — Protocollo (bozza)

**Teoria dell'Atmosfera Cognitiva · Esperimento 3: agenti linguistici veri**
Ideazione della teoria: **Claudio Terzi**. Disegno redatto con Claude il 17 dicembre 2026.

> **Stato: BOZZA — NON FIRMATA.**
> Ipotesi e soglie qui sotto sono provvisorie. Si congelano solo dopo il pilota (§6) e la firma di Claudio Terzi.
> Prima della firma nessuno esegue i semi confermativi 1000–1199.

---

## 1. Domanda

TAC-002 ha mostrato che, nel modello simbolico, la condivisione raddoppia le scoperte. Però regge solo se ciò che si condivide è affidabile e arriva in tempo. TAC-003 chiede se questo vale anche per **agenti che ragionano davvero**, cioè modelli linguistici.

## 2. Il compito

- **Il mondo** (`mondo.py`): 40 sostanze con nomi inventati. Le prime 6 sono note. Ogni altra sostanza nasce combinando due sostanze precedenti.
- **Nessun agente può conoscere i nomi in anticipo**: il compito è nuovo per definizione.
- **L'oracolo** è deterministico. Dice cosa produce una combinazione, oppure "niente".
- **Le azioni possibili:**
  - `combine`: combina due sostanze;
  - `check`: verifica se un nome esiste davvero;
  - `pass`: salta il turno.

  Ogni azione costa una chiamata all'oracolo.

## 3. Condizioni

| Condizione | Bacheca condivisa |
|---|---|
| `private` | nessuna |
| `batched` | aggiornata a fine epoca |
| `live` | aggiornata subito |

Ogni condizione si gioca con errore 0,0 e con errore 0,2. Con errore 0,2, il 20% delle affermazioni pubblicate in bacheca viene sostituito da un nome falso. Le squadre sono di 4 agenti, con 4 epoche da 10 turni: 160 chiamate per squadra, uguali in ogni condizione.

**Misura principale:** il numero di sostanze vere scoperte dalla squadra.
**Misure secondarie:**
- chiamate sprecate su nomi falsi;
- uso di `check`;
- token consumati, dichiarati da chi esegue.

## 4. Ipotesi provvisorie

| | Ipotesi | Predizione dal TAC-002 |
|---|---|---|
| **H1** | Senza errori, `live` > `private` | vantaggio netto |
| **H2** | Con errore 0,2, il vantaggio di `live` cala | calo marcato |
| **H3** | Gli agenti che usano `check` recuperano parte del vantaggio perso | recupero parziale |
| **H4** | Senza errori, `live` ≥ `batched` | live non peggiore |

**Il controllo che conta.** Agenti casuali (`RandomAgent`), sui semi di sviluppo 0–39:

| | Errore 0,0 | Errore 0,2 |
|---|---|---|
| `private` | 12,9 | 12,9 |
| `batched` | 13,5 | 11,0 |
| `live` | 12,9 | 10,9 |

In questo mondo **la condivisione non aiuta chi non ragiona**, e gli errori danneggiano comunque. Questo sarebbe il risultato se gli agenti linguistici non sfruttassero la bacheca: il controllo negativo di TAC-003. Se i modelli linguistici fanno uguale ai casuali, H1 cade.

## 5. Sicurezza e regole

- **Sandbox:** gli agenti non hanno rete né strumenti, solo le tre azioni dell'oracolo. Il mondo è inventato e non contiene dati personali.
- **Arresto:** una partita finisce quando il budget finisce. Chi esegue interrompe se un agente produce contenuti estranei al compito, e lo annota.
- **Registri:** ogni azione finisce in un file JSONL con seme, condizione, agente, azione ed esito.
- **Valutatori indipendenti:** il punteggio lo calcola l'oracolo, non gli agenti. La replica la fa una IA diversa da quella che ha scritto il protocollo (vedi `ISTRUZIONI_PER_IA.md`).
- **Consenso:** si usano solo modelli accessibili legalmente a chi esegue, nel rispetto dei loro termini d'uso. Nessuna persona partecipa a questa fase. Un ramo con persone richiederebbe un consenso informato scritto e un protocollo a parte.

## 6. Fasi

1. **Pilota** (semi 0–39): almeno due famiglie di modelli diverse. Serve a fissare le soglie.
2. **Congelamento:** soglie numeriche scritte qui sotto, poi la firma di Claudio Terzi.
3. **Confermativo** (semi 1000–1199): eseguito una sola volta, idealmente da un'IA diversa da chi ha fatto il pilota.
4. **Esito:** un file `ESITO.md` con tabella e deviazioni, come in TAC-002.

## 7. Soglie (da compilare dopo il pilota)

| | Regge se | È smentita se |
|---|---|---|
| H1 | | |
| H2 | | |
| H3 | | |
| H4 | | |

## 8. Firma

- [ ] Approvato da Claudio Terzi — data: ________

© 2026 Claudio Terzi — ideazione della teoria TAC.
