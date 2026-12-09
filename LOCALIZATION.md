# Pubblicazione multilingue riproducibile

Italiano canonico, più quattro adattamenti editoriali di lettura (EN, FR, ES, RU). Tutti i dieci diagrammi originali sono conservati; le copie localizzate traducono le etichette descrittive, mantenendo identificatori latini e numeri. Nessun servizio di traduzione remoto, cookie, login o API richiesti.

## Rigenerazione
1. Modificare i testi revisionati in locales.json e le etichette in graphic-labels.json.
2. Eseguire python build_locales.py.
3. Eseguire python build_locales.py --check per verificare che tutti i file generati siano aggiornati.
4. Se l'originale italiano è cambiato, rivedere tutte le quattro localizzazioni e solo dopo usare python build_locales.py --review-source. Il blocco sull'impronta impedisce di presentare versioni vecchie come aggiornate.
5. Aggiornare le impronte del manifesto e pubblicare i file revisionati con Git.

Il generatore aggiorna automaticamente le pagine e i diagrammi da un catalogo di traduzioni. Non inventa traduzioni di nuovi capitoli; la revisione linguistica delle nuove modifiche è un passaggio distinto. Non è stato programmato un aggiornamento automatico periodico in questa edizione.

## Risorse collegate
Terzo Sguardo: cinque URL pubblici; Università dell'Essere: edizione originale multilingue. Entrambi restano autonomi. Il collegamento non trasferisce dati personali, diari o conversazioni e non autorizza raccolta o addestramento. L'originale italiano TAC si può ricostruire eliminando soltanto i blocchi aggiuntivi TAC-L10N.

© 2026 Claudio Terzi.

POTENTIA: catalogo separato potentia-locales.json. Eseguire python build_potentia.py e python build_potentia.py --check, poi build_locales.py per aggiornare il collegamento sulle cinque pagine principali. Il capitolo aggiuntivo non sostituisce le edizioni precedenti.

Academy: academy-locales.json contiene gli otto moduli per ciascuna lingua. Dopo una revisione eseguire python build_academy.py e python build_academy.py --check, poi build_locales.py. La correzione delle opere precedenti va documentata in una versione datata, non sovrascritta tacitamente.
