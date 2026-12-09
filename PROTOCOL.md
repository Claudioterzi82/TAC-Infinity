# Protocollo TAC-001 — Studio pilota sintetico

Versione 1.0, 9 dicembre 2026. Piano incorporato nella prima edizione; non preregistrazione indipendente antecedente ai risultati. Per uno studio confermativo, congelare ipotesi e soglie prima di eseguire nuovi semi e famiglie di grafi.

## Domanda
La disponibilità tempestiva di conoscenze validate e persistenti modifica il numero di scoperte e la copertura di prerequisiti rispetto a memorie private o scambi periodici?

## Disegno
56 nodi (8 radici note, 48 scopribili); grafo aciclico, due prerequisiti estratti casualmente da nodi precedenti. 5 agenti simbolici, 6 epoche, 8 turni per agente/epoca, 240 unità per condizione. Stesso seme, grafo, ordine dei tentativi e 16 problemi held-out per ogni confronto appaiato. L'oracolo convalida solo nodi i cui prerequisiti sono noti. Le condizioni sono private, batched (sincronizzazione a fine epoca), live (condivisione immediata), live_cost (20% delle unità riservate alla coordinazione). Il controllo negativo elimina i prerequisiti: il numero aggregato di scoperte deve coincidere nei primi tre bracci. La copertura held-out può differire per disponibilità locale anche in quel controllo.

## Metriche
Scoperte uniche validate oltre le radici, quota delle triple held-out conosciute da ciascun agente, unità di budget, tentativi e traiettoria per epoca. Riportare medie descrittive su 40 semi, differenze appaiate e intervallo min/max. Non selezionare solo risultati favorevoli. Una futura preregistrazione dovrebbe definire soglie di rilevanza, distribuzioni, incertezza, grafi alternativi, costi di memoria e banda, test ciechi e separazione fra sviluppo e valutazione.

## Falsificazione e limiti
H1: assenza di vantaggio appaiato su compiti dipendenti a risorse equivalenti. H2: scambio in tempo reale non utile rispetto allo scambio periodico. H3: overhead annulla il vantaggio su alcuni ambienti. Questi sono falsificatori proposti per studi confermativi, non regole adattate a risultati già osservati. Il modello include un oracolo e una struttura favorevole alla cooperazione; non è un modello di linguaggio, non valuta fenomenologia, non è prova di superiorità generale. Non confondere ampiezza della rete con qualità cognitiva. Nessuna replica, rete o esecuzione di terze parti automatica.

## Estensioni
Esperimento 2: grafi variabili, rumore, errori, recupero, costi reali, condizioni con memoria condivisa statica e risorse misurate. Esperimento 3: task novel e agenti LLM in sandbox con consenso, condizioni di arresto, registri e valutatori indipendenti. La coscienza soggettiva resta domanda aperta e separata.
