# TAC-002b — Preregistrazione

**Teoria dell'Atmosfera Cognitiva · Errori condivisi e regole di correzione**
Ideazione della teoria: **Claudio Terzi**. Test proposto dalla replica esterna (Raffaello, modello OpenAI) il 17/12/2026. Disegno e codice di Claude.

> **Stato: BOZZA — NON FIRMATA.** È vincolante dall'unione al ramo `main`. Prima della firma, i semi 2000–2999 non si eseguono.

## 1. Perché

In TAC-002, H3 è stata confermata dal codice firmato ma non dalla replica esterna. La differenza dipende da una regola non dichiarata: si può correggere una copia corrotta? Qui **ogni regola è scritta nel testo**.

## 2. Regole (tutte dichiarate)

Lo stesso mondo, lo stesso budget e lo stesso rumore di TAC-002. Le condizioni sono `private` e `live`, senza ritardo e senza costo di coordinamento.

| Regola | Cosa succede a una copia ricevuta |
|---|---|
| **R0 blocco** | Viene tenuta per sempre, anche se corrotta. È la regola del codice firmato di TAC-002. |
| **R1 verifica a costo** | Ogni copia ricevuta viene verificata. Ogni 5 verifiche costano un turno all'agente. Una copia corrotta viene scartata e si può ricevere di nuovo dal pool. |
| **R2 verifica gratuita** | Come R1, ma verificare non costa nulla. Serve da limite superiore. |

In tutte le regole:
- una scoperta propria fatta su prerequisiti validi è valida;
- un agente non riscopre un oggetto che possiede già;
- in `private` nessuno riceve copie, quindi la regola non conta.

Con errore 0, R0 e R2 coincidono. Con R0, il modello coincide con TAC-002 (test `test_R0_equals_signed_tac002`).

## 3. Semi

- **Sviluppo:** 0–39, pilota in `results/dev_pilot.json`. Le soglie sono state scelte guardando il pilota.
- **Confermativi:** 2000–2999. Mai usati. Si eseguono una sola volta, dopo la firma: `python experiment2b.py --confirm`.

## 4. Ipotesi e soglie

Il "rapporto" è il vantaggio live − private con errore 0,3 diviso per lo stesso vantaggio con errore 0, a parità di regola. Gli intervalli sono bootstrap al 95%, con 10.000 ricampionamenti e seme 12345.

| | Ipotesi | Regge se | Pilota 0–39 |
|---|---|---|---|
| **H1** | Con R0 gli errori dimezzano il vantaggio | rapporto R0 < 0,5 | 0,206 |
| **H2** | Con la verifica gratuita il vantaggio resta | rapporto R2 ≥ 0,8 | 0,977 |
| **H3** | Con errore 0,3, verificare a costo batte il blocco | intervallo di (R1 − R0) appaiato tutto sopra 0 | +9,63 [7,98; 11,33] |
| **H4** | Il prezzo della verifica conta | con 1 verifica per turno, vantaggio R1 a errore 0,3 < 0,5 × vantaggio R1 con 5 verifiche per turno | 4,08 / 12,98 = 0,31 |

Un'ipotesi è smentita se la condizione "regge" non si verifica.

## 5. Cosa vorrebbe dire

- **Se reggono tutte**, la riserva su TAC-002 si scioglie così: gli errori condivisi distruggono il vantaggio quando non si possono correggere. Verificare li neutralizza quasi del tutto, purché la verifica costi poco. La qualità di ciò che si condivide si compra con la verifica, e il suo prezzo decide.
- **Se cade H3**, verificare non conviene nemmeno a un costo moderato.
- **Se cade H4**, il costo della verifica non conta quanto previsto.

Resta un modello simbolico: non dice nulla, da solo, sulle persone o sui modelli linguistici.

## 6. Firma

- [ ] Approvato da Claudio Terzi — data: ________

## 7. Deviazioni

(nessuna)

© 2026 Claudio Terzi — ideazione della teoria TAC.
