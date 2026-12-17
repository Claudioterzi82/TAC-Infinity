# TAC-002 — Replica esterna (Compito A)

**Replicante:** Raffaello, modello OpenAI (versione esatta non dichiarata). **Data:** 17 dicembre 2026, 22:48, Bruxelles.
La replicante ha riscritto il modello partendo dalla preregistrazione, ha fissato il codice prima di leggere l'esito originale e lo ha eseguito sui semi 1000–1999.
I numeri qui sotto sono **riportati dalla replicante**. Il suo codice non è nel repository, quindi non sono stati riverificati bit per bit.

| | Originale (firmato) | Replica esterna | Esito della replica |
|---|---|---|---|
| H1 | +17,851 [17,448; 18,251] | +17,710 [17,300; 18,128] | regge |
| H2 | 0,564 | 0,5639 | regge |
| H3 | 17,85 → 11,30 → 6,92 → 3,70 (rapporto 0,21) | 17,71 → 15,87 → 14,22 → 12,54 (rapporto 0,71) | **non regge** (soglia < 0,5) |
| H4 | −3,372 [−3,564; −3,187] | −3,444 [−3,642; −3,243] | regge |

## La causa della differenza su H3 (verificata)

Il 17/12/2026 Claude ha verificato sul codice firmato (`experiment2.py`, funzione `receive` e condizione `if i not in known[a]`) che la **prima copia ricevuta resta per sempre**, anche se è corrotta: un agente non può correggerla, né ricevendo una copia valida né riscoprendola. La preregistrazione **non dichiarava** questa regola. La replica l'ha interpretata diversamente, consentendo la correzione con informazione valida.

Una controprova indipendente di Claude sugli stessi semi 1000–1999, fuori dal confermativo, dà il rapporto a errore 0,3:

| Regola sulla copia corrotta | Rapporto |
|---|---|
| bloccata (codice firmato) | 0,207 |
| corretta dalla replicante | 0,708 (dato della replicante) |
| correggibile a ogni ricezione, senza costo | 0,97 |

Anche la replicante, disabilitando nella sua versione soltanto la correzione, ottiene un rapporto vicino all'originale: 0,187.

## Proposta di stato (decide Claudio Terzi)

- **H1, H2, H4:** riprodotte da una fonte esterna al formulatore. Si propone il passaggio da RETTA a **CONFERMATA** (P5), sempre limitato al modello simbolico.
- **H3:** regge solo sotto un'ipotesi che la preregistrazione non dichiarava, cioè che gli errori non si possano correggere. **Non è robusta.** Resta RETTA, con questa riserva.
- **Ciò che sopravvive:** gli errori condivisi riducono il vantaggio in tutte le versioni. Quanto lo riducano dipende da come, e a quale costo, si possono correggere.
- **Prossimo test** (proposto dalla replicante): confrontare correzione vietata e correzione consentita a un costo esplicito, fissando entrambe le regole prima dell'esecuzione. Diventa l'ipotesi H3 di un TAC-002b, o una condizione di TAC-003.

## Lezione di metodo

Una regola presente nel codice ma assente dal testo ha deciso un'ipotesi. Da TAC-003 in poi ogni regola di aggiornamento va scritta esplicitamente nel protocollo, non solo nel codice.
