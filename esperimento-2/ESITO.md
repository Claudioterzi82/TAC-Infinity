# TAC-002 — Esito confermativo

Esecuzione unica sui semi 1000–1999, il 17 dicembre 2026, dopo la firma della preregistrazione (commit `e9120e7`). Codice e soglie invariati. Dati in `results/confirmatory.json`.

| | Soglia preregistrata | Risultato | Esito |
|---|---|---|---|
| **H1** live − private | media ≥ 10, intervallo > 0 | **+17,85** [17,45; 18,25] | **REGGE** |
| **H2** costo di pareggio | tra 0,45 e 0,65 | **0,564** | **REGGE** |
| **H3** erosione da errore | decrescente, e rapporto a 0,3 < 0,5 | 17,85 → 11,30 → 6,92 → 3,70 · rapporto **0,21** | **REGGE** |
| **H4** live in ritardo − batched | limite superiore < 0 | **−3,37** [−3,56; −3,19] | **REGGE** |

**Deviazioni:** nessuna.

## Cosa si può dire

Nel modello, la condivisione della conoscenza vale molto: più del doppio delle scoperte. Però regge solo se:
- coordinarsi costa meno di poco più della metà del tempo;
- quello che si condivide è affidabile, perché il 30% di copie sbagliate lascia solo un quinto del vantaggio;
- arriva in tempo: la condivisione in tempo reale che arriva in ritardo fa peggio dello scambio periodico.

In una frase: **non basta condividere; contano qualità e tempestività di ciò che si condivide.**

## Cosa non si può dire

Nessuna ipotesi è stata smentita. Per il principio P5 questo è **RETTA**, non **CONFERMATA**: le soglie sono state scelte dopo un pilota sugli stessi meccanismi, e non c'è ancora una replica indipendente. È un modello giocattolo con agenti simbolici: non dice nulla, da solo, su persone, organizzazioni o modelli linguistici. Il passo successivo resta l'Esperimento 3 di `PROTOCOL.md`.

© 2026 Claudio Terzi — ideazione della teoria TAC.
