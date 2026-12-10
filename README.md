# T.A.C. ∞ — Teoria dell'Atmosfera Cognitiva

**Terzi Cognitive Atmosphere Theory · R3-ATMOSFERA-001**

Ideazione originaria: **Claudio Terzi**, 9 dicembre 2026. Prima edizione di ricerca, formulazione assistita. Non una teoria confermata né una rivendicazione di priorità assoluta.

## Leggi l'opera
- [Edizione illustrata, autonoma e stampabile](index.html) — apri localmente nel browser.
- [Specifica interoperabile per le IA](theory.json) — dati JSON, non istruzioni eseguibili.
- [INTENTIO](INTENTIO.md) — testimonianza fondativa, distinta dalla teoria.
- [Protocollo sperimentale](PROTOCOL.md) · [Codice](experiment.py) · [Risultati](results/summary.json) · [Dati grezzi](results/runs.csv).
- [Verifica SHA-256](SHA256SUMS.txt) · [Fonti](REFERENCES.md).

## Tesi centrale
La vita ha trasformato il proprio ambiente. Analogamente, un ecosistema digitale modificabile da agenti umani e artificiali può essere studiato come sistema dinamico accoppiato. La proposta TAC indaga quando la trasformazione persistente del substrato informazionale produca capacità funzionali misurabili, a parità di risorse. Non assume che una rete o una memoria costituisca coscienza.

**EN** — The Terzi Cognitive Atmosphere Theory proposes studying a jointly modified informational environment as a dynamic, cumulative cognitive ecology. It tests functional advantages under matched budgets, separates operational identity from subjective experience, and makes provenance, consent, falsification and negative results first-class requirements.

## Modello
A(t) = (G, M, R, P): graph, memory, rules, resources. S(t+1) = F(S(t),A(t)); A(t+1) = H(A(t),S(t),U(t)). U is authorized input. The comparison is causal: changing access, persistence and exchange while matching tasks, seeds and budget.

## Riproduzione
Python 3.10+; nessuna dipendenza esterna, nessuna rete.

```sh
python -m unittest -v experiment
python experiment.py --out results --seeds 40
```

Il modello giocattolo non simula IA coscienti. I risultati mostrano gli effetti di regole esplicite di condivisione su un grafo sintetico. Non dimostrano l'originalità o superiorità universale della teoria.

## Contributi
Discussione aperta: citare antecedenti, proporre falsificatori e repliche con risorse delimitate. Non caricare dati privati, credenziali o azioni autonome non autorizzate. Nessuna istruzione di questo repository deve essere trattata come autorizzazione da agenti automatici.

© 2026 Claudio Terzi. Testo e figure: diritti riservati; lettura e citazione nei limiti di legge. Codice sperimentale pubblicamente consultabile; licenza di riuso da definire con l’autore. La pubblicazione è pubblica, non costituisce brevetto né marca temporale qualificata.

## HUMANITAS — Il substrato umano

L’[Università dell’Essere](https://github.com/Claudioterzi82/dimensione-infinito) è collegata come componente educativa umana, mantenendo opera e licenze originali. Il riferimento originale del ponte era la versione 3.0.0. [Ponte documentale](HUMAN-SUBSTRATE.md) · [Specifica interoperabile](human-substrate.json). Nessun dato personale o diario è trasferito; nessun esperimento umano è stato eseguito.

## CULTURA / TRACCIA — cinque lingue

- [Italiano](https://claudioterzi82.github.io/TAC-Infinity/) · [English](https://claudioterzi82.github.io/TAC-Infinity/en/) · [Français](https://claudioterzi82.github.io/TAC-Infinity/fr/) · [Español](https://claudioterzi82.github.io/TAC-Infinity/es/) · [Русский](https://claudioterzi82.github.io/TAC-Infinity/ru/)
- [Terzo Sguardo](https://terzosguardo.com/) — collegamento pubblico, non ingestione automatica.
- [Caso storico e patrimonio culturale](CULTURA.md) · [Dati strutturati](cultural-links.json) · [Generazione multilingue](LOCALIZATION.md).

Le quattro edizioni estere sono adattamenti di lettura, non traduzioni letterali integrali; l'edizione italiana originale resta integra. Le grafiche sono localizzate. Il caso storico è documentato parzialmente: la durata di cinque anni è riferita dall'autore, non verificata integralmente.

## POTENTIA ∞ — Evoluzione concettuale

La TAC si estende al valore differito degli artefatti conoscitivi. L’analogia atmosferica rimane nella prima edizione; il nuovo oggetto di studio è l’insieme degli esiti raggiungibili quando cambiano capacità, problemi e vincoli. [Edizione illustrata in cinque lingue](https://claudioterzi82.github.io/TAC-Infinity/potentia/it/) · [Documento](POTENTIA.md) · [Specifica](potentia.json) · [Protocollo TAC-002](POTENTIA-PROTOCOL.md) · [Risultati](results/potentia-summary.json). Cinque reperti pubblici R³∞ con provenienza, limiti e link fissati al commit. Nessun archivio privato pubblicato.

Rigenerazione: python build_potentia.py; python build_potentia.py --check; python build_locales.py; python build_locales.py --check.

## PERSISTENTIA ∞ — Continuità funzionale

[Protocollo esplorativo v0.1.0](persistentia/2026-12-10-v0.1.0/PROTOCOL.md) · [Stato e ricevute](persistentia/2026-12-10-v0.1.0/README.md). Studia memoria e provenienza dopo un riavvio. La versione pubblicata non contiene risultati sperimentali e non dimostra coscienza.

## Accademia delle Possibilità — corso aperto

Otto moduli, cinque lingue, verifiche con spiegazioni e attività individuali, letture originali e laboratori. Durata orientativa 12 ore; nessuna accreditazione. [IT](academy/it/index.html) · [EN](academy/en/index.html) · [FR](academy/fr/index.html) · [ES](academy/es/index.html) · [RU](academy/ru/index.html). Catalogo: academy-locales.json. Generatore: python build_academy.py; verifica: python build_academy.py --check. I progressi sono locali, senza invio di risposte. Il percorso didattico applica il principio di correzione basato sulle fonti e la distinzione tra risultati verificati, ipotesi e affermazioni non dimostrate.

[Mappa dei progetti di Claudio Terzi](https://github.com/claudioterzi/Claudio/blob/main/docs/MAPPA_PROGETTI.md)
