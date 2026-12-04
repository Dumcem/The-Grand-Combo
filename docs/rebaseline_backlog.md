# Registro della re-baseline

## Scopo e uso

Durante la re-baseline, i difetti scoperti incidentalmente vengono registrati e classificati. Si interviene immediatamente soltanto quando compromettono il lavoro corrente, l’integrità della baseline o una verifica necessaria per procedere. Gli altri vengono rinviati al workstream appropriato.

I target del fork sono **Victoria II 3.04** e [il checkpoint Alice Dumcem adottato](#alice-task-09), secondo [AGENTS.md](../AGENTS.md#project-alice-compatibility-policy). Alice ufficiale 1.3.0 è un riferimento storico e tecnico. «Entrambe» indica il core e il profilo core + Timeline. L’evidenza del triage storico proviene dal secondo profilo e descrive Alice 1.3.0. Per i file core condivisi, «entrambe» descrive la presenza dei dati. Frequenza ed esiti del core e parità con Victoria II richiedono riscontri specifici nelle singole voci. «Dati» indica una causa nei dati TGC, potenzialmente condivisa dai motori. «Motore» indica un limite verificato di Alice. «Misto» indica un’interazione fra i due.

## Criteri

| Dimensione | Valori e significato |
| --- | --- |
| Gravità | **Alta** se si perde una parte sostanziale del contenuto, si altera una condizione importante o si interrompe una campagna. **Media** per un effetto funzionale circoscritto. **Bassa** per presentazione, diagnostica o conseguenza limitata. **Da stimare** se manca evidenza sull’impatto. |
| Blocco | **Sì** se esiste un’attività corrente o una verifica necessaria già impedita. **Condizionale** se una prova futura specifica può essere impedita. **No** se il lavoro corrente può proseguire. Una gravità alta può avere blocco No. |
| Priorità | **P1** alla prima occasione nel workstream indicato, per impatto provato o verifica necessaria. **P2** al ritorno nel workstream, con dipendenze o rischio da valutare. **P3** opportunistica. Un P1 con blocco No rimane in coda. Il numero di messaggi misura la ricorrenza. |
| Stato | **Aperta**, **Mitigata**, **Rinviata**, **Registrata** per un comportamento informativo accertato, **Chiusa** con evidenza di risoluzione o decisione motivata. |
| Evidenza | **Sorgenti** equivale a SOURCE-LEVEL VERIFIED. **Dati** equivale a STATIC DATA VERIFIED. **Runtime** richiede osservazione riproducibile del comportamento indicato. **Aperta** equivale a UNRESOLVED. |
| Classe Task 37 | **A** perdita funzionale dimostrata, **B** possibile incompatibilità, **C** problema di contenuto, **D** differenza d’implementazione, **E** diagnostico senza impatto ordinario accertato, **F** indeterminato. |

**Perimetro dei contributi a Project Alice.** Il programma mira a
ripristinare funzionalità di Victoria II usate da TGC, correggere
difetti del motore con conseguenze concrete sulla mod, eliminare
workaround TGC ormai superflui e migliorare in modo significativo
la simulazione di TGC. La manutenzione generale del motore è fuori
perimetro. Le anomalie rilevate incidentalmente restano documentate
con il relativo grado di evidenza.

## Indice

| Area | Voci |
| --- | --- |
| [Ordini di battaglia e storia](#ordini-di-battaglia-e-storia) | OOB_NO_POP, OOB_OWNER, OOB_SHARED_BARODA, OOB_SEARCH, KENESARY_TITLE, PROVINCE_NAMES, DEAD_OOB, INVALID_HISTORY |
| [Eventi, decisioni e mappa](#eventi-decisioni-e-mappa) | OPTIONS_AID, OPTIONS_CANAL, CANAL_CONTROL, BATTLE_EVENT, EVENT_REF, USS_VICTORY_SCOPE, MEX_RECONQUEST_NOTIFY, LITERACY, REG_MOD, SANTA_MOD, EVENT_ORPHAN, EVENT_DEBUG, EVENT_MILITARY, MILITARY_HIRE_PAYMENT, PICTURE, EMPTY_ALLOW, FACTORY_STATE, CARRINGTON_SCHEDULING, CARRINGTON_RECIPIENTS, GREAT_WAR_ALLIANCE, LTU_CORE_CLEANUP, PETROGRAD_LEGACY, PETROGRAD_NAME_STATE, GOLD_RUSH_SCOPE, GOLD_RUSH_TEXT |
| [Ricerca, economia e unità](#ricerca-economia-e-unità) | TECH_AI, SCHOOL, TEXTILE, NAV_ORG, BLOCKADE, NAV_ATTR, UNIT_BASKET, UNIT_MORALE, UNIT_REINF, UNIT_STRENGTH, UNIT_WEIGHT, STEAM, ARTILLERY |
| [Workaround navali](#workaround-navali) | SUB_AI_GP, SUB_AI_SP, SUB_FRA, SUB_SWE, SUB_FISH, SUB_BEIYANG, SUB_EIC, SUB_JAP, SUB_RUS |
| [Questioni rinviate](#questioni-rinviate) | NAVAL_AI, NAVAL_TIMING, ALICE_REMAINING, BALANCE, CRASH_1949, [SCENARIO_CHECKSUM](#scenario_checksum) |
| [Verifiche runtime](#verifiche-runtime) | Profili installati, JIT Alice, salvataggi, Loader e prestazioni |
| [Manutenzione e chiusura](#manutenzione-e-chiusura) | Regole per aggiornamenti, revisioni del motore e chiusura |

## Ripresa della campagna

Il checkpoint di partenza è `a9f8dd674`. Le correzioni consolidate
comprendono USS, Carrington, LTU, FACTORY_STATE, Chunnel, unione polacca,
Direct Immigration, Apocalypse e i due difetti del modello di audit 1966.
La ripresa da `c8c5a1bfe` ha completato negli script l'inaugurazione
del Chunnel, corretto il prerequisito di ricerca Alice nell'audit 1966
e circoscritto i consumatori 3.04 di `limit_per_port` e `priority`.
La ripresa da `8cb7dd337` ha riconciliato LTU, ripristinato due
descrizioni archeologiche, verificato il conteggio navale inclusivo della
coda e isolato la formula 3.04 all'accodamento. I sei profili risolvono
tutte le 340 chiavi letterali degli eventi archeologici. La ripresa da
`74e223cd1` ha risolto [OOB_SHARED_BARODA](#oob_shared_baroda--eserciti-iniziali-ricavati-da-un-oob-condiviso)
e ha consolidato la politica permanente per Alice. La regressione
Baroda passa nei sei profili e il drift Core–Timeline dà 0 FAIL e 0 WARN
in entrambe le direzioni. Le storie del 1836 sono fuori dal ruleset 1966.
Non sono state generate nuove fixture runtime. Verificare sempre la
punta e la working tree alla ripresa.

Al checkpoint `8cb7dd337` il validatore 1966 passa su 25 aree e 300 occorrenze tecnologiche.
L'audit riporta 0 FAIL, 1.828 WARN e 2.972 INFO. Passano 129 test
1966 e le quattro regressioni Chunnel sui profili effettivi.
Drift Core e Timeline rispetto a `c8c5a1bfe` con 0 FAIL e 0 WARN in
entrambi i sensi. La suite completa di deployment simulato del
checkpoint precedente resta [senza esito](deployment/runtime_lab_matrix.md).
Le composizioni sono verificate staticamente. Lo scenario Alice con la
nuova coda resta senza riscontro runtime.

| Gruppo del mandato | Stato e punto di ripresa |
| --- | --- |
| 3 | [Petrograd](#petrograd_legacy--premi-già-riscossi-nei-salvataggi-storici) conserva le guardie una tantum. [Gold Rush](#gold_rush_scope--proprietà-divisa-e-trasferimenti-durante-la-corsa-alloro) conserva la politica territoriale attuale. Riaprire con una decisione o un riscontro nuovo sui salvataggi. |
| 4 | [Carrington](#carrington_scheduling--annuncio-storico-del-settembre-1859) consolidato. [Anatolia](#anatolia--perimetro-di-500291-e-verifiche-runtime) ha perimetro approvato e guardie consolidate. Vassallaggio e destinazioni approvati e verificati staticamente. Restano gli esiti runtime indicati nella scheda. |
| 5 | [Contratti Loader](deployment/script_extender_profile.md#contratti-dei-consumatori) riesaminati. Un residuo richiede il termine ottomano esatto. Legare la chiusura alla firma richiede un segnale dal plugin. |
| 6 | [Migrazione](upstream_delta_register.md#eccezioni-di-contenuto-e-condizioni-di-riesame) e [TECH_AI](#tech_ai--condizione-ai-nel-contesto-errato) conservano i limiti indicati. [CANAL_CONTROL](#canal_control--controllo-marittimo-degli-attraversamenti) è chiusa con equivalenza funzionale verificata staticamente nelle condizioni esaminate. La durata dei lavori, il flag di trattativa del Chunnel e la pulizia Direct Immigration sono corretti. CHUNNEL_NEGOTIATED_COMPLETION implementata e verificata staticamente sui due motori. |
| 7 | [LTU](#ltu_core_cleanup--ordine-della-pulizia-sic-e-pap) e [FACTORY_STATE](#factory_state--presenza-di-fabbriche-nello-stato) consolidati. [NAVAL_TIMING e NAVAL_AI](#questioni-rinviate) richiedono obiettivi e confronti effettivi. |
| 8 | [Intersezioni dei submod](deployment/local_deployment.md#optional-component-overlaps) inventariate. Il JIT e le prestazioni restano alle [verifiche runtime](#verifiche-runtime). |
| 9–11 | I consumatori e i limiti sono nelle [schede unità e Marina](#ricerca-economia-e-unità) e in [ALICE_REMAINING](#questioni-rinviate). I valori ignorati non vanno spostati in uno scope più ampio senza provarne equivalenza e conseguenze. |
| 12–13 | [Guardie SUB_*](#workaround-navali) e [riscontri OOB](#ordini-di-battaglia-e-storia). Controlli di cassa SUB_AI_AFFORDABILITY applicati all'ingresso e all'esecuzione. Il ripristino successivo su Dumcem è registrato nel Task 10B. Gli eserciti condivisi di Baroda sono corretti. Per le altre esclusioni OOB servono riscontri storici mirati. |
| 14 | [EVENT_ORPHAN](event_orphan_review.md#inventario). Unione polacca corretta. Ripristinate due descrizioni archeologiche presenti upstream. Gli ingressi dubbi e i segnaposto conservano le condizioni di riesame per ID. |
| 15–17 | [BALANCE e CRASH_1949](#questioni-rinviate), [BATTLE_EVENT](#battle_event--catena-della-cattura-di-santa-anna). Modello di audit aggiornato e dispatch adottato su Dumcem. Restano obiettivi numerici fondati su ruoli misurabili e una fixture identificabile a ridosso dell'arresto. Il Task 12 chiude il contratto della cattura. |

### Chiusura della campagna autonoma

La tabella fotografa la chiusura del mandato autonomo con Alice 1.3.0 e
Victoria II 3.04. L'[adozione successiva di Dumcem](#alice-task-09) e
la [chiusura di CANAL_CONTROL](#canal_control--controllo-marittimo-degli-attraversamenti)
aggiornano lo stato operativo. Gli esiti e i limiti del mandato restano nelle schede.

| Stato | Esito e condizione di ripresa |
| --- | --- |
| Risolti nel fork | Spartizione USS, Carrington, pulizia LTU, Anatolia B/C e deportazione, controllo di cassa navale, notifiche MEX, inaugurazione Chunnel, Baroda, localizzazioni archeologiche e correzioni dimostrate nell'audit 1966. Lo stato tecnico specifica la copertura statica e i casi di salvataggio. |
| Mitigati sulla baseline | Overlay fabbriche e opzioni evento, guardie SUB_* e casi OOB conservati con le capacità correnti. Riesaminare il ritiro dopo una revisione adottata e una verifica del comportamento protetto. |
| Affrontabili con mandati mirati | Compatibilità motore di `limit_per_port`, ripiego navale IA, predicato fabbriche e consegna `sub_unit` navale. Queste correzioni e gli aggiornamenti upstream per opzioni, OOB e logistica sono ora nel [checkpoint adottato](#alice-task-09). Il perimetro e i controlli sono nelle rispettive schede. |
| Rinviati per decisione a quel checkpoint | L'autorità di chiusura dei canali e il contratto Santa Anna sono stati chiusi successivamente. Restano i rami archeologici economici e concorrenza, l'opzione D Anatolia se TUR è riemersa, gli obiettivi misurabili del bilanciamento e l'attivazione dei valori oggi inerti. |
| Rinviati per evidenza o supporto | Crash 1949, JIT Windows e residui runtime hanno condizioni specifiche nelle schede. Lo smembramento Loader richiede i termini ottomani o una fixture equivalente e un segnale applicativo se la chiusura deve seguire la firma. Restano aperti gli OOB che richiedono evidenza storica e i campi che richiedono un consumatore di motore. |

## Provenienza della diagnostica Alice

Il [checkpoint Task 36](https://github.com/Dumcem/The-Grand-Combo/commit/8ccb9326db0bbeef603b17405a9bf84e6e2abe7b) ha generato e caricato fino alla schermata iniziale lo scenario con avvio 1836, profilo core + Timeline. Il Task 37 ha ricondotto **197 errori non fatali e 314 warning**, 466 dal core e 45 dalla Timeline, a **31 gruppi**. Il catalogo locale conserva per ogni occorrenza messaggio, riga del log, file effettivo e ambito. I 197/314 sono storici. La [riconciliazione](upstream_reconciliation.md#evidenza-runtime-e-di-recupero) registra anche i conteggi del successivo checkpoint a `864c81fe8`. Il caricamento costituisce evidenza runtime per lo scenario. Le singole meccaniche conservano il grado di evidenza indicato sotto.

I riferimenti `log` indicano righe fisiche, a partire da 1 e con le intestazioni incluse, di `scenario_errors.txt` del Task 36, SHA-256 `be28104b020207a61e2749cb9038d7e7847020089a0bf1051ff9d6e7b4cc9a9d`. Gli intervalli sono inclusivi. Ogni occorrenza appartiene a una scheda. Una rigenerazione può produrre ordine o numeri diversi. Per confrontarla usare firma, file, ID o ambito della scheda, mantenendo il riferimento al log storico.

Le 31 schede del triage storico hanno **blocco No per la re-baseline corrente** e sono **Aperte**, salvo indicazione diversa. L’assenza di una guardia documentata indica che la scheda non registra un workaround. Il riscontro di un impedimento concreto impone di registrare l’attività interessata e la prova prima di cambiare il blocco. La mitigazione di un’altra voce non modifica questo criterio.

## Ordini di battaglia e storia

Il caricatore di Alice 1.3.0 cerca un POP soldato per ogni reggimento nazionale. Elimina i reggimenti rimasti senza sorgente prima della serializzazione. OOB_NO_POP e OOB_OWNER costituiscono **135 esclusioni** distinte. OOB_SEARCH registra anche i tentativi falliti di OOB_NO_POP.

### OOB_NO_POP — Reggimenti privi di POP soldato

**A · Alta · P1 · Sorgenti · Misto · Entrambe.** 57 reggimenti senza una sorgente idonea vengono eliminati al caricamento. I 57 warning corrispondenti sono in OOB_SEARCH e rappresentano gli stessi reggimenti.

**Classificazione statica al 1° gennaio 1836.** Le 57 esclusioni sono riprodotte con i dati TGC. Tutte le origini `home` appartengono al paese dell’OOB e contengono POP soldati. Per queste esclusioni la ricostruzione non rileva errori di parsing, POP mancanti o proprietà iniziali incompatibili.

| Gruppo | Reggimenti | Causa |
| --- | ---: | --- |
| A | 37 | Nessun POP soldato nelle province possedute raggiunge individualmente il minimo. |
| B | 8 | I POP soldati dell’origine sono sotto soglia e i posti disponibili altrove sono già occupati. |
| C | 12 | Almeno un POP soldato dell’origine raggiunge il minimo, ma i posti disponibili nell’intero paese sono già occupati. |

Con i parametri TGC, Alice richiede almeno 1.000 soldati per singolo POP. Per un POP idoneo la capacità OOB è `floor(size / 2000) + 1`, al netto dei reggimenti e delle costruzioni già associati. La ricerca d’origine precede quella nelle altre province possedute. [POP del 1836](../TGC/history/pops/1836.1.1) · [Storie provinciali](../TGC/history/provinces) · [Parametri TGC](../TGC/common/defines.lua#L138) · [Ricerca OOB](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/military/military_templates.hpp#L58-L74) · [Capacità](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/military/military.cpp#L1264-L1277)

**Confronto Alice.** Alice ufficiale **1.3.0** include già la ricerca alternativa e il controllo di capacità della PR #2082. Nel `main` esaminato a `42adaf79c0115e261a87fa5f08e2dff28ad24bc4` persistono soglia, controllo di capacità e rimozione dei reggimenti senza sorgente. Il codice prevede ancora **0/1 per LAN, 0/1 per MNC e 4/6 per BIK**. Le storie nazionali dei tre paesi puntano già ai rispettivi OOB, quindi il caricamento per direttiva introdotto da #2241 seleziona gli stessi file. Il fallimento della ricerca diventa un warning. La riduzione del numero di errori può avvenire senza recuperare alcun reparto. [PR #2082](https://github.com/schombert/Project-Alice/pull/2082/files) · [PR #2241](https://github.com/schombert/Project-Alice/pull/2241/files) · [Associazione in main](https://github.com/schombert/Project-Alice/blob/42adaf79c0115e261a87fa5f08e2dff28ad24bc4/src/parsing/parsers_declarations.cpp#L2581-L2639) · [Rimozione in main](https://github.com/schombert/Project-Alice/blob/42adaf79c0115e261a87fa5f08e2dff28ad24bc4/src/gamestate/system_state.cpp#L3273-L3278)

**Victoria II 3.04 originale, caso Monaco.** L’analisi statica ha usato `v2game.exe`, SHA-256 `62d48c204364dd706584777c2e2b3c7ab3c5f1dd0170872554943575d53d6648`. Il caricatore crea la `Compagnie des Carabiniers` (tipo `guard`, `home = 3251`), applica il minimo e scarta il solo POP soldato disponibile, di dimensione 50. Inserisce comunque il reparto nella lista dell’armata senza sorgente. [OOB Monaco](../TGC/history/units/MNC_oob.txt#L9) · [POP Monaco](../TGC/history/pops/1836.1.1/ANewNation.txt#L18) · [Identificazione del binario 3.04](https://github.com/maxioten/Victoria2-Reverse-Engineering/blob/main/Engine/script-execution-boundaries.md)

Indirizzi virtuali per riprendere la verifica sullo stesso binario, con base `0x00400000`.

- `0x005BE630` cerca il POP sorgente. Il ramo `0x005BE9BA–0x005BEA4F` tratta il fallimento dell’associazione.
- `0x005C6F90` chiama `0x005CB1D0`, che inserisce il reparto nella lista dell’armata.
- `0x00662010` include la finalizzazione delle formazioni. Il ciclo a `0x00662AE9–0x00662B37` percorre la lista dei reggimenti senza leggere il campo sorgente. La richiesta di transizione alla sessione avviene a `0x0066908A`, prima di ulteriori chiamate. [Finalizzazione](https://github.com/maxioten/Victoria2-Reverse-Engineering/blob/main/Engine/loading-initialization.md) · [Confine della sessione giocabile](https://github.com/maxioten/Victoria2-Reverse-Engineering/blob/main/Engine/native-ui-and-frontend.md)
- `0x0068A900` può distaccare e distruggere un reggimento tramite il suo distruttore virtuale. `0x0068AA10` può distaccare e distruggere i reparti durante la distruzione di un’armata. La traccia non collega queste procedure all’assenza di sorgente di Monaco durante l’avvio. Le chiamate indirette irrisolte lasciano aperte cancellazione e riassegnazione.

**Riscontro in quattro salvataggi sintetici.** I salvataggi del 3 gennaio 1836 al checkpoint `3c3be0d63` conservano il reparto monegasco associato al POP soldato di dimensione 50 in 3251. L'ID POP 4 di tipo 46 risolve univocamente nei dati delle quattro fixture. Gli hash coincidono con i manifest dei Task 14 e 15. L'esito dimostra che il reparto è presente nello stato giocabile salvato e che l'assenza iniziale di sorgente non vale necessariamente dopo l'avvio. Il momento della riassegnazione prima del 3 gennaio resta indeterminato. Il riscontro riguarda Monaco e non si estende ai 57 casi. Restano aperte l'attribuzione delle esclusioni Alice e la verifica storica dei casi distinti. [Fixture 3.04](deployment/runtime_lab_operations.md#controllo-della-configurazione-grafica) · [Fixture Loader](deployment/runtime_lab_operations.md#risultati-loader)

**Archivio locale del progetto.** Il log Task 36 è conservato in `task36-checkpoint/new-scenario-errors.txt` con l’impronta riportata in [Provenienza](#provenienza-della-diagnostica-alice). Il catalogo Task 37 `task37-triage/occorrenze.csv` (SHA-256 `4c61810f8242100f00cd87a635b1f6730a97584d437ec514d0114d8e7c851be5`) risolve ciascun caso per file OOB e riga di `home`. In `task45-checkpoint/new-scenario-errors.txt`, al checkpoint `cebfc8c9`, coincidono le firme dei 57 errori OOB_NO_POP, dei 78 warning OOB_OWNER e dei 140 warning OOB_SEARCH.

**Traccia.** 57 errori e 0 warning. Log 145–201. [Ordini di battaglia](../TGC/history/units), 39 file · [AGC_oob.txt](../TGC/history/units/AGC_oob.txt#L7) · [Alice · parsers_declarations.cpp](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/parsing/parsers_declarations.cpp#L2484-L2513) · [Alice · system_state.cpp](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/gamestate/system_state.cpp#L3510-L3517)

### OOB_OWNER — Provincia d’origine sotto altro proprietario

**A · Alta · P1 · Sorgenti · Misto · Entrambe.** 78 reggimenti distinti da OOB_NO_POP restano senza sorgente e vengono eliminati. Alice salta la ricerca alternativa in questo ramo.

Ordini di battaglia e confini. Riesaminare quando si possono verificare proprietà, data e intenti dello schieramento. Il ripristino richiede di preservare il ruolo storico.

**Alice dopo 1.3.0.** Il commit `9e662b23b8e17d016d7f0c3f48df436a8ddf5dca`, integrato con #2241, aggiunge la ricerca nelle province possedute dal paese dell’armata quando il proprietario di `home` è diverso, anche se la provincia è senza proprietario. Il warning di proprietà rimane. Lo stesso ramo è presente nel `main` esaminato a `42adaf79c0115e261a87fa5f08e2dff28ad24bc4`. La scheda resta aperta per i casi residui. La compatibilità con 1.3.0 apparteneva alla politica allora vigente. [Release 1.3.0](https://github.com/schombert/Project-Alice/releases/tag/v1.3.0) · [Commit Alice](https://github.com/schombert/Project-Alice/commit/9e662b23b8e17d016d7f0c3f48df436a8ddf5dca) · [PR #2241](https://github.com/schombert/Project-Alice/pull/2241/files) · [Ramo in main](https://github.com/schombert/Project-Alice/blob/42adaf79c0115e261a87fa5f08e2dff28ad24bc4/src/parsing/parsers_declarations.cpp#L2581-L2639)

**Simulazione statica al 1° gennaio 1836.** Dei 78 casi storici, **64 recuperati e 14 ancora esclusi**. Gaza e Kazakhstan rappresentano i due casi senza capacità nazionale idonea. Negli altri dodici casi i posti sono già occupati. Nessuno dei sette OOB_NO_POP storici nei paesi sovrapposti viene recuperato. Tre reparti già conservati perdono la sorgente a Kokand, per un **guadagno netto di +61** e **284 → 345** reggimenti conservati nei 38 paesi esaminati. Il totale riguarda la simulazione del fallback nel campione. Il caricamento di una build completa di `main` resta senza verifica runtime. [Archivio dei Task 36, 37 e 45](#oob_no_pop--reggimenti-privi-di-pop-soldato) · [POP del 1836](../TGC/history/pops/1836.1.1) · [Storie provinciali](../TGC/history/provinces) · [Ricerca OOB](https://github.com/schombert/Project-Alice/blob/42adaf79c0115e261a87fa5f08e2dff28ad24bc4/src/military/military_templates.hpp#L302-L316) · [Capacità per POP](https://github.com/schombert/Project-Alice/blob/42adaf79c0115e261a87fa5f08e2dff28ad24bc4/src/military/military.cpp#L1373-L1384)

La simulazione segue l’ordine dei reggimenti nei file OOB e scala i posti dei singoli POP dopo ogni assegnazione. Con il fallback, a parità di capacità nazionale e sequenza OOB, l’ordine di iterazione delle province può cambiare il POP associato lasciando invariato l’insieme dei reparti conservati. I log storici identificano i reggimenti per file e riga di `home`. L’identità del POP scelto resta da osservare dove l’ordine effettivo incide.

**Esclusioni residue nella simulazione.** Le righe `home` si riferiscono al file `TGC/history/units/<TAG>_oob.txt`. Le colonne delle righe sono in ordine corrispondente.

| TAG | Righe `home` | Righe Task 36 | Causa nel fallback |
| --- | --- | --- | --- |
| CHH | 12, 17 | 323, 324 | Posti già occupati |
| GAZ | 45 | 357 | Zero posti nazionali idonei |
| GRE | 72 | 367 | Posti già occupati |
| HDJ | 26 | 371 | Posti già occupati |
| KAG | 20 | 380 | Posti già occupati |
| KAL | 29, 34, 39, 44, 49, 54 | 381–386 | Posti già occupati |
| KAZ | 7 | 387 | Zero posti nazionali idonei |
| LUA | 12 | 404 | Posti già occupati |

I **64 recuperi** corrispondono a tutte le altre righe della Traccia OOB_OWNER qui sotto. Nel catalogo Task 37, filtrare `gruppo = OOB_OWNER` e sottrarre le 14 `riga_log` della tabella. Le colonne `file` e `riga_file` identificano ogni recupero. I tre reparti spiazzati a Kokand appartengono allo schieramento già conservato in 1.3.0 e sono censiti separatamente.

**Kokand.** Il fallback recupera i quattro irregolari alle righe 10, 15, 20 e 41. I primi sei reparti occupano tutti i posti disponibili. Perdono la sorgente la 6th Brigade e la 7th Brigade (`irregular`, `home = 1203`, righe 46 e 51) e la 2nd Brigade della seconda armata (`cavalry`, `home = 1195`, riga 57). Nella simulazione il totale passa da cinque a sei. [OOB Kokand](../TGC/history/units/KOK_oob.txt#L5)

**Interpretazione storica di Kokand.** Le fonti rendono plausibili forze miste e forme diverse di reclutamento. Non attestano la numerazione o gli effettivi dei singoli reparti TGC e non dimostrano che la composizione simulata sia più fedele. Le origini da Bishkek e Naryn rimangono plausibili: la presenza e il controllo militari nella regione possono divergere dalla sovranità provinciale rappresentata nel gioco. Conservare i dati TGC finché emergano riscontri più precisi sul reclutamento e sullo schieramento dei reparti al 1836. [Khanato di Kokand, Encyclopaedia Iranica](https://www.iranicaonline.org/articles/kokand-khanate/)

**Gaza e Kazakhstan.** Sono i due casi già contati fra i 14 esclusi senza recupero. Gaza ha **zero posti POP idonei**. `Maputo Warriors` ha origine a `2049`, sotto proprietà e controllo `POR`, e l’armata è schierata a `2050`. I quattro irregolari con origine in territorio `GAZ` sono già censiti in [OOB_NO_POP](#oob_no_pop--reggimenti-privi-di-pop-soldato), log 160–163. Il massimo nazionale è 400 per POP soldato. A `2049` anche i POP da 400 e 250 sono sotto soglia. La presenza militare e tributaria di Gaza nella regione della baia non stabilisce la sovranità sull’intera provincia né la provenienza di questo reparto nel 1836. [OOB Gaza](../TGC/history/units/GAZ_oob.txt#L45) · [Storia di 2049](<../TGC/history/provinces/africa/2049 - Maputo.txt>) · [POP del Mozambico](../TGC/history/pops/1836.1.1/Mozambique.txt#L20) · [Ricerca sulla presenza di Gaza nella regione](https://newcontree.org.za/index.php/nc/article/view/247/986)

Kazakhstan ha **zero posti POP idonei**, con un POP soldato da 200 in ciascuna delle due province possedute, `1187` e `2606`. `Juz Cavalry` ha `home = 1185` e l’armata ha `location = 1185` già nell’import upstream `4e64f2e8f`, con la provincia allora assegnata a `KAZ`. I due riferimenti precedono il cambio di etichetta della mappa del 2020. Il bersaglio geografico è il poligono dello Shu descritto in [PROVINCE_NAMES](#province_names--denominazioni-provinciali-divergenti-per-lo-stesso-id). Il nome storico del file `Yasi` da solo non documenta uno schieramento a Turkestan. A `cf7ac8cf52` il proprietario e il controllore sono `XIN`, con l’OOB ancora puntato allo stesso ID. Anche il POP soldato di `1185` conta 200. Il disallineamento tra OOB e proprietà è confermato, mentre origine, schieramento e proprietà storicamente appropriati restano da dimostrare. [OOB Kazakhstan](../TGC/history/units/KAZ_oob.txt#L1) · [POP del Kazakhstan](../TGC/history/pops/1836.1.1/Kazakhstan.txt#L260) · [OOB nell’import upstream](https://github.com/The-Grand-Combination/The-Grand-Combo/blob/4e64f2e8fe55cef405118ca904bbb2f89b5bc47e/The-Grand-Combo/TGC/history/units/KAZ_oob.txt) · [Proprietà XIN in upstream](https://github.com/The-Grand-Combination/The-Grand-Combo/commit/cf7ac8cf525415b240820306adcb41fbfec4b2e3)

**Riscontro 3.04.** Nelle quattro fixture sintetiche del 3 gennaio, `Maputo Warriors` è associato al POP soldato 19629, di dimensione 400, nella provincia GAZ 2051. `Juz Cavalry` è associata al POP soldato 16796, di dimensione 200, nella provincia KAZ 1187. I due reparti sono presenti anche nei profili Loader. L'associazione finale usa quindi una provincia diversa da `home`, senza dimostrare il passaggio all'avvio che l'ha prodotta. Conservare proprietà, POP e schieramenti finché emergano riscontri sull'origine storica e un ripristino coerente in Alice. [Provenienza delle fixture](#oob_no_pop--reggimenti-privi-di-pop-soldato)

**Traccia.** 0 errori e 78 warning. Log 292–296, 300–301, 303, 306, 312–315, 323–324, 329, 334–341, 357, 367, 370–372, 375–376, 378–387, 394–398, 404, 406–411, 413–414, 419, 430–431, 433–436, 439–446, 459–461, 464–466, 487, 509. [Ordini di battaglia](../TGC/history/units), 38 file · [ABA_oob.txt](../TGC/history/units/ABA_oob.txt#L20) · [Alice · parsers_declarations.cpp](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/parsing/parsers_declarations.cpp#L2484-L2499) · [Alice · system_state.cpp](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/gamestate/system_state.cpp#L3510-L3517)

**Alice dopo 1.3.0 · correzione inclusa in Dumcem.** Il codice upstream conserva il fallback per origini sotto altro proprietario e carica anche gli OOB dalle direttive delle storie paese per il rispettivo titolare. Restano obbligatori POP idonei e posti liberi. Il Task 09 registra la scomparsa degli errori OOB della 1.3.0. Al riesame dei singoli casi restano da confrontare schema 1836, reparti recuperati e spiazzati, file dedicati e riferimenti condivisi. Forzare reparti senza POP o oltre capacità richiede un contratto su rinforzi e perdite. [Caricamento](https://github.com/schombert/Project-Alice/blob/ed7941d246198687d44ac07d4770eedfd2daecdf/src/gamestate/system_state.cpp#L3183-L3204) · [Fallback](https://github.com/schombert/Project-Alice/blob/ed7941d246198687d44ac07d4770eedfd2daecdf/src/parsing/parsers_declarations.cpp#L2581-L2639) · [Rimozione](https://github.com/schombert/Project-Alice/blob/ed7941d246198687d44ac07d4770eedfd2daecdf/src/gamestate/system_state.cpp#L3275-L3280)

### OOB_SHARED_BARODA — Eserciti iniziali ricavati da un OOB condiviso

**Approvata e implementata · verifica statica nei sei profili.** Il progetto conserva i sei reggimenti definiti nel file condiviso e li assegna per provincia d'origine. Le tre armate iniziano nelle rispettive capitali: Baroda (1295), Patan (1294) e Rajkot (1292). I sei reparti restano irregolari, con gli stessi nomi e `home`. Idar e Rajpipla usano file dedicati con un nome d'armata proprio. Dharampur non ha un OOB iniziale. POP, confini e definizioni di capacità restano quelli esistenti.

| Paese | Provincia posseduta, controllata e con core | Reparti | Posti iniziali Alice 1.3.0 |
| --- | ---: | ---: | ---: |
| BER · Baroda | 1295 | 3 | 8 |
| MAI · Idar | 1294 | 2 | 3 |
| RPP · Rajpipla | 1292 | 1 | 4 |
| SUR · Dharampur | 1296 | 0 | 2 |

Il modello usa il minimo di 1.000 per singolo POP soldato e `floor(size / 2000) + 1` per ciascun POP idoneo. La regressione verifica file effettivi, direttive, proprietà, schieramento, tipi, nomi, origini e capacità. In 3.04 ogni storia indirizza al proprio OOB. In Alice il prefisso di ciascun file identifica il medesimo paese. Core, Timeline, Loader e Alice selezionano gli stessi file pertinenti. La variazione si applica all'inizializzazione. Nessuna migrazione degli eserciti già salvati. Il nuovo scenario Alice e una nuova partita 3.04 restano fuori dall'evidenza raccolta. [Regressione](../tools/deploy/tests/test_alice_profile.py) · [Caricamento Alice](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/gamestate/system_state.cpp#L3297-L3348) · [Schema storia Alice](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/parsing/parser_defs.txt#L1223-L1251)

**Evidenza storica.** Upstream `2e4009812` copiò nelle tre nuove storie il riferimento e la capitale di Baroda. Un commit successivo corresse le capitali. Nelle quattro fixture 3.04 dei Task 14–15 al 3 gennaio 1836, con digest verificato, i quattro paesi avevano rispettivamente 2, 1, 3 e 3 reggimenti, tutti con la stessa armata a 1295. Alice caricava il template solo per BER e scartava le tre origini estere già conteggiate in OOB_OWNER. I sette reggimenti negli altri paesi restano fuori dalle 135 esclusioni registrate. Degli altri cinque riferimenti condivisi al 1836, quattro hanno un solo titolare territoriale e quello MAH punta a un OOB vuoto. [Provenienza fixture](#oob_no_pop--reggimenti-privi-di-pop-soldato) · [Commit originario](https://github.com/The-Grand-Combination/The-Grand-Combo/commit/2e4009812cd6c6d5322ce2fb6766d1688c446da5)

### OOB_SEARCH — Ricerca in un’altra provincia

**D · Media · P2 · Sorgenti · Motore · Entrambe.** 140 avvisi precedono la ricerca. In 83 casi Alice associa un POP altrove e in 57 ricade in OOB_NO_POP. Il cambio di sorgente può incidere sui rinforzi.

**Confronto dei log e dei salvataggi.** I 57 fallimenti dei 140 tentativi storici sono già rappresentati in OOB_NO_POP. Dopo la 1.3.0, `9e662b2` emette OOB_SEARCH soltanto dopo un’assegnazione alternativa riuscita nel ramo con `home` posseduta. In 3.04, `2. Taxiarchia Pezikou` (log 362, `home = 836`) compare nei quattro salvataggi sintetici del 3 gennaio con il POP soldato 11530, di dimensione 2.100, nella provincia greca 834. La ricerca di una provincia alternativa è quindi osservabile anche in 3.04. Le priorità dei due motori e gli altri casi restano distinti. [Diff Alice](https://github.com/schombert/Project-Alice/commit/9e662b23b8e17d016d7f0c3f48df436a8ddf5dca) · [Provenienza delle fixture](#oob_no_pop--reggimenti-privi-di-pop-soldato)

**Traccia.** 0 errori e 140 warning. Log 297–299, 302, 304–305, 307–311, 316–322, 325–328, 330–333, 342–356, 358–366, 368–369, 373–374, 377, 388–393, 399–403, 405, 412, 415–418, 420–429, 432, 437–438, 447–458, 462–463, 467–476, 478, 480–486, 488–508, 510–511. [Ordini di battaglia](../TGC/history/units), 70 file · [AFG_oob.txt](../TGC/history/units/AFG_oob.txt#L74) · [Alice · parsers_declarations.cpp](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/parsing/parsers_declarations.cpp#L2495-L2513) · [Alice · military_templates.hpp](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/military/military_templates.hpp#L58-L74)

### KENESARY_TITLE — Titolo di Kenesary nell’OOB del 1836

**Corretta e verificata staticamente · Bassa · P3 · Dati · Entrambe · Blocco No.** Riesame del 19 novembre 2026 sul fork `88cf2d385`, inizialmente pulito. Sostituito il solo `name = "Kenesary Khan"` con `name = "Kenesary Kasymov"` nell’OOB iniziale. La fonte dell’Istituto di storia ed etnologia, ricontrollata, colloca l’elezione a khan nel settembre 1841. Il titolo anticipato nel nome del 1836 è quindi corretto adottando la grafia personale già presente nelle localizzazioni TGC. La fonte è una ricostruzione istituzionale con riferimenti archivistici e bibliografici, con traduzione inglese imperfetta. La cronologia dell’elezione è confermata anche dal portale storico del Kazakhstan. Il confronto locale con upstream integrato `8f106a7f0`, confrontato `4661c1b5a` e ref disponibile `85f173164` trova in tutti il vecchio nome. [OOB Kazakhstan](../TGC/history/units/KAZ_oob.txt#L10) · [OOB upstream](https://github.com/The-Grand-Combination/The-Grand-Combo/blob/85f173164/TGC/history/units/KAZ_oob.txt#L10) · [Istituto di storia ed etnologia del Kazakhstan](https://iie.kz/?p=26190) · [Portale storico del Kazakhstan](https://e-history.kz/en/history-of-kazakhstan/show/9571)

**Riferimenti e composizione.** La nuova ricerca nei contenuti tracciati di core, Timeline, submod e componenti Extender trova il nome personale soltanto nell’OOB e nei due CSV narrativi già citati. Il vecchio nome era esclusivo dell’OOB. Nessun richiamo nominale in trigger o effetti, né definizione o chiamata agli eventi `37500x` nei file di script. La storia KAZ mantiene `oob = "KAZ_oob.txt"`. Nessun override dell’OOB o della storia KAZ nei componenti pertinenti. La composizione mirata in memoria, ricostruita dai cataloghi, dalle esclusioni e dai manifest del deployer, verifica l’eredità del medesimo OOB nei profili `core`, `core+1966`, `core+extender` e `core+extender+1966`. Nessun porting alla Timeline necessario. [Storia KAZ](../TGC/history/countries/KAZ%20-%20Kazakhstan.txt#L53) · [Testi narrativi](../TGC/localisation/00_events_0200000.csv#L997) · [Giornale](../TGC/localisation/00_newspaper.csv#L1551)

**Compatibilità e controlli statici.** La verifica del codice Alice 1.3.0 conferma che il parser acquisisce il nome e lo assegna effettivamente al comandante creato. `has_leader` e `kill_leader` confrontano la stringa esatta. Per Victoria II 3.04, la ricerca in `common`, `decisions`, `events`, `history` e `localisation` dei dati base installati non trova riferimenti nominali. Il binario locale ha SHA-256 `62d48c204364dd706584777c2e2b3c7ab3c5f1dd0170872554943575d53d6648`. La compatibilità statica del cambio si fonda sulla stessa assegnazione di stringa ASCII fra virgolette e sull’assenza di dipendenze trovate. Il confronto dei byte, normalizzati i fine riga Git, conferma la sola sostituzione autorizzata, con CRLF locali conservati. Data, tratti, provincia e reggimenti coincidono con la base. Drift core → Timeline con `--base-ref HEAD --fail-on-warn` su 18 percorsi, 0 FAIL, 0 WARN e 18 INFO di differenze preesistenti. `git diff --check` superato. I validator di validità e bilanciamento 1966 sono fuori perimetro, perché l’OOB non appartiene al loro ruleset. [Parser del nome](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/parsing/parsers_declarations.cpp#L2379-L2385) · [Assegnazione al comandante](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/parsing/parsers_declarations.cpp#L2594-L2611) · [Trigger Alice](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/scripting/triggers.cpp#L3494-L3508) · [Effetto Alice](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/scripting/effects.cpp#L4778-L4789)

**Salvataggi e limiti residui.** In Alice 1.3.0 i nomi delle unità sono serializzati nel salvataggio e riletti dal relativo blocco. È quindi atteso che un comandante già salvato conservi il vecchio nome. Gli scenari già generati richiedono rigenerazione per recepire il nuovo OOB. Per Victoria II la conservazione del nome nel salvataggio è attesa e resta non osservata. Il rischio interno rilevato è basso per questa modifica esclusivamente nominale. Contenuti esterni che confrontino `Kenesary Khan` possono richiedere adattamento per le nuove partite, conservando il supporto ai vecchi salvataggi ove necessario. Tali contenuti non sono stati censiti. Nessuna migrazione o catena di rinomina introdotta. Nuova partita, visualizzazione del comandante e caricamento di salvataggi precedenti restano fuori dalla copertura osservata nei due motori e nelle due composizioni. Questo incarico non ha eseguito deployment, generazione scenario, playtest o accesso ai salvataggi utente. Disponibilità al 1836, ruolo, tratti e composizione richiedono fonti specifiche prima di un eventuale riesame storico. Le questioni già registrate su origine, proprietà e provincia restano nelle rispettive voci OOB_OWNER e PROVINCE_NAMES. Nessuna nuova anomalia indipendente registrata. [Serializzazione Alice](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/gamestate/serialization.cpp#L683-L741)

**Candidata upstream.** Raccomandata una proposta minima con la sola riga dell’OOB, perché elimina l’anacronismo condiviso e usa una grafia già adottata da TGC. Le verifiche statiche consentono di prepararla, esplicitando i limiti runtime e sui contenuti esterni. Pubblicazione subordinata ad autorizzazione specifica. Al momento della proposta ricontrollare l’OOB upstream corrente. Nessuna PR presentata.

### PROVINCE_NAMES — Denominazioni provinciali divergenti per lo stesso ID

**Parzialmente corretta · Bassa · P3 · Dati · Entrambe.** Il confronto per ID copre storia, RGB e maschere del bitmap, localizzazione, POP e rinomine. Le verifiche di composizione dei quattro profili trovano le stesse storie del core, una sola chiave iniziale per `1203` e la stessa definizione e geometria. Timeline, Loader e submod opzionali censiti condividono questi input, inclusi Apocalypse e gli overlay grafici. [Definizione](../TGC/map/definition.csv) · [Localizzazione](../TGC/localisation/00_map-provinces.csv) · [Storie provinciali](../TGC/history/provinces)

| ID | Localizzazione iniziale | Definizione mappa | File di storia | Stato |
| --- | --- | --- | --- | --- |
| 994 | Sankt-Peterburg | Sankt-Peterburg | St Petersburg | Definizione e commento delle posizioni allineati. Identità e nome in gioco già corretti. |
| 995 | Petrozavodsk | Petrozavodsk | Petrozavorsk | Definizione e commento delle posizioni allineati. Il file storico resta associato per ID. |
| 1185 | Shu | Shu | Yasi | Commento delle posizioni allineato. Shu confermato alla scala regionale. Il percorso storico resta soggetto alla verifica di precedenza 3.04. |
| 1203 | Osh | Osh | Osh | Corretta e verificata staticamente. Ripristinato il nome iniziale della provincia riunita. |
| 2049 | Inkomati | Inkomati | Maputo | Commento allineato. Restano aperte l’attribuzione esatta e la precedenza voluta fra le rinomine con proprietà divisa. |
| 2058 | Moyo | Moyo | Mossurize | Commento allineato. Resta aperta la scelta del riferimento regionale. |
| 2606 | Balkhash | Balkhash | Zhambul | Commento allineato. Restano aperte l’attribuzione e la cronologia della rinomina condizionale. |

**992–995, identità e metadati.** Le città delle posizioni ricadono nei rispettivi poligoni RGB. La 994 ha 555 pixel e 41 lati di pixel sul Golfo di Finlandia, è la capitale RUS, appartiene a `RUS_994` e ha `urban_st_petersburg`. La 995 ha 3.765 pixel e 509 lati sul lago Onega, appartiene a `RUS_984`, ha core KRL e riceve la rinomina Petrozavodsk nell'evento 16. La 993 è sul margine sudorientale del lago Onega ed è Vytegra nella localizzazione e nella storia POP. L'import storico associa gli stessi RGB a Byelozersk, Vytegra, St Petersburg e Petrozavodsk con grafie diverse. Le maschere 992–995 sono identiche fra `3a6096b50` e suo genitore. La patch riallinea il quinto campo del CSV e i commenti dei blocchi 992–995. La 993 portava l'etichetta di 994 e la 992 quella di 993. Restano identici i campi numerici, le coordinate, i nomi iniziali `PROV`, le storie, i POP, i core e le rinomine. [Import](https://github.com/The-Grand-Combination/The-Grand-Combo/commit/4e64f2e8fe55cef405118ca904bbb2f89b5bc47e) · [Cambio delle etichette](https://github.com/The-Grand-Combination/The-Grand-Combo/commit/3a6096b50199bd9bed754fb8b1d585c5afe219c3) · [Definizioni](../TGC/map/definition.csv#L993) · [Posizioni](../TGC/map/positions.txt#L42218) · [Localizzazione](../TGC/localisation/00_map-provinces.csv#L993)

**Metadati residui e consumatori.** In `3a6096b50` le etichette della definizione da 969 a 1015 seguono il `PROV` dell'ID successivo. I commenti sfalsati 993–995 sono già presenti in `479d8dca4`. Il resto della sequenza richiede un inventario per ID, specialmente dove sono cambiati confini o nomi. La 991 conserva la grafia Belozersk e la 992 usa la grafia del proprio `PROV992`, Byelozersk. Per 1185, 2049, 2058 e 2606 il punto città appartiene al proprio RGB. I commenti citano ora le etichette iniziali già condivise da definizione e localizzazione. Alice 1.3.0 legge i primi quattro campi del CSV e costruisce `PROV` più ID. In Victoria II 3.04 il confronto conserva formato, identificatori, colori, chiavi visibili e ogni assegnazione di `positions.txt`. I quattro profili usano le stesse due sorgenti, con `default.map` Loader che risolve la definizione dell'assemblato. [Posizioni storiche](https://github.com/The-Grand-Combination/The-Grand-Combo/blob/479d8dca4214d3de3b3f6ee83089251c20188ec2/TGC/map/positions.txt) · [Caricatore Alice](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/parsing/provinces_parsing.cpp#L20-L55) · [Profili Loader](deployment/script_extender_profile.md#composizione-e-caricamento)

**1185, verifica cartografica.** In `default.map` il BMP provinciale e la tabella RGB sono quelli del core. Il BMP a 24 bit misura 7040 × 2880. Associando i pixel per RGB esatto e contando i lati condivisi, `1185` (69, 224, 73) ha 3.589 pixel in una sola componente connessa. In coordinate da zero con origine in alto a sinistra, occupa x 4671–4766 e y 2126–2191. Confina con `1189` Bishkek, `1186` Alma-Ata e il lago Balkhash (`3106`). Condivide 39 lati di pixel con `1197` (208, 224, 73, 3.092 pixel), che è a ovest, confina con `1195` Tashkent e si estende verso il Syr Darya. I quattro ID `1185`, `1197`, `1189` e `1195` e i relativi colori risultano univoci. [Bitmap](../TGC/map/provinces.bmp) · [Configurazione](../TGC/map/default.map) · [Riferimento cartografico regionale](https://whc.unesco.org/document/132728)

Una trasformazione affine locale a minimi quadrati da longitudine e latitudine alle posizioni `city` di Almaty, Bishkek, Tashkent, Khujand, Kokand, Samarcanda e Bukhara colloca Shu dentro o presso il margine meridionale di `1185` e Yasi a ovest di `1185`. Omettendo a turno un controllo, gli scarti del modello a sette punti vanno da circa 8 a 42 pixel. Variando i controlli cambia l’appartenenza puntuale ai poligoni, compresa quella di Yasi a `1197`. La posizione relativa dei laghi Balkhash e Issyk-Kul e dei vicini conferma la separazione regionale. Shu indica qui la regione del fiume nel Kazakistan meridionale, che comprende il riferimento moderno alla città omonima. Shu e Yasi distano circa 440 km. Il confronto non stabilisce limiti amministrativi reali né l’esatto confine del bacino. [Posizioni TGC](../TGC/map/positions.txt) · [Coordinate dei controlli principali](https://whgazetteer.org/media/resources/Digital_Journeys__Using_Place_to_Analyze_Power_Borders_and_Identity_in_Central_j5Sxu8X.pdf) · [Toponimi e valle dello Shu](https://bulletin-geography.kaznu.kz/index.php/1-geo/article/download/1362/833/5154)

**Provenienza.** Nell’import upstream `4e64f2e8f`, `definition.csv` riportava `Yasi` per `1185` e `Shymkent` per `1197`, come i file di storia tuttora in uso. Le etichette Shu e Turkestan compaiono già in localizzazione a `3dd53ef71`. Il commit `3a6096b50` aggiorna entrambe le righe della definizione. Il confronto dei pixel esatti con il suo genitore mostra maschere identiche per entrambi gli ID, sebbene il bitmap globale cambi. Il bitmap ingrandito di ottobre 2020 e il confronto fra il checkpoint 2021, il ritorno alla vecchia mappa del 2024 e l’upstream integrato conservano la disposizione relativa. L’evidenza indica un aggiornamento delle etichette con i nomi dei file storici rimasti indietro. Il motivo per cui quei nomi furono conservati resta ignoto. [Prime etichette Shu e Turkestan](https://github.com/The-Grand-Combination/The-Grand-Combo/commit/3dd53ef71db7a823e49bf243c4a501da3902c935) · [Allineamento della definizione](https://github.com/The-Grand-Combination/The-Grand-Combo/commit/3a6096b50199bd9bed754fb8b1d585c5afe219c3) · [Mappa ingrandita](https://github.com/The-Grand-Combination/The-Grand-Combo/commit/56db83549f2068a0c94b5412c7e1270faeebabfb)

**1185, associazione del file alla provincia.** Alice 1.3.0 estrae le cifre iniziali del nome del file `.txt`, risolve l’ID originale e passa la provincia risultante al parser. Nei quattro profili la storia TGC è unica per ID. Nessun riferimento operativo al percorso o override di questa storia è emerso nel repository. Una lettura dei soli dati della copia Steam ha però trovato il file vanilla allo stesso percorso relativo del fork, `history/provinces/central asia/1185 - Yasi.txt`. La storia vanilla imposta KOK, core KOK e life rating 35. Quella TGC imposta XIN, core CHI/KAZ e life rating 30. Ci sono altre divergenze fra suffisso storico e nome di mappa nei dati vanilla. Questo corrobora l'associazione per ID, mentre la precedenza dei due file a percorso diverso con `replace_path = "history"` resta da dimostrare in Victoria II 3.04. Le note sperimentali di Universal Modder riportano duplicati per ID in un altro mod e non fissano versione, patch e configurazione equivalenti al fork. Le ricerche tecniche consultate non forniscono una prova specifica di precedenza per questo caso. [Note sperimentali](https://universalmodder.app/games/victoria-2) · [Caricatore Alice 1.3.0](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/gamestate/system_state.cpp#L2944-L2996) · [Storia TGC](<../TGC/history/provinces/central asia/1185 - Yasi.txt>) · [Descrittore TGC](../TGC.mod)

Il percorso `Yasi → Shu` si può riesaminare quando sarà dimostrata la precedenza fra i due file a percorso diverso in 3.04 con `replace_path = "history"`. La decisione dipendente è se rinominare un file il cui suffisso è editoriale. Se la lettura del loader non basta e la rinomina diventa necessaria, il confronto minimo teorico è A/B in 3.04 isolato, all'inizio del 1836, con il solo percorso cambiato. Confrontare proprietà, controllo, core e life rating con i valori vanilla e fork già documentati. Il nome di `1197` resta distinto, dato che Turkestan e Shymkent sono città diverse e il modello non risolve la posizione puntuale di entrambe. I POP di `1185` sono prevalentemente kazaki e includono 200 soldati. Proprietà, origine e schieramento restano nella scheda [OOB_OWNER](#oob_owner--provincia-dorigine-sotto-altro-proprietario).

**1203, ritorno alla provincia riunita.** `8ff78f8cc` assegna Talas a `1203` e Osh al nuovo `3633`. Nel bitmap immediatamente prima di `cf7ac8cf5` il primo poligono occupava 1.421 pixel e il secondo 1.208. La maschera attuale di `1203` ne assorbe rispettivamente 1.367 e 1.156 e conta 2.550 pixel. Il poligono confina con Kokand, Khojand e Bishkek e si estende verso Kulob e Khorug. I modelli affini con diversi centri di controllo spostano entrambe le città a cavallo di poligoni contigui. La prova decisiva per il nome è il ripristino della geometria riunita e della relativa storia di Osh, già documentate nell’import upstream. La storia assegna proprietà e controllo a KOK e core KOK/BUK. I POP includono kirghisi e uzbeki, compatibili con la fascia del Fergana senza risolvere i confini. La sola modifica applicata è `PROV1203`, da Talas a Osh. La chiave è unica in tutti i profili e Alice ricava il nome iniziale da `PROV` più l’ID originale. Il formato della chiave è quello preesistente per Victoria II 3.04. In un futuro avvio isolato verificare l’etichetta iniziale sui due motori, con scenario Alice rigenerato da deployment verificato. [Cambio di localizzazione](https://github.com/The-Grand-Combination/The-Grand-Combo/commit/8ff78f8cc78bd4b9286a9ec2f792a7e89e3fa740) · [Ritorno alla mappa riunita](https://github.com/The-Grand-Combination/The-Grand-Combo/commit/cf7ac8cf525415b240820306adcb41fbfec4b2e3) · [Toponimi kirghisi](https://www.ecoi.net/en/file/local/2136433/Kyrgyzstan_Toponymic_Factfile.pdf) · [Nome iniziale in Alice](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/parsing/provinces_parsing.cpp#L20-L33)

**1203, anomalia collaterale `PROV3633`.** La localizzazione Osh è rimasta dopo `cf7ac8cf5`. L’ID è fuori dal limite corrente `max_provinces = 3531`, senza riga nella definizione, storia o altro consumatore attivo rilevato nei profili. La chiave è orfana nell’attuale composizione e resta conservata. Riesaminarla quando si adotta di nuovo la mappa divisa o si censiscono esplicitamente le chiavi orfane della mappa. [Limite della mappa](../TGC/map/default.map#L1) · [Chiave residua](../TGC/localisation/00_map-provinces.csv#L3634)

**2049, Inkomati / Maputo.** Il poligono costiero di 314 pixel è tra Manjakazi, Mbabane e uMgungundlovu. La cartografia della baia documenta la vicinanza del basso Incomáti e dell’insediamento di Lourenço Marques, oggi Maputo. La scala TGC lascia aperto quale riferimento puntuale cada nel poligono. La storia (POR, core GAZ, pesce, colonia) e i POP nguni e tonga consentono un’attribuzione regionale. L’import aveva Maputo nella definizione. Inkomati compare nelle localizzazioni storiche HPM/NEM e poi nella definizione di `3a6096b50`. Restano attivi `49516` (Lourenço Marques, dal 1850) e `6001` (Ahoutburg, sotto le condizioni boere). Per allineare il file occorre una carta georeferenziata della baia, con la foce, il centro storico e i contorni TGC riconoscibili. [Evento portoghese](../TGC/events/PORFlavor.txt#L865) · [Evento boero](../TGC/events/SAFFlavor.txt#L36) · [Rilevamento della baia del 1827](https://collections.lib.uwm.edu/digital/collection/agdm/id/17527/) · [Storia di 2049](<../TGC/history/provinces/africa/2049 - Maputo.txt>)

**2058, Moyo / Mossurize.** Il poligono interno di 1.451 pixel è a contatto con Umtali, Sena, Sofala, Songo e Massekisse. Storia GAZ con core GAZ/SHO e POP shona sono coerenti con la regione di frontiera. Mossurize compare nella definizione importata, nel file di storia e nel commento POP. Moyo è attestato nelle localizzazioni storiche HPM/NEM e passa alla definizione con `3a6096b50`. Gli studi regionali attestano le dinastie Mwoyo nell’area di Mossurize e l’amministrazione di Mossurize centrata a Espungabera. Resta incerto se Moyo sia l’etichetta deliberata per la regione o un residuo da correggere. Nessuna rinomina condizionale per l’ID è emersa. Gli eventi RGO usano il numero. Riesaminare con una fonte che colleghi il toponimo al poligono, o con la motivazione originaria dell’etichetta HPM/NEM. [Profilo del distretto](https://www.portaldogoverno.gov.mz/por/content/download/2926/23682/version/1/file/Mossurize.pdf) · [Studio regionale](https://documents1.worldbank.org/curated/en/099613011202539861/pdf/IDU-dadadc9f-bde8-4cc1-9c92-8ae86e24a40d.pdf) · [POP](../TGC/history/pops/1836.1.1/Mozambique.txt#L781)

**2606, Balkhash / Zhambul.** Il poligono di 18.667 pixel confina con lago Balkhash, Shu, Akmolinsk e Semipalatinsk e si estende soprattutto a nord di Shu. La storia KAZ, core KAZ e carbone era già nel file Zhambul quando la definizione indicava Aktogay. Balkhash compare nella localizzazione storica e `3a6096b50` lo porta nella definizione. I POP kazaki, inclusi i 200 soldati, confermano il contesto regionale. Il nome Zhambyl può indicare Taraz o una circoscrizione più ampia, con una sovrapposizione parziale col bacino. Il `32536` rinomina la provincia a seguito di conquiste RUS/SOV e non ha un limite cronologico. Il nome storico Dzhambul della città e della regione appartiene al tardo decennio 1930. Prima di modificare file o script occorrono l’identificazione del referente usato dall’evento e un confronto cartografico col poligono e con Shu. Se il referente è la denominazione sovietica, occorre inoltre stabilire la data minima voluta per l’evento. [Evento russo](../TGC/events/RUSFlavor.txt#L2616) · [Denominazioni ufficiali](https://www.gov.kz/org/mfa-stockholm/press/news/details/222867?lang=en) · [Geografia del lago](https://www.gov.kz/article/7442?lang=en)

**2049, precedenza di rinomina.** `49516` controlla il proprietario della 2050 e rinomina 2049 per ID senza verificarne il proprietario. Se dopo `6001` un paese boero conserva 2049 ma perde 2050 a un proprietario idoneo per `49516`, la seconda opzione può sovrascrivere Ahoutburg. Riesaminare quando sarà stabilito se il nome segue il possesso di 2049 o se la rinomina portoghese deve prevalere anche con proprietà divisa. [Opzione portoghese](../TGC/events/PORFlavor.txt#L865) · [Opzione boera](../TGC/events/SAFFlavor.txt#L36)

**2606, prerequisito cronologico.** Il governo kazako data al 1938 l'intitolazione della città oggi chiamata Taraz al poeta Zhambyl e al 1939 la costituzione della regione omonima. `32536` usa la grafia `Zhambyl`, ammette RUS o SOV e lega la rinomina a un pacchetto di insediamenti e rimozione dei core in nove province. Dopo aver identificato il referente, stabilire se la cronologia debba seguire l'intitolazione storica o l'insediamento alternativo del gioco. Una soglia sull'intero evento sposterebbe anche gli altri effetti. [Città](https://www.gov.kz/memleket/entities/zhambyl/press/news/details/23812?lang=ru) · [Regione](https://www.gov.kz/org/mfa-stockholm/press/news/details/222867?lang=en) · [Evento](../TGC/events/RUSFlavor.txt#L2616)

### DEAD_OOB — Ordini di battaglia di tag inattivi

**Corretta e verificata staticamente · Bassa · P3 · Misto · Core e Timeline.** Alice 1.3.0 scansionava i tre OOB prima di caricare le storie nazionali. Le identità SRG, SWA e ZOU erano registrate, ma a quel punto mancavano le istanze nazionali associate. Il caricatore emetteva quindi `dead tag` prima di aprire i file. Il parser della storia nazionale scarta la direttiva `oob`. Il log storico riporta 0 errori e 3 warning, alle righe 477, 479 e 512. [Scansione OOB](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/gamestate/system_state.cpp#L3297-L3348) · [Storia nazionale](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/gamestate/system_state.cpp#L3370-L3411) · [Schema della direttiva](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/parsing/parser_defs.txt#L1223-L1251)

Il commit del 9 aprile 2026 aveva aggiunto tre file di soli commenti per soddisfare riferimenti già presenti, senza definire unità iniziali. La correzione elimina insieme `history/units/SRG_oob.txt`, `history/units/SWA_oob.txt` e `history/units/ZOU_oob.txt` dal core e le rispettive direttive `oob` dalle storie di Surguja, Swat e Zoutpansberg. La rimozione simultanea evita di ricreare i tre riferimenti pendenti originali. [Commit del 2026](https://github.com/Dumcem/The-Grand-Combo/commit/1724b3d941d135f55caf856590b09e7f45192363) · [Surguja](<../TGC/history/countries/SRG - Surguja.txt>) · [Swat](<../TGC/history/countries/SWA - Swat.txt>) · [Zoutpansberg](<../TGC/history/countries/ZOU - Zoutpansberg.txt>)

**Verifica statica.** L'assemblaggio con le funzioni e i manifest del deployer è riuscito per `core`, `core+1966`, `core+extender` e `core+extender+1966`. In ciascun profilo il confronto delle impronte ha rilevato solo le tre eliminazioni e le tre rimozioni di direttiva. Restano pubblicate le tre storie nazionali, con zero riferimenti pendenti ai tre OOB. Gli altri contenuti e i descrittori coincidono con la base. Le definizioni dei tag, i territori, gli altri OOB, i riferimenti diplomatici e di setup e la comparsa di ZOU tramite l'evento `6022` non dipendono dai file rimossi e non hanno subito modifiche. Il drift in entrambe le direzioni ha restituito 0 FAIL e 0 WARN. [Evento 6022](../TGC/events/SAFFlavor.txt#L1261)

**Limite dell'evidenza.** La rimozione elimina la causa dei tre warning Alice. Su 3.04 è atteso lo stesso stato militare dei segnaposto vuoti. Caricamento 3.04 e comparsa di ZOU tramite evento 6022 restano non osservati in partita.

**Candidatura upstream.** Vale la pena preparare le tre sole rimozioni di direttiva dopo la conferma statica dei dati sul ramo di destinazione. I riferimenti upstream esaminati contengono le direttive e sono già privi dei segnaposto. Il ramo `1815` richiede una verifica sui propri bookmark 1815 e 1836.

### INVALID_HISTORY — Storia paese senza tag definito

**Corretta e verificata staticamente · Bassa · P3 · Dati.** Alice 1.3.0 emetteva sei avvisi perché i file di storia di CIV, UCV, VLP, VNG, VNS e VOP avevano un prefisso privo di identità registrata. Il caricatore li scartava prima di aprirli. Il fork ha rimosso i sei file, recuperabili dalla revisione `e7ef8ca2b`. [File recuperabili](https://github.com/Dumcem/The-Grand-Combo/tree/e7ef8ca2b3cc91c2c2bfa36af44b82765ebf74c2/TGC/history/countries) · [Caricatore Alice 1.3.0](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/gamestate/system_state.cpp#L3386-L3411)

La simulazione iniziale e il confronto ripetuto dopo la rimozione confermano l'esito per `core`, `core+1966`, `core+extender` e `core+extender+1966`. I file di storia nazionale visibili passano da 688 a 682. La regola di Alice seleziona gli stessi 682 file e i warning specifici previsti passano da 6 a 0. Le 683 identità registrate e i riferimenti di gameplay risultano invariati. Il controllo drift fra core e Timeline è passato in entrambe le direzioni, con 0 FAIL e 0 WARN.

Il ramo upstream `1815` registra e usa ancora VLP, VNG, VNS e VOP. I quattro file vanno preservati nella composizione 1815. Il requisito di verifica prima dell'integrazione è nel [registro upstream](upstream_delta_register.md#invalid_history-e-scenario-1815).

**Limite dell'evidenza.** Il log precedente riportava 0 errori e 6 warning alle righe 513–518. La scomparsa è attesa dalla correzione statica. Parità 3.04 attesa dalla composizione effettiva. Il log successivo alla correzione e il comportamento 3.04 non sono documentati.

## Eventi, decisioni e mappa

Le due schede sulle opzioni condividono la causa nel parser. Restano distinte perché riguardano catene ed effetti diversi.

### OPTIONS_AID — Opzioni di Country Aid oltre il limite

**Corretta nell'overlay Alice 1.3.0, con verifica statica · Core e Timeline.** Il parser conserva otto opzioni e scartava I/J nei cinque menu di importo. Le seconde pagine 100014–100018 ripristinano tutti gli importi. Sul donatore si imposta un flag nazionale temporaneo, si entra in `FROM` e si usa `this_bounce` per impostare `THIS` al richiedente. Lo scope `if` copre il caso in cui i due paesi coincidano e `any_defined_country` individua il donatore negli altri casi. Alice accoda un singolo evento al donatore con `FROM` già catturato e lo script rimuove il flag nella stessa esecuzione. Nessun evento intermedio è inviato al richiedente.

La seconda pagina consente zero. Il confronto strutturale preserva tutte le 50 opzioni economiche, l'ordine degli effetti, le localizzazioni, il rifiuto iniziale e i pesi IA. La verifica degli scope include due richiedenti distinti nello stesso giorno. I profili Victoria II caricano il file originale. [Overlay Country Aid](../tools/deploy/alice_overlay/events/CountryAid.txt) · [Scope Alice](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/scripting/effects.cpp#L323-L415) · [Accodamento Alice](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/scripting/effects.cpp#L4236-L4240)

**Traccia.** 10 errori e 0 warning. Log 135–144. [CountryAid.txt](../TGC/events/CountryAid.txt#L197) · [Alice · parsers_declarations.cpp](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/parsing/parsers_declarations.cpp#L3113-L3123) · [Alice · constants.hpp](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/common_types/constants.hpp#L581) · [Alice · events.cpp](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/scripting/events.cpp#L14-L31)

**Alice dopo 1.3.0 · correzione inclusa in Dumcem.** La PR #2251 porta il limite da 8 a 12 e adegua gli array IA. Le 10 opzioni originali di Country Aid rientrano nel nuovo limite. L'overlay resta necessario su Alice ufficiale 1.3.0. Per un eventuale adattamento su Dumcem, controllare entrambe le composizioni, ultimi destinatari, pesi IA e scelta alla scadenza. [PR #2251](https://github.com/schombert/Project-Alice/pull/2251) · [Limite upstream](https://github.com/schombert/Project-Alice/blob/ed7941d246198687d44ac07d4770eedfd2daecdf/src/common_types/constants_dcon.hpp#L15)

### OPTIONS_CANAL — Opzioni di finanziamento del Chunnel

**Corretta nell'overlay Alice 1.3.0, con verifica statica · Core e Timeline.** Il parser scartava I/J/K da 36996, compresi i pesi IA e le durate di 4745, 5110 e 5475 giorni. La seconda pagina 37001 conserva H–K. Il ramo di navigazione pesa quanto questi quattro rami insieme e lascia intatti tesorerie, province e flag. Il test ricostruisce la distribuzione normalizzata originale per tutte le 36 coppie di contributi e per i valori limite, senza imporre la stessa sequenza casuale. La seconda pagina conserva l'effetto A in prima posizione per la scelta automatica alla scadenza e gli assegna peso IA zero. La paginazione riguarda solo l'overlay Alice. La lotteria di costruzione di `36999` segue la [correzione comune](#canal_control--controllo-marittimo-degli-attraversamenti). [Overlay Chunnel](../tools/deploy/alice_overlay/events/Canals%20Construction.txt) · [Test statici](../tools/deploy/tests/test_alice_profile.py)

**Traccia.** 3 errori e 0 warning. Log 132–134. [Canals Construction.txt](../TGC/events/Canals%20Construction.txt#L1771) · [Alice · parsers_declarations.cpp](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/parsing/parsers_declarations.cpp#L3113-L3123) · [Alice · constants.hpp](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/common_types/constants.hpp#L581)

**Alice dopo 1.3.0 · correzione inclusa in Dumcem.** Il nuovo limite include le 11 scelte originali. La paginazione resta necessaria su Alice ufficiale 1.3.0. Un eventuale adattamento della sola paginazione su Dumcem richiede il confronto di tutte le coppie di contributi, dell'ultima opzione, della scelta automatica e del timer per ciascun finanziamento. [PR #2251](https://github.com/schombert/Project-Alice/pull/2251)

### CANAL_CONTROL — Controllo marittimo degli attraversamenti

**Chunnel, durata della costruzione corretta.** L'opzione da un milione di `36999` includeva cinque esiti per Suez (1755), con lo stesso peso complessivo dei cinque esiti per Canterbury e Arras (301 e 401). I lavori a Suez lasciavano libero il controllo di completamento di `37000` sulle due sponde, se il proponente era già marcato e gli altri requisiti erano soddisfatti. Il core e l'overlay Alice conservano solo i cinque esiti per entrambe le sponde, con durate di 2.190–3.650 giorni e gli stessi pesi relativi. Il controllo statico verifica il percorso in tutti e quattro i profili Victoria II 3.04 e in entrambe le composizioni Alice 1.3.0. Un modificatore già applicato in un salvataggio compatibile conserva gli effetti della scelta precedente. [Finanziamento e completamento](../TGC/events/Canals%20Construction.txt#L2098)

**Chunnel, uscita dalla trattativa corretta.** In tutte le opzioni di `36999` si attiva prima la costruzione, poi si cancella il flag globale di discussione. Questo allinea B–E ad A e alle decisioni che scrivono e leggono quel flag. La correzione riguarda le scelte eseguite dopo l'aggiornamento. I flag già scritti da scelte pregresse vengono conservati. [Decisioni](../TGC/decisions/2_Canals.txt#L595) · [Regressione sui sei profili](../tools/deploy/tests/test_alice_profile.py)

**CHUNNEL_NEGOTIATED_COMPLETION · Approvata e implementata · Riscontro statico sui due motori.** La trattativa registra chi ha inviato e chi ha ricevuto l'offerta. I rifiuti puliscono entrambi i ruoli e conservano il periodo di attesa. Se al momento di inviare la proposta manca una controparte idonea, la trattativa si sblocca. Il percorso con un unico proprietario registra solo il proponente. Ogni scelta di finanziamento conserva gli addebiti, i modificatori sulle due sponde, le durate e i pesi. Accoda anche l'evento provinciale `37002` nello Stretto di Dover (2724) per la durata selezionata. La paginazione Alice conserva lo stesso calendario.

Alla scadenza l'evento verifica che i lavori siano in corso e l'arco 12 sia chiuso, apre il tunnel, imposta `precious_goods` nelle due province e chiude i lavori. Questi effetti prescindono dalla proprietà delle sponde. I 100 punti di prestigio e la marcatura per l'annuncio `37000` spettano al proponente se possiede ancora una sponda, poi alla controparte se idonea. Se nessuno dei due possiede una sponda, l'infrastruttura apre senza premio. La consegna dell'annuncio segue il normale ciclo nazionale e consuma il flag in `immediate`. L'opzione dell'annuncio non accredita prestigio. Il controllo degli attraversamenti resta nella scheda sotto. [Script](../TGC/events/Canals%20Construction.txt) · [Decisioni](../TGC/decisions/2_Canals.txt#L595)

**Victoria II 3.04.** Nel binario Steam con SHA-256 `62d48c204364dd706584777c2e2b3c7ab3c5f1dd0170872554943575d53d6648`, `0x0088D6B0` accoda l'evento sulla provincia e salva il mittente a parte. Il ciclo giornaliero `0x00685B22–0x00685B60` raggiunge anche le province senza proprietario. Il conto alla rovescia `0x004B1E40` scade dopo i giorni accodati e il dispatcher raggiunge `immediate` anche senza proprietario (`0x008A849C`). Scrittura `0x004A9920` e lettura `0x004AA04A` conservano provincia, evento e giorni residui. Un salvataggio sintetico storico Task 14 contiene 2724, confermando che la provincia marina viene serializzata. Il campo `days` è a 32 bit. Il contesto differito in memoria può conservare un puntatore al frame originario, che un richiamo diretto a un evento nazionale dereferenzierebbe (`0x008A890F`, `0x008A8DC0`). Il percorso usa un flag per l'annuncio. Gli effetti territoriali, il prestigio e i predicati sui candidati dipendono dallo scope corrente. Una regione nominata applica il filtro su Canterbury anche dopo una cessione. Il binario originale non applica `limit` direttamente sotto lo scope numerico. [Ciclo giornaliero](https://github.com/maxioten/Victoria2-Reverse-Engineering/blob/main/Engine/daily-tick.md) · [Scope di regione](https://github.com/maxioten/Victoria2-Reverse-Engineering/blob/main/Engine/script-execution-boundaries.md#region-scope-iteration-static-only)

**Alice 1.3.0.** La coda provinciale conserva la data assoluta e l'ID di 2724 nel salvataggio. Al dispatch esegue `immediate` prima di leggere l'eventuale proprietario. La separazione del timer è necessaria perché i trasferimenti possono svuotare i modificatori sulle sponde. I test deterministici controllano tutte le 11 durate, proprietà divise, unite, di terzi o mancanti, riapertura durante i lavori e la seconda consegna, oltre a costi, pesi e rifiuti nelle composizioni effettive. [Accodamento](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/scripting/effects.cpp#L4241-L4246) · [Dispatch](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/scripting/events.cpp#L292-L303) · [Persistenza](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/gamestate/serialization.cpp#L761-L769) · [Regressioni](../tools/deploy/tests/test_alice_profile.py)

**Salvataggi.** Una costruzione già finanziata prima di questo aggiornamento non ha il timer richiesto. Per quella partita usare la revisione precedente. Un vecchio popup di finanziamento aperto può ancora accodare un termine se la trattativa è aperta. Il prestigio richiede un ruolo già registrato, che può mancare nella vecchia trattativa bilaterale. Un popup d'inaugurazione pregresso rimane consultabile, con opzione senza effetti. La datazione ai motori è verificata staticamente e nel modello deterministico. Lo scenario Alice aggiornato e una partita con la nuova coda restano senza riscontro runtime.

**Chiusa · configurazione TGC confermata · verifica statica.**
In Alice 1.3.0 la colonna `Through` dei canali 12, 13 e 14 viene
scartata perché identifica una provincia marina. Lo stato iniziale
chiuso e l'inaugurazione restano disponibili. Tutti e tre gli archi
uniscono province terrestri prive di un confine comune nel bitmap.
La sola inaugurazione attiva nei profili verificati è quella del
Chunnel (12). Gli Alaska Bridge (13 e 14) rimangono chiusi alla
partenza. L'evento `37002` e la consegna di `37000` conservano
il percorso sopra documentato. [Adiacenze](../TGC/map/adjacencies.csv#L486)
· [Test statici del deployment](../tools/deploy/tests/test_alice_profile.py)

**Contratto nativo del transito.** Nel medesimo binario Steam 3.04
citato sopra, il parser conserva `Through` anche per le righe `canal`
(0x0049C365–0x0049C399 e 0x0049C474–0x0049C509). `Data` è lo
slot di inaugurazione per quel tipo. Il filtro del percorso a
0x005B9810 ne richiede l'attivazione, poi chiama il predicato
0x005B9690. `enable_canal` scrive 1 nello slot anche se già aperto
(0x006802D0). Il vettore `canals` è scritto a 0x00680B41 e riletto
a 0x00681F48. L'attraversamento `sea` consulta le unità navali
presenti nella provincia `Through`, dalla prospettiva del paese
che si muove. L'attraversamento `canal` consulta il controllore di
`Through` per guerra e ribelli anche quando `Through` designa
una provincia marina (0x005B9772–0x005B97FC). Il movimento effettivo
richiama il predicato a 0x005D29BC. Nei salvataggi storici
le province marine 2724, 3133 e 2897 hanno controllore nullo.
Lo slot paese 0, `---`, ha relazioni inizializzate senza guerra
(0x0055A824–0x0055A85A, 0x0055C20B–0x0055C225 e 0x0092D63E).
Per un paese ordinario resta il filtro di destinazione dopo
l'apertura. La presenza di una flotta ostile da sola non chiude
il canale. Le righe `land`
ricadono nel tipo ordinario 0 (0x0049C2C3), privo di queste due
condizioni. I controlli d'accesso alla destinazione operano
separatamente (0x005B984D–0x005B98BA). Un arco fra due estremi
terrestri non consente il transito di una flotta. La penalità di combattimento è −2 per `sea` e
−1 per `river`. `canal` segue il percorso ordinario a questo
riguardo (0x00594F6A–0x00594F7D). Anche il blocco economico è
distinto. `is_blockaded` legge il flag della provincia a 0x008CA9E0.

**Alice dopo 1.3.0.** Sul `main` ufficiale verificato
`a3006d9e8d229dc52877a5dd76a6cfab230a745d`, la #2323 è integrata
e riguarda la geometria dei percorsi. La #2362, integrata al
medesimo HEAD, introduce la relazione opzionale `blocking_prov`
e l'indice inverso per provincia. Il parser scarta ancora
`Through` marino per `canal`. Lo scarto era stato introdotto
deliberatamente dalla #2122 per preservare gli attraversamenti
inaugurabili senza autorità di blocco. Il nuovo schema può
rappresentare una provincia marina, ma collegarla al predicato
attuale significherebbe passare al controllo da flotte previsto
per gli stretti ordinari. [PR #2323](https://github.com/schombert/Project-Alice/pull/2323)
· [PR #2122](https://github.com/schombert/Project-Alice/pull/2122)
· [PR #2362](https://github.com/schombert/Project-Alice/pull/2362)
· [Parser](https://github.com/schombert/Project-Alice/blob/a3006d9e8d229dc52877a5dd76a6cfab230a745d/src/parsing/provinces_parsing.cpp#L111-L166)
· [Predicato di transito](https://github.com/schombert/Project-Alice/blob/a3006d9e8d229dc52877a5dd76a6cfab230a745d/src/provinces/province.cpp#L1647-L1678)

**Osservazioni incidentali su Alice in sviluppo.** Il pathfinding militare
e logistico consulta il bit impassabile e, per gli archi non
contigui, il blocco per paese. Il movimento ordinario ricontrolla
il blocco all'arrivo. La logistica pianifica aggiornamenti agli
estremi quando la flotta entra nella provincia di blocco. L'uscita
accoda le rotte della provincia lasciata, senza la stessa
notifica agli estremi. La cancellazione della flotta e l'apertura
con `enable_canal` non accodano quella notifica. La pace accoda
le rotte dei partecipanti. All'entrata in guerra, una flotta
già in posizione passa dal ramo senza cambio di provincia. Le
rotte con una richiesta di transito e prive di un percorso valido
ritentano settimanalmente. Un percorso alternativo valido può
restare in uso. Il flag
`sea_strait_crossing_bit` assegna anche la penalità di combattimento
degli stretti e costituisce una scelta a parte. I riferimenti
fuori intervallo in `Through` e gli archi con estremi già
contigui richiederebbero fixture dedicate. Il parser indicizza
`Through` e la costruzione dei bordi dal bitmap può cancellare
i bit di un arco CSV. [Bordi](https://github.com/schombert/Project-Alice/blob/a3006d9e8d229dc52877a5dd76a6cfab230a745d/src/map/map_borders.cpp#L219-L234)
· [Movimento](https://github.com/schombert/Project-Alice/blob/a3006d9e8d229dc52877a5dd76a6cfab230a745d/src/military/military.cpp#L8952-L9001)
· [Logistica](https://github.com/schombert/Project-Alice/blob/a3006d9e8d229dc52877a5dd76a6cfab230a745d/src/logistics/logistics.cpp#L2652-L2705)
· [Inaugurazione](https://github.com/schombert/Project-Alice/blob/a3006d9e8d229dc52877a5dd76a6cfab230a745d/src/provinces/province.cpp#L2431-L2436)

**Equivalenza funzionale nelle condizioni esaminate.** Con le
province marine di controllo prive di controllore, Victoria II 3.04
e Alice 1.3.0 danno lo stesso esito per il Chunnel. L'arco resta
chiuso fino all'inaugurazione, poi è percorribile dalle unità
terrestri che soddisfano i normali requisiti di accesso, anche in
presenza di flotte ostili. Gli Alaska Bridge 1 e 2 conservano la
configurazione attuale e restano chiusi nei profili verificati.
Gli stretti ordinari conservano il blocco navale previsto da ciascun
motore. La decisione conferma i dati TGC e chiude l'indagine senza
patch o candidatura upstream.

**Limiti della verifica.** L'equivalenza si fonda sul riscontro
statico del binario 3.04, sui sorgenti Alice, sui dati TGC e sulle
11 regressioni statiche del profilo Alice, comprese le quattro sul
Chunnel, passate a `6a5645698`. I salvataggi storici attestano lo
stato delle province marine. Il transito in partita, l'inaugurazione
e l'effetto delle flotte non sono stati verificati con nuove prove
runtime. Le osservazioni sui formati restano in
[SCENARIO_CHECKSUM](#scenario_checksum).

**Traccia.** 0 errori e 3 warning su Alice 1.3.0. Log 205–207.
[Parser 1.3.0](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/parsing/provinces_parsing.cpp#L129-L158)
· [Controllo 1.3.0](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/provinces/province.cpp#L1480-L1509)
· [Inaugurazione 1.3.0](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/provinces/province.cpp#L2238-L2242)

### REBEL_PARTY_SUPPORT — Militanza dopo la vittoria teocratica

**Corretto nei dati · Core e Timeline.** Il commit upstream `091a3fc13` introdusse sei effetti post-vittoria con la stessa riduzione di militanza di quattro punti e il filtro `agree_with_ruling_party = yes`. La prima famiglia teocratica del fork in `a2f6cedc9`, i ribelli di Legacy/Test e la famiglia teocratica di CWE consultata non contengono quel filtro. `978d0ed7e` lo introduce nei venti blocchi confessionali con la stessa forma in `demands_enforced_effect → any_pop → limit` delle sei vittorie esistenti. Upstream corregge quelle sei istruzioni a `0.5` in `81f56b379`, soglia già ripristinata nel fork da `e84191e7a`. La collocazione, l'effetto identico e l'assenza di una soglia teocratica distinta motivano l'applicazione della stessa correzione ai venti casi, con tutti gli altri effetti preservati. La base upstream `85f173164` ha solo le sei istruzioni numeriche. [Introduzione upstream](https://github.com/The-Grand-Combination/The-Grand-Combo/commit/091a3fc13) · [Generalizzazione](https://github.com/Dumcem/The-Grand-Combo/commit/978d0ed7e) · [Correzione upstream](https://github.com/The-Grand-Combination/The-Grand-Combo/commit/81f56b379)

**Victoria II Steam 3.04.** Il file originale `poptypes/aristocrats.txt` usa soglie da 0,10 a 1. Nel binario con l'[impronta dei Task 05](event_orphan_review.md#contratto-di-fine-battaglia-in-304), la vtable di `CAgreeWithRulingPartyTrigger` identifica il caricatore `0x008E5AE0` e la valutazione `0x008FF0F0`. La lettura in virgola fissa `0x0098FDD0` passa il testo a una conversione intera in base dieci e, in presenza del punto, legge la frazione. Il percorso di conversione senza cifre per `yes` produce zero. Il confronto a `0x008FF154–0x008FF160` include l'uguaglianza. Questi sono riscontri statici del binario originale. [Mappa pubblica della vtable](https://github.com/maxioten/Victoria2-Reverse-Engineering/blob/main/Engine/data/trigger-vtables.txt)

**Alice Dumcem.** Il parser richiede un float in scope POP e compila il semplice `=` numerico come `>=`. Il valutatore divide il supporto demografico all'ideologia del partito di governo per la dimensione del POP. Gli effetti teocratici impostano l'ideologia di governo reazionaria prima del filtro. Un POP al 50% o sopra riceve `militancy = -4`, uno sotto soglia è escluso. Il vecchio `yes` generava un errore per blocco e lasciava la soglia zero. La 1.3.0 storica ripiegava silenziosamente su zero. [Parser](https://github.com/Dumcem/Project-Alice/blob/f126b642cff401e229765c1f29486eaa3ba0e616/src/parsing/trigger_parsing.hpp#L97-L108) · [Valutatore](https://github.com/Dumcem/Project-Alice/blob/f126b642cff401e229765c1f29486eaa3ba0e616/src/scripting/triggers.cpp#L3743-L3757) · [Diagnostica storica](#alice-task-09)

### BATTLE_EVENT — Catena della cattura di Santa Anna

**Chiusa · Unicità verificata e astrazione accettata.** Il checkpoint Dumcem adottato include il dispatch. La versione ufficiale storica 1.3.0 registrava `44840` come provinciale e mancava di dispatch. In TGC il solo ingresso di `44840` resta `on_battle_won`, con peso 100, destinatario TEX, guerra in corso con MEX, Santa Anna in carica e vivo, prima del 1840. Il Task 11 aggiunge `santa_anna_captured` come guardia globale e lo imposta in `immediate`. Ogni selezione successiva vede la cattura già registrata, anche con una scelta pendente o dopo il rifiuto messicano. Il flag dura per la campagna. Nei salvataggi antecedenti manca finché la cattura non scatta con la nuova versione.

Il passaggio dal MTTH alla vittoria in battaglia risale a `82e6ddcac`. Prima la finestra dipendeva dalle occupazioni e dalla presenza di truppe messicane nel territorio texano. Il commit e la localizzazione indicano una vittoria pertinente contro le forze messicane e la successiva cattura di Santa Anna in Texas. Il gancio attestato nei Task 05 seleziona per paese e provincia, con `FROM` vuoto, sia a terra sia in mare. Anche una vittoria contro un terzo paese, contro ribelli o in mare può quindi aprire la catena durante la guerra con MEX. Il tag avversario, la guerra della battaglia e il comandante non sono esposti allo script comune. La proprietà, il controllo e le unità presenti nella provincia descrivono il luogo o lo stato corrente. [Contratto 3.04](event_orphan_review.md#contratto-di-fine-battaglia-in-304) · [Commit upstream](https://github.com/The-Grand-Combination/The-Grand-Combo/commit/82e6ddcac3308e776bdf4ce624e9e93cd33c7b16) · [Testi](../TGC/localisation/00_events_0040000.csv#L420)

**Stati e opzioni.** `44805` imposta `santa_anna_in_charge` su MEX. `44834`, l'esecuzione di `44840` e la deposizione teocratica in MEX lo cancellano. La cattura e sei eventi di rivolta lo leggono. L'esecuzione è l'unico produttore di `santa_anna_dead`, letto da `44834` e da `44840`. La negoziazione apre `44841`. Il trattato pieno conclude la guerra, rimuove i core MEX dalle province possedute da TEX e apre `44842`, unico produttore di `texas_velasco_peace`, poi letto da `99960`. Il cessate il fuoco conclude la guerra e apre `44843`. Entrambe le chiusure trattano gli alleati di MEX che risultano ancora in guerra con TEX e applicano `treaties_of_velasco` per 1.825 o 1.095 giorni. Il rifiuto lascia proseguire la guerra e apre `44844` con l'appello USA facoltativo. Una nuova guerra durante il modificatore può aprire `44845`, che lo rimuove e può richiamare lo stesso `44846`. Quest'ultimo modifica influenza, relazioni e alleanze.

Il Task 12 approva il contratto condiviso. Ogni vittoria che soddisfa il trigger può consumare l'unica cattura, anche contro terzi, ribelli o in mare. Le opzioni pendenti conservano gli effetti originari anche se nel frattempo cambia il governo o arriva una pace, compresi la cessione dei core e l'eventuale appello USA. Scelte, pesi IA, effetti e testi restano quelli esistenti. Il Task 11 ha verificato la catena staticamente e il caricamento di entrambi gli scenari Dumcem. Un filtro di battaglia più stretto o la scadenza delle opzioni richiedono una nuova motivazione progettuale. [Catena](../TGC/events/MEXFlavor.txt#L717) · [Regressioni](#task-11--verifica-delle-vittorie-teocratiche-e-della-cattura-di-santa-anna)

**Traccia.** 0 errori e 2 warning. Log 252, 290. [on_actions.txt](../TGC/common/on_actions.txt#L9) · [MEXFlavor.txt](../TGC/events/MEXFlavor.txt#L719) · [Alice · parsers_declarations.cpp](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/parsing/parsers_declarations.cpp#L1909-L1922) · [Alice · nations_parsing.cpp](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/parsing/nations_parsing.cpp#L1373-L1407) · [Alice · military.cpp](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/military/military.cpp#L5783) · [Alice · military.cpp](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/military/military.cpp#L6005)

**Alice dopo 1.3.0.** Il `main` ufficiale verificato per il Task 05C è `a3006d9e8d229dc52877a5dd76a6cfab230a745d`, 26 commit dopo `ed7941d2`. Registra ancora entrambi i ganci come provinciali e termina le battaglie terrestri e navali senza consumarli. Il callback Lua terrestre è distinto. In Alice il compilatore nazionale risolve `owner` come la nazione corrente e quello provinciale compila `tag` come controllo del proprietario. Le due letture coesistono alla radice degli eventi di battaglia in 3.04. [Confronto upstream](https://github.com/schombert/Project-Alice/compare/ed7941d2...a3006d9e) · [Registrazione](https://github.com/schombert/Project-Alice/blob/a3006d9e8d229dc52877a5dd76a6cfab230a745d/src/parsing/parsers_declarations.cpp#L2014-L2042) · [Fine battaglia](https://github.com/schombert/Project-Alice/blob/a3006d9e8d229dc52877a5dd76a6cfab230a745d/src/military/military.cpp#L6238-L6256)

**Task 05B · audit del ramo locale.** Sul ramo `codex/battle-on-action-events`, i commit `93610780` e `7083dbe8` riesaminano e correggono `b93e87a328e91204ecfe1d76d921f39364708d33` del Task 05A. La variante di battaglia viene compilata per entrambe le dichiarazioni e conserva paese, provincia e `FROM` vuoto fino alle opzioni e ai tooltip. Il Task 05B corregge il lato vincente nella cancellazione di eserciti e flotte, esclude dai destinatari chi ha già perso il ruolo nella guerra e scarta le selezioni per paesi eliminati prima del riuso dell'ID. La consegna ora segue il join del worker demografico, prima della pubblicazione e dell'autosalvataggio. Le chiamate a ritardo zero prodotte dagli eventi di battaglia vengono elaborate dopo il lotto corrente. Le selezioni successive restano nell'ordine dei lotti.

**Scope e identità.** Al routing del sito per `province_id`, modificatori provinciali, `owner`, `controller` e chiamata provinciale esplicita si aggiungono `terrain`, `is_coastal`, `is_colonial`, `controlled_by`, `any_neighbor_province` e `any_pop`. I trigger memorizzati usano i tipi dichiarati. Gli ID ordinari restano distinti e associati alla variante di battaglia dopo la compilazione. Una consegna di battaglia riconosce le finestre pendenti della stessa definizione per il destinatario, applica comunque `immediate` e conserva la normale semantica delle consegne ordinarie. La selezione pesata convalida i token, usa un totale a 64 bit e può ripetere una voce marcata `fire_only_once`. Lo storico della scansione ordinaria è condiviso quando esiste.

**Allineamento Task 05C.** Rebase senza conflitti sul nuovo `main`. Il ramo conserva gli aggiornamenti upstream ad attrito navale, ciclo giornaliero e accesso alle adiacenze. La fixture usa la nuova firma di creazione delle adiacenze. La dismissione IA delle navi introdotta upstream esclude le battaglie in corso. Il dispatch resta dopo il join dei worker e prima dell'autosalvataggio.

**Pubblicazione e verifiche Task 05C.** Al checkpoint del 2 dicembre 2026 la PR #2366 risultava aperta e integrabile sul `main` verificato. Il ramo pubblicato puntava a `f312238273b3627c31463019ff1a2a2390b11d78`. Con MSVC 2022 e Ninja, Windows Debug x64 e Release SSE compilano `Alice`, `AliceIncremental` e `tests_project`. Per ciascun profilo passano 13 casi Catch2 con 464 asserzioni e gli stessi 13 casi via CTest. Le fixture includono la variante ordinaria degli eventi condivisi e il round-trip del contesto pendente. Alla verifica, Build Matrix e Build AppImage risultavano in `action_required`, con zero job avviati. La CI ufficiale non aveva compilato, eseguito test o prodotto pacchetti per questo commit. [PR #2366](https://github.com/schombert/Project-Alice/pull/2366) · [Build Matrix](https://github.com/schombert/Project-Alice/actions/runs/46849626784) · [Build AppImage](https://github.com/schombert/Project-Alice/actions/runs/46849626429)

**Formati.** Lo scenario 191 invalida anche le cache sperimentali anteriori al nuovo schema DataContainer. Il record degli eventi pendenti conserva discriminante, provincia e variante e la patch mantiene il save 45 di upstream. Il caricamento ordinario richiede il checksum dello scenario corrispondente. Una variazione nei soli pesi delle tabelle scritte a mano può lasciare lo stesso digest. L'evidenza sulla lacuna è conservata in [SCENARIO_CHECKSUM](#scenario_checksum).

**Composizione storica.** Su `ed7941d2`, la composizione Debug `9fa46468` con #2363 a `1fd89dc0` e #2365 a `f955eec3` supera 29 casi Catch2 con 846 asserzioni e 17 casi CTest selezionati. Lo scenario composito è 190. La fixture verifica destinatario, provincia e conteggio nel limite nazionale delle concessioni navali. I risultati valgono per la base precedente. [limit_per_port #2363](https://github.com/schombert/Project-Alice/pull/2363) · [SUB_UNIT #2365](https://github.com/schombert/Project-Alice/pull/2365)

**Limiti dopo l'adozione.** Il routing per operatore lascia scoperti effetti che richiedono una provincia alla radice, tra cui `change_terrain` e `secede_province`. Alice conserva il solo paese nel `FROM` della chiamata nazionale dal gancio, dove 3.04 può trasmettere anche la provincia. Un eventuale intervento può ampliare il routing caso per caso oppure progettare uno scope composto per compilazione, tooltip e code. Quest'ultimo richiede un mandato separato e regressioni sugli eventi ordinari. Il ripristino delle finestre native resta da dimostrare. L'[adozione del dispatch](#alice-task-09) copre gli scenari rigenerati dai deployment core e core+1966. La decisione sulla cattura resta nella [scheda della catena TGC](event_orphan_review.md#contratto-di-fine-battaglia-in-304).

**Anomalie Alice preesistenti.** La pace separata può rimuovere il ruolo di guerra lasciando l'unità agganciata alla battaglia. Il nuovo dispatch filtra questi partecipanti. Il ciclo giornaliero mantiene inoltre la scansione ordinaria degli eventi nel ramo parallelo al ricalcolo demografico, con un rischio statico per gli effetti ordinari che mutano le stesse relazioni. La consegna dei ganci di battaglia avviene dopo il join. Entrambi i percorsi preesistenti richiedono un riesame mirato se si intende modificarli. [Rimozione dalla guerra](https://github.com/schombert/Project-Alice/blob/ed7941d246198687d44ac07d4770eedfd2daecdf/src/military/military.cpp#L3333) · [Tick parallelo](https://github.com/schombert/Project-Alice/blob/ed7941d246198687d44ac07d4770eedfd2daecdf/src/gamestate/system_state.cpp#L5127)

### EVENT_REF — Riferimento orfano all'evento oltremare USS

**Chiusa · difetto corretto nei dati e diagnosi Alice verificata.** L'opzione di `3755286` accodava `4102182` in scope USS con tre giorni di ritardo. Il fork ha rimosso la chiamata l'11 novembre 2026 con `598a2fa77a5`, recependo `b93eb2da`. Gli inventari effettivi dei quattro profili hanno zero occorrenze di `4102182` nelle sorgenti runtime. Entrambi i motori ereditano la rimozione e nessun percorso ordinario può più accodare quell'ID. Una PR per la rimozione sarebbe duplicata. [Evento corrente](../TGC/events/USSFlavor.txt#L1109) · [Rimozione nel fork](https://github.com/Dumcem/The-Grand-Combo/commit/598a2fa77a561e22f847e7eebb8e0fbbdc61bf84) · [Rimozione upstream](https://github.com/The-Grand-Combination/The-Grand-Combo/commit/b93eb2da711f5bf3681690eb140bef941cd126e4)

**Intento storico.** `8038bd764` rimosse sia la chiamata sia il vecchio corpo nazionale. Il corpo descriveva una cessione USA → USS, ma la chiamata entrava in USS e il corpo iterava i possedimenti del destinatario verso `THIS`. Il vecchio CB `war_of_the_americas_ussa` prevedeva la cessione esplicita a USS delle province del bersaglio che soddisfacevano `is_overseas = yes`. `5e63a6432` ripristinò l'evento principale con la chiamata orfana. Sul checkpoint iniziale il percorso ordinario usava `cut_down_to_size` e una decisione separata che prometteva lo smembramento degli USA e la restituzione al Messico. L'esito approvato per il percorso corrente è la spartizione continentale descritta in [USS_VICTORY_SCOPE](#uss_victory_scope--spartizione-dopo-la-vittoria-uss). [Rimozione storica](https://github.com/The-Grand-Combination/The-Grand-Combo/commit/8038bd76410527b6e1fe3503a350954a6a099df3) · [Reintroduzione](https://github.com/The-Grand-Combination/The-Grand-Combo/commit/5e63a6432a9965f92e7b67d9c9341192b17f668d) · [CB storico](https://github.com/Dumcem/The-Grand-Combo/blob/a9f8dd67406f9c8cd1b6ec769caa2fabba9ee65f/TGC/common/cb_types.txt#L7397) · [Testo della decisione](../TGC/localisation/00_decisions.csv#L139)

**Traccia.** 0 errori e 1 warning storico, log 289. Alice 1.3.0 segnalava il riferimento privo di definizione. Il Task 13 ha verificato l'assenza della firma nei log `core` e `core+1966`. Il comportamento delle code di salvataggi anteriori alla rimozione resta da verificare se si deve supportare la riapertura di un caso già accodato. [Confronto Task 13](event_orphan_review.md#confronto-diagnostico-alice-130) · [Diagnostica Alice](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/parsing/nations_parsing.cpp#L1391-L1408)

### USS_VICTORY_SCOPE — Spartizione dopo la vittoria USS

**Corretta staticamente · Victoria II 3.04 e Alice 1.3.0 · quattro profili Victoria II e due composizioni Alice.** La decisione approvata prevede egemonia USS, spartizione continentale dopo una vittoria effettiva, esecuzione unica e cessioni concluse prima di USA → UIL. I successori esistenti possono ricevere territori. Le proprietà di terzi e i loro rapporti di vassallaggio sono protetti. La [matrice del difetto e dei percorsi storici](https://github.com/Dumcem/The-Grand-Combo/blob/a9f8dd67406f9c8cd1b6ec769caa2fabba9ee65f/docs/rebaseline_backlog.md#uss_victory_scope--destinatario-dello-smembramento-dopo-la-vittoria-uss) resta nel checkpoint iniziale.

| Passaggio | Effetti |
| --- | --- |
| Pace verificata | La dichiarazione di guerra usa il CB storico `war_of_the_americas_ussa` per il solo obiettivo di USS contro USA. Disarmo, riparazioni e termini scalari seguono `cut_down_to_size`. L'accettazione di quell'obiettivo sostituisce la decisione basata su tregua e disarmo. Il CB verifica le due parti e l'assenza degli esiti globali, registra la vittoria una volta, attribuisce +40 nominale a USS e −60 a USA e accoda `3755286` a USA. Il CB storico riutilizzato perde la propria cessione automatica dell'oltremare e la perdita di prestigio specifica del vecchio obiettivo. I rami coloniali generici di `cut_down_to_size` per paesi incivili, Tangeri e Congo sono estranei a questa pace. L'obiettivo difensivo non cambia. |
| Spartizione | Alla consegna di `3755286`, USA assegna nell'ordine MEX, Florida a USS (esclusa 198), NEN, UOR e DAK. Sono eleggibili soltanto le province che USA possiede a ciascun passaggio. Per MEX e NEN i core geografici previsti vengono aggiunti alle sole province da cedere. I core preesistenti usati come criterio per MEX, NEN o restituzioni entrano nel pacchetto solo nelle Americhe. Il primo passaggio applicabile risolve le sovrapposizioni di Kansas. |
| Restituzione e diplomazia | I paesi esistenti nella sfera USA o suoi vassalli, con core continentali rimasti a USA e non condivisi, possono riceverli tramite l'effetto immediato di `5084910`. Ciascun effetto ricontrolla la proprietà. Solo un vassallo effettivo di USA può essere liberato. Restano l'influenza USA −400 e quella USS +200 con +100 relazioni. Due beneficiari con core sovrapposti possono ricevere una provincia in ordine diverso sui due motori: 3.04 esegue subito nella scansione dei paesi, Alice svuota la coda in ordine inverso. La prima cessione rende la provincia inidonea nei passaggi successivi. |
| Successione | `1033676` richiede la fine della spartizione e l'assenza di beneficiari esistenti con restituzioni pendenti, oltre a pace, possesso di Chicago e UIL assente. I popup di spartizione e restituzione hanno solo funzione informativa. Il passaggio USA → UIL mantiene la sostituzione dei core USA residui con quelli UIL, anche su province di terzi, senza cambiarne la proprietà. |

**Evidenza e salvataggi.** Nel binario Steam 3.04 già identificato nel checkpoint, `CWarEffect::Execute` (`0x00885D44–0x00885D6D`) assegna l'obiettivo al dichiarante contro il bersaglio della guerra. Il gestore della pace (`0x0094FE32–0x0094FEAC`) usa il bersaglio come scope principale e il vincitore come `THIS`. Il richiamo a ritardo zero (`0x0088D413–0x0088D430`) esegue l'immediato prima di tornare al chiamante. Alice usa gli stessi scope per bersaglio e vincitore, ma accoda anche gli eventi a ritardo zero. Le regressioni verificano ingresso, condizioni, prestigio, composizione della spartizione, protezione di proprietà e vassalli di terzi e guardia prima di UIL. I due file CB effettivi usano lo stesso contratto. Non sono state eseguite nuove partite né rigenerati scenari. Una guerra storica con il solo `cut_down_to_size` non prova una vittoria per la nuova catena. Una vecchia vittoria senza marcatura di completamento non abilita la nuova conversione, neppure da un popup UIL già consegnato. Gli ID delle notifiche restano registrati. [Decisione](../TGC/decisions/USSA.txt#L539) · [CB core](../TGC/common/cb_types.txt#L7274) · [CB Loader](../TGCScriptExtender/common/cb_types.txt#L7494) · [Eventi](../TGC/events/USSFlavor.txt#L1105) · [Pace Alice](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/military/military.cpp#L3719-L3734) · [Coda Alice](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/scripting/events.cpp#L460-L492)

### MEX_RECONQUEST_NOTIFY — Condizionali e notifiche della riconquista

**Corretta e verificata staticamente · Entrambe.** Ripristinato il blocco di notifica di `85f173164`. I sette scope `random_country` filtrati per tag ed esistenza chiamano `72739` una volta per ciascun destinatario esistente, con ritardo zero e il Messico come mittente. Le penalità diplomatiche e le altre modifiche del fork sono conservate. Il percorso usa lo scope supportato da 3.04 e Alice 1.3.0. L'esito del vecchio `if` su 3.04 rimane indeterminato. La correzione è già presente a monte. [Decisione MEX](../TGC/decisions/MEX.txt#L153) · [Notifica](../TGC/events/MEXFlavor.txt#L2860) · [Regressione](../tools/tests/test_upstream_task49.py)

### LITERACY — Alfabetizzazione nelle riforme cinesi

**Già corretta nei dati · Verificata staticamente · Core e Timeline.** Nel checkpoint `8ccb9326d` gli eventi `600000` e `600001` eseguivano `literacy` direttamente nell'opzione nazionale. Alice 1.3.0 compila questo effetto solo in scope POP e in scope `nation` scarta l'istruzione senza emettere il relativo bytecode. I due errori alle righe 50–51 appartengono al log storico del Task 36. La correzione upstream `90106a7bf`, recepita nel fork in `837a451a0`, avvolge ciascun incremento in `any_pop`. Il sorgente dei due eventi coincide con il checkpoint `3c3be0d63`, per il quale il log archiviato `t13-alice-1966/raw/scenario_errors.txt` (SHA-256 `4d92eb8292c79d28f47599493cbe59df0317b8f8ff6c07ec98cf8156efa2020e`) è privo dei due errori. [Correzione upstream](https://github.com/The-Grand-Combination/The-Grand-Combo/commit/90106a7bff9addc96329c40561c645bae5c257c8) · [Ricezione nel fork](https://github.com/Dumcem/The-Grand-Combo/commit/837a451a064974243b15b3b1646f7c5226c378ee) · [Eventi](../TGC/events/China.txt#L11589)

**Project Alice 1.3.0.** La grammatica delle opzioni instrada `any_pop` a `ef_scope_any_pop`. Da una nazione emette `x_pop_scope_nation` e compila il corpo nello scope POP. L'esecutore visita una volta ogni POP localizzato nelle province possedute dal destinatario, comprese le colonie e le culture non accettate, indipendentemente dal controllore. `any_owned → any_pop` percorre le stesse relazioni in due passi. `literacy` somma `0.01` o `0.02` (uno o due punti percentuali nominali), limita il risultato a `[0, 1]` e lo memorizza sulla scala intera 0–65535. [Grammatica 1.3.0](https://github.com/schombert/Project-Alice/blob/2ab79b171fbef5913eed7c901939da7e5d2ed1b8/src/parsing/effect_parser_defs.txt#L311-L361) · [Compilazione degli scope](https://github.com/schombert/Project-Alice/blob/2ab79b171fbef5913eed7c901939da7e5d2ed1b8/src/parsing/effect_parsing.cpp#L761-L789) · [Iterazione](https://github.com/schombert/Project-Alice/blob/2ab79b171fbef5913eed7c901939da7e5d2ed1b8/src/scripting/effects.cpp#L742-L929) · [Effetto](https://github.com/schombert/Project-Alice/blob/2ab79b171fbef5913eed7c901939da7e5d2ed1b8/src/scripting/effects.cpp#L3300-L3305) · [Quantizzazione](https://github.com/schombert/Project-Alice/blob/2ab79b171fbef5913eed7c901939da7e5d2ed1b8/src/economy/demographics.hpp#L12-L45)

**Victoria II 3.04.** Nella copia originale con SHA-256 `62d48c204364dd706584777c2e2b3c7ab3c5f1dd0170872554943575d53d6648`, l'analisi statica della vtable di `CAnyPopEffect` porta al ramo nazionale `0x0089943A`, che percorre l'elenco delle province possedute e le liste dei POP per tipo, senza filtri di cultura o di colonia nello script. `CLiteracyEffect` (`0x00894350`) somma alla literacy corrente il valore letto in millesimi e convertito in punto fisso con unità `1/32768`. Gli incrementi memorizzabili sono `327/32768` e `655/32768`. Il setter (`0x00965240`) limita l'esito a `[328/32768, 1]`. Scala interna e limite inferiore spiegano le piccole differenze numeriche fra i motori. [Documentazione degli effetti V2](https://github-wiki-see.page/m/nntoan/nwomod/wiki/List-of-effects#literacy) · [Provenienza del binario 3.04](https://github.com/maxioten/Victoria2-Reverse-Engineering/blob/main/Engine/script-execution-boundaries.md)

Le sei composizioni risolvono entrambi gli ID una sola volta dallo stesso `China.txt`. Rispetto al checkpoint del Task 36, le opzioni mantengono prestigio +10/+15, flag e modificatori. Il flag di Baihua abilita la seconda decisione e gli effetti si sommano sullo stesso POP se è destinatario di entrambi al momento dell'applicazione. Le verifiche deterministiche hanno controllato lo scope, la singola applicazione, l'esclusione dei POP esterni e i valori iniziali 0, 0,01, 0,50, 0,98, 0,99 e 1 con effetti separati e sequenziali. Gli esiti numerici sono quelli dei modelli statici dei due motori. Il log archiviato attesta la compilazione senza le due segnalazioni storiche. L'applicazione degli incrementi in partita resta senza verifica runtime. La correzione è già condivisa con upstream e non richiede una patch del fork.

### REG_MOD — Rimozione di regency_government

**Corretto nei dati · P3 · Core e Timeline · Limite runtime documentato.** `regency_government` era la reggenza di HPM e di `Legacy/Test`. TGC lo usò nelle rivoluzioni nel marzo 2020 (`d16334a85`, poi `261d577da`), con un produttore temporaneo in `GovernmentFlavor.txt` eliminato da `084b71992`. Il fork reimportò i lettori dal file teocratico di Test in `7612ca00d`; `978d0ed7e` portò il totale a 20 coppie. La vecchia chiave è priva di definizione e produttore correnti. Il nuovo effetto nazionale rimuove `regency_modifier`, la reggenza effettiva, dopo l’instaurazione della teocrazia.

**Brasile.** `8002` richiede un governo monarchico effettivo e la reggenza, anche quando l’opzione accoda `8003`. `8003` e `8005` verificano di nuovo governo e reggenza quando applicano gli effetti, anche se erano già accodati. `8004` conserva la marcatura anticipata di `pedro_ii_crowned` e la programma solo nel contesto valido. `8006` e `8007` conservano i trigger con reggenza e verificano lo stato corrente se l’opzione era già aperta. `8008` richiede il Brasile monarchico sia nel trigger sia all’applicazione del beneficio, anche con `child_emperor` storico. Le verifiche usano le sei forme monarchiche effettive. La condizione sugli effetti passa dalla capitale posseduta al suo proprietario una sola volta. I flag storici restano disponibili nei salvataggi.

**Traccia e verifiche.** Eliminati 20 dei 40 contenitori `random_owned`, con scomparsa attesa di 40 errori Alice (log storico 52–129, a coppie alterne). La variazione delle estrazioni diplomatiche successive è accettata. Confronto strutturale, validator, drift in entrambe le direzioni, quattro composizioni e 11 test Extender superati. Audit identico a `7796f9a7f` (0 FAIL, 1.828 WARN, 2.972 INFO). La conferma da scenario rigenerato Alice 1.3.0 e il comportamento in Victoria II 3.04 restano non osservati per questo intervento, comprese opzioni già aperte, consegna degli eventi accodati e caricamento di salvataggi precedenti. In Alice la consegna a scadenza è distinta dagli effetti dell’opzione. [Rivoluzioni](../TGC/events/Revolution_Event_Theocracy.txt#L38) · [Brasile](../TGC/events/BRZFlavor.txt#L1) · [Compilazione e ambiti Alice](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/parsing/effect_parsing.cpp#L618-L654) · [Coda Alice](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/scripting/events.cpp#L474-L493)

### SANTA_MOD — Rimozione di santa_ana_rule

**Corretto nei dati · P3 · Core e Timeline · Limite runtime documentato.** `santa_ana_rule` era il modificatore del governo di Santa Anna in HPM e `Legacy/Test`, applicato da `44805` e letto dalla cattura texana. Le coppie di rimozione di TGC del marzo 2020 (`d16334a85`, poi `261d577da`) ricomparvero nel fork con l’importazione del file di Test (`7612ca00d`, estesa da `978d0ed7e`). La vecchia chiave è priva di definizione e produttore correnti. Le rivoluzioni teocratiche cancellano `santa_anna_in_charge` solo se il proprietario della capitale selezionata è MEX. La deposizione lascia indipendente `santa_anna_dead`. Le nuove catture richiedono ancora il flag di governo e le rivolte possono usare `fight_the_power`. Le opzioni di una cattura già avviata mantengono la propria logica.

**Traccia e verifiche.** Eliminati gli altri 20 contenitori `random_owned`, con scomparsa attesa di 40 errori Alice (log storico 54–131, a coppie alterne). Il filtro deterministico sulla capitale evita la divergenza di `any_country`, che in un evento Alice può escludere il paese dell’evento. Accettata la conseguente variazione delle estrazioni successive. Si applicano gli esiti statici e le verifiche runtime riportati in REG_MOD. Da verificare anche il caricamento di salvataggi con cattura già aperta o provenienti da una composizione esterna con la vecchia chiave attiva. [Catena messicana](../TGC/events/MEXFlavor.txt#L717) · [Selezione paesi Alice](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/scripting/effects.cpp#L323-L357) · [Flag nazionale Alice](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/scripting/effects.cpp#L2054-L2057)

### EVENT_ORPHAN — Eventi definiti senza ingresso verificato

**Riesame statico completato · residui aperti con criteri per ID.** Il log e il catalogo originali identificano 48 ID. Tutti sono definiti una sola volta in ciascuno dei quattro profili. Il [riesame tecnico](event_orphan_review.md) conserva composizione, confronto upstream, stati per i due motori e ingressi per ID.

- **Yinxu, riesame statico concluso.** Il Task 13 ha confermato l'assenza delle tre firme Yinxu nei due profili Alice. Il Task 16 ha confermato concessione e persistenza in Alice core e il dispatch della richiesta verso QNG dalla fixture pulita del ramo B. Scelta B, chiusura e altre composizioni restano prive di riscontro in partita. Interruzione per decisione progettuale. [Esito e fixture](event_orphan_review.md#yinxu--esito-del-task-16)
- **Yinxu, presentazione.** Corrette la localizzazione di `201091` e l’immagine di `201092`. [Evidenze statiche](event_orphan_review.md#difetti-e-condizioni-di-riesame)
- **Inattivi per scelta già attestata.** `2610`, `9000007–9000009`, `83`, `500002`, `500007`, `500131`, `500134` e `500201`. I due test amazzonici `8500/8501` sono riservati alla diagnostica, con uso effettivo da accertare.
- **THE_AMAZON_FOREST.** Correzione geografica verificata staticamente. Il reset diagnostico `8501` resta aperto per `QQQ`, invocabilità e portata della rimozione di proprietà. [Evidenza e condizioni di riesame](event_orphan_review.md#the_amazon_forest-e-reset-diagnostico)
- **Indus, ingresso e chiusura corretti staticamente.** La sovrapposizione del reticolo idrografico colloca Harappa in 1227, Lahore. La decisione diplomatica raggiunge `201080` sul proprietario corrente e le due opzioni rispondono al richiedente. Le guardie preservano la chiusura di `201086` anche con risposte pendenti. Rimangono da definire il comportamento AI, le richieste simultanee e i pagamenti in rapporto agli altri scavi. [Cartografia, scope e residui](event_orphan_review.md#indus-e-harappa)
- **Limite di Alice ufficiale 1.3.0.** Il difetto di registrazione e dispatch di [BATTLE_EVENT](#battle_event--catena-della-cattura-di-santa-anna) blocca `44841–44844` sulla 1.3.0. L'evidenza dei target correnti si ferma prima della campagna.
- **Altri casi indeterminati.** 26 ID, per i quali manca un ingresso previsto verificabile o una decisione su destinatario, requisiti e conseguenze. Le prove di ripresa sono nell’[inventario](event_orphan_review.md#inventario). Per `500007` la correzione testuale locale di `068c8cabf` resta pertinente a un eventuale riuso; la PR #435 riguarda `203903`.

**Traccia.** 0 errori e 48 warning storici, log 211–221, 236–251, 253–256, 273–288, 291. Il Task 13 riscontra 45 warning di questa coorte in ciascun profilo. L’[inventario](event_orphan_review.md#inventario) conserva la corrispondenza log–ID. [Confronto Task 13](event_orphan_review.md#confronto-diagnostico-alice-130)

**BRZ 8502/8503 — chiusa come eccezione intenzionale nel Task 7.** Il commit `3b9e5658d` introdusse entrambe le definizioni nella PR #416, integrata upstream da `2f74af937`. Il merge del fork `b2b00053a` le lasciò escluse. Nell’upstream `85f173164` la ricerca degli ID nelle sorgenti runtime trova solo le due definizioni `is_triggered_only`. Nessun ingresso in decisioni, effetti evento o on-action e nessun lettore di `enslaved_farmers`. Entrambi riusano titolo, descrizione e immagine dell’evento indipendente 14530 «Colonial Crisis». Gli effetti indicano un’intenzione di imporre la schiavitù e il peonaggio al paese destinatario, senza una motivazione di progetto attestata. Le composizioni effettive del fork hanno zero definizioni o chiamanti per 8502/8503. Il test amazzonico 8500 risale a `c7d778258`, conserva una sola definizione nei quattro profili e non ha collegamenti con i due eventi. [Introduzione](https://github.com/The-Grand-Combination/The-Grand-Combo/commit/3b9e5658da10dd0c6a4340daa50cc2a6b1b1cf53) · [Fork](https://github.com/Dumcem/The-Grand-Combo/commit/b2b00053a) · [Definizioni upstream](https://github.com/The-Grand-Combination/The-Grand-Combo/blob/85f173164fe2ef635c78eac48880d79fcaa9ebd7/TGC/events/BRZFlavor.txt#L6483-L6555) · [Origine del debug](https://github.com/The-Grand-Combination/The-Grand-Combo/commit/c7d778258bda672dfbae381247f159169a5e8701)

**Destinatari e POP.** In caso di invocazione, ogni paese nazionale in scope sarebbe idoneo, compresi BRZ e KPB. Mancano limiti per tag, data, continente, colonia, cultura o riforma già approvata. La conversione prende tutti i gruppi `farmers` e `serfs` delle province possedute, lasciando fuori gli altri tipi. La marcatura dello stato è fuori da `any_pop` e raggiunge anche stati senza POP candidati. Come misura del perimetro, nei dati storici del 1° gennaio 1836 le 51 province BRZ contengono 151 gruppi `farmers` (somma dei campi `size` 785.600) e zero gruppi `serfs`. BRZ parte già con `peonage` e `yes_slavery`, mentre KPB ha `debtors_prisons` nei dati di storia. La definizione di `peonage` modifica fra l’altro il throughput RGO, l’attrazione migratoria e i bisogni quotidiani dei poveri. `yes_slavery` abilita `slavery_allowed` e riduce l’attrazione migratoria. In Alice, i POP `slaves` partecipano alla forza lavoro RGO e seguono regole demografiche distinte. Il flag nazionale registra soltanto l’esecuzione, senza impedirne la ripetizione. Il ritorno a `yes_slavery` scavalcherebbe la progressione brasiliana attraverso `freedom_of_womb` e l’abolizione, senza ripercorrere flag, variabili e modificatori della catena esistente. [Storia BRZ](<../TGC/history/countries/BRZ - Brazil.txt>) · [Storia KPB](../TGC/history/countries/KPB.txt) · [POP del Brasile](../TGC/history/pops/1836.1.1/Brazil.txt) · [Riforme](../TGC/common/issues.txt#L250) · [Decisioni](../TGC/decisions/Brazil.txt#L280) · [Abolizione](../TGC/events/BRZFlavor.txt#L1229) · [Forza lavoro RGO Alice](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/economy/economy_production.cpp#L175-L183)

**Alice 1.3.0.** Una definizione nazionale `is_triggered_only` senza scope assegnato da una chiamata non viene elaborata come evento pendente ordinario. Con uno scope nazionale valido, `any_owned` enumera le province possedute, `any_pop` valuta il tipo corrente dei POP nella provincia e `pop_type` scrive direttamente il nuovo tipo. `state_scope` risolve l’istanza della provincia. `is_slave = yes` in scope stato scrive il bit sulle province di quell’istanza appartenenti allo stesso proprietario, anche in una regione divisa. L’effetto politico imposta direttamente l’opzione nelle due categorie distinte (`debt_law` e `slavery`), quindi ricalcola regole e modificatori senza le verifiche del percorso ordinario di riforma. L’8502 muta POP e stati prima delle riforme. L’8503 imposta prima riforme e flag, marca tutte le istanze statali nazionali con `any_state`, poi ripete due volte il ciclo province. Il secondo filtro non seleziona i POP ormai `slaves`. La marcatura ripetuta resta una scrittura dello stesso bit, senza conversioni aggiuntive in quel flusso. [Risoluzione degli eventi](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/parsing/nations_parsing.cpp#L992-L1010) · [Elaborazione](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/parsing/nations_parsing.cpp#L1235-L1259) · [Iteratori POP e province](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/scripting/effects.cpp#L842-L930) · [Filtro sul tipo corrente](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/scripting/triggers.cpp#L3474-L3477) · [Istanza statale](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/scripting/effects.cpp#L1303-L1308) · [Marcatura](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/scripting/effects.cpp#L1895-L1899) · [Proprietà nella regione divisa](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/provinces/province_templates.hpp#L44-L53) · [Applicazione delle riforme](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/scripting/effects.cpp#L3050-L3056) · [Scrittura del tipo POP](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/scripting/effects.cpp#L3135-L3138)

**Victoria II 3.04.** La copia Steam ispezionata usa il binario SHA-256 `62d48c204364dd706584777c2e2b3c7ab3c5f1dd0170872554943575d53d6648`. Nei dati originali, `events/ACW.txt` attesta `any_owned` come effetto nazionale e `state_scope` come passaggio da provincia a stato con effetti sui POP. `events/OnAction.txt` usa l’effetto `is_slave` nella scelta per uno stato appena integrato. `decisions/ACW.txt` usa `any_state` e `any_pop` per gli effetti della Fugitive Slave Act e `pop_type` per l’arruolamento della brigata irlandese. Questi esempi sostengono la lettura degli scope, mentre conversione a `slaves`, rivalutazione nel secondo passaggio, ordine riforme-effetti e territori divisi restano da misurare sul binario e, se pertinente, con il Loader. La ricerca indipendente sullo stesso SHA-256 descrive iterazione territoriale ed esecuzione delle scelte per altre azioni. Le fonti consultate sulle estensioni del binario non forniscono una verifica diretta di 8502/8503. [Ricerca su Victoria II 3.04](https://github.com/maxioten/Victoria2-Reverse-Engineering/blob/main/Engine/script-execution-boundaries.md)

**Condizioni di riesame.** Riaprire se upstream introduce un ingresso attivo o il progetto approva esplicitamente una nuova meccanica. Prima di attivarla, definire destinatari, province, POP, ordine delle riforme e interazione con l’abolizione. Verificare su scenari isolati i due ordini di applicazione, le regioni divise e lo stato di POP, riforme e flag dopo l’effetto. Non conviene preparare una PR per riattivare o riscrivere gli eventi finché manca quel contratto. Nessun cambiamento agli script o ai salvataggi del fork.

### EVENT_DEBUG — Eventi di debug fuori dal flusso ordinario

**E · Bassa · P3 · Dati · Dati · Entrambe.** 14 eventi di test sono a invocazione esplicita. Impatto sul gioco ordinario assente per il perimetro esaminato. Disponibilità da console aperta.

Debug. Riesaminare se si verifica la console o cambia il caricatore. Stato Registrata.

**Traccia.** 0 errori e 14 warning. Log 222–235. [Debug.txt](../TGC/events/Debug.txt#L6) · [Alice · nations_parsing.cpp](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/parsing/nations_parsing.cpp#L1391-L1408)

### EVENT_MILITARY — Circuito di ingaggio di comandanti inattivo

**Chiusa · inattività intenzionale · classe E.** Upstream `a791895fea` commentò l'intera `EVTOPTE10000100`, unico ingresso esterno al circuito casuale. In ciascun profilo i 21 ID `10000100–10000120` sono definiti una sola volta come eventi nazionali `is_triggered_only`. I 16 ID `10000105–10000120` hanno soltanto chiamanti interni. In Alice 1.3.0 la risoluzione degli eventi pendenti elabora le definizioni raggiunte da uno scope di chiamata. Queste 16 definizioni generano quindi la firma storica «defined but never triggered». In Victoria II 3.04 l'ispezione degli ingressi esclude l'attivazione ordinaria e lascia aperta la chiamata esplicita da console o da salvataggi storici. Il circuito isolato non addebita denaro e non genera leader nel flusso ordinario. [Disattivazione upstream](https://github.com/The-Grand-Combination/The-Grand-Combo/commit/a791895feaf1f80d6f520b634021e759c0ba104a) · [Evento d'ingresso](../TGC/events/Military.txt#L431) · [Risoluzione Alice](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/parsing/nations_parsing.cpp#L1235-L1259)

**Percorso attivo.** `utility_menu` in `00_Setup.txt` è accessibile al giocatore fuori dal multiplayer. Apre `64`, poi `EVTNEXT` apre `65`. Le riaperture da `65` e la navigazione interna via `66` e `67` conducono allo stesso menu. `EVTOPTC65` seleziona una provincia posseduta e torna al proprietario per aprire `10000100` in assenza di `recently_hired_general`. Le opzioni A–D portano a `10000101–10000104`, ognuna con quattro livelli di difesa. Per un proprietario con `random_seed` intero da 1 a 100, una sola fascia tra 1–33, 34–66 e 67–100 seleziona il generale. Tutte le 48 coppie di tratti risolvono e sommano ai valori di attacco e difesa richiesti. I prezzi vanno da 5.000 a 5.000.000 e i minimi e massimi coincidono con i tooltip. I tre addebiti dell'ultima opzione, 2.000.000 + 2.000.000 + 1.000.000, risalgono all'introduzione del menu e corrispondono al prezzo totale indicato. Ogni acquisto riuscito applica `recently_hired_general` per 30 giorni. Per il controllo contestuale di cassa, proprietà, seed e cooldown, vedere MILITARY_HIRE_PAYMENT. [Decisione](../TGC/decisions/00_Setup.txt#L62) · [Menu](../TGC/events/JANFlavor.txt#L3343) · [Tariffe](../TGC/localisation/00_tooltips.csv#L77) · [Ultima opzione](../TGC/events/Military.txt#L1454)

**Proposta facoltativa.** `10000105` offre uscita gratuita oppure un addebito di 1.000.000 prima dell'estrazione. I gruppi hanno pesi 4.500, 5.000, 400, 99 e 1 su 10.000. Con una provincia idonea, l'estrazione accoda un premio dopo cinque giorni. Ciascuno dei 15 premi crea un leader nominato con tratti fissi, 13 generali e 2 ammiragli, poi torna al menu senza ritardo esplicito. Il ciclo attraversa il premio differito e può proseguire senza un limite di spesa, cassa minima o calendario propri. In Alice gli effetti creano effettivamente il leader per il paese in scope, e i richiami senza ritardo entrano nella coda del giorno corrente. Il limite di iterazioni per giorno non chiude il ciclo su più giorni. Per riaprire servono una decisione esplicita, prezzo e condizioni di pagamento approvati, regole per duplicati e concorrenza con il menu attivo, arresto e annullamento verificabili e riscontri sui due motori, incluse le code dopo salvataggio. L'inattività è condivisa con upstream e non richiede una PR. [Circuito](../TGC/events/Military.txt#L1517) · [Creazione dei leader in Alice](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/scripting/effects.cpp#L4791-L4810) · [Accodamento](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/scripting/effects.cpp#L4226-L4240) · [Dispatch differito](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/scripting/events.cpp#L474-L492)

**Traccia e verifiche.** 0 errori e 16 warning storici, log 257–272. A `6b33bfc48`, i quattro inventari contengono lo stesso `Military.txt` e lo stesso `USSFlavor.txt` core. La Timeline sovrascrive `00_Setup.txt` e conserva `utility_menu` identico. Loader sostituisce `JANFlavor.txt` e conserva l'ingresso di reclutamento. Sono stati verificati 35 archi verso i 21 ID e nessun ingresso nel circuito casuale. Superati gli 11 test Extender e il drift nei due sensi con `--fail-on-warn`, con 0 FAIL e 0 WARN per direzione. Le composizioni Loader sono per 3.04. La verifica Alice si riferisce al codice 1.3.0 e ai due profili condivisi. [Menu Loader](../TGCScriptExtender/events/JANFlavor.txt#L3392) · [Setup Timeline](../TGC_Timeline_1966/decisions/00_Setup.txt#L62) · [Contratti dei profili](deployment/script_extender_profile.md#contratti-dei-consumatori) · [Diagnostica Alice](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/parsing/nations_parsing.cpp#L1391-L1408)

### MILITARY_HIRE_PAYMENT — Addebito e idoneità nel reclutamento attivo

**Corretta negli script · verifica statica per 3.04 e Alice 1.3.0.** Prima della correzione la scelta finale addebitava il prezzo anche con seed assente o fuori fascia e senza province. Con una provincia, il seed invalido consumava anche il cooldown. L'ingresso da `65` controllava il cooldown, mentre le opzioni finali ammettevano un nuovo addebito anche da finestre già aperte. In Alice il vecchio effetto poteva rendere negativa la cassa del giocatore o azzerare quella dell'AI. Il percorso nativo 3.04 applica il delta direttamente alla cassa.

| Attacco / difesa | +0 | +1 | +2 | +3 |
| --- | ---: | ---: | ---: | ---: |
| +0 | 5.000 | 15.000 | 50.000 | 500.000 |
| +1 | 10.000 | 25.000 | 100.000 | 1.000.000 |
| +2 | 50.000 | 100.000 | 250.000 | 2.000.000 |
| +3 | 250.000 | 1.000.000 | 2.000.000 | 5.000.000 |

**Contratto.** Ogni scelta verifica nel `limit` di `random_owned` il saldo del proprietario, l'assenza del cooldown e la fascia del seed corrente. Il selettore esegue il corpo per una sola provincia posseduta idonea. Il proprietario riceve un generale, viene addebitato e ottiene il modificatore di 30 giorni nello stesso blocco di effetti. Con almeno un territorio, un seed valido e saldo pari o superiore al prezzo, la scelta riesce. Negli altri casi la scelta non produce effetti. Le istanze pendenti restano gestite dai motori. La seconda scelta entro il cooldown trova già attivo il modificatore. Le tre fasce originarie sono `[0.99, 33.01)`, `[33.99, 66.01)` e `[66.99, 100.01)`, quindi gli interi 1–33, 34–66 e 67–100 prodotti da `6210` e `52`. Seed assente o zero, valori sotto o sopra le fasce e valori frazionari negli intervalli scoperti non consentono un acquisto. Le 48 coppie di tratti, il nome John Cena, i prezzi, i testi e il circuito inattivo sono quelli originari. [Seed iniziale](../TGC/events/JANFlavor.txt#L30) · [Seed periodico](../TGC/events/JANFlavor.txt#L1932) · [Ingresso](../TGC/events/JANFlavor.txt#L3442) · [Tariffe](../TGC/localisation/00_tooltips.csv#L77) · [Effetti](../TGC/events/Military.txt#L520)

**Motori.** In 3.04 Steam la disassemblazione di `CMoneyTrigger::Evaluate` (`0x008DDA40`) mostra un confronto inclusivo a 64 bit con il saldo. `CTreasuryEffect::Execute` (`0x00896580`) converte invece un operando intero con segno a 32 bit, in millesimi, prima dell'addizione al saldo. Il prezzo massimo viene quindi riscosso in un unico acquisto, usando i tre delta originari da 2.000.000, 2.000.000 e 1.000.000 consecutivi e subordinati al controllo del prezzo intero. `CRandomOwnedEffect::Execute` (`0x0088B3D0`) esegue il corpo su un solo candidato e `CDefineGeneralEffect::Execute` (`0x0088CBE0`) aggiunge il leader al paese in scope. Alice usa il saldo nativo in virgola mobile per confronto e addebito. Il suo gestore legge e consuma ciascuna scelta pendente prima di eseguire gli effetti, e `allow_multiple_instances` disattiva il filtro dei duplicati in coda. In 3.04 il riscontro pubblico identifica il confine tra selezione ed esecuzione. La disponibilità effettiva di finestre sovrapposte, la resa dei tooltip condizionali e l'applicazione in partita non sono coperte dai controlli statici. [Selettore Alice](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/scripting/effects.cpp#L886-L906) · [Cassa Alice](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/scripting/triggers.cpp#L2816-L2828) · [Addebito Alice](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/scripting/effects.cpp#L1930-L1938) · [Creazione Alice](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/scripting/effects.cpp#L4791-L4800) · [Opzioni Alice](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/scripting/events.cpp#L14-L31) · [Ricerca su Victoria II 3.04](https://github.com/maxioten/Victoria2-Reverse-Engineering/blob/main/Engine/script-execution-boundaries.md#selected-event-option-execution)

**Verifica e upstream.** La regressione deterministica copre le 16 opzioni, gli estremi delle fasce, la proprietà, la soglia di cassa, il cooldown e due scelte pendenti valutate in sequenza. I sei inventari condividono lo stesso file pagante, incluse le composizioni Loader e quelle Alice dedicate. La correzione è generica e merita una PR upstream circoscritta dopo autorizzazione, mantenendo separata ogni modifica futura di presentazione. [Regressione](../tools/tests/test_military_hire_payment.py)

### PICTURE — Immagine di form_soviet_union assente

**Chiusa · C · Bassa · P3 · Sorgenti · Dati · Entrambe · Blocco No.** Il commit upstream [`4697a9b03`](https://github.com/The-Grand-Combination/The-Grand-Combo/commit/4697a9b03bfa0f20b46ceecbc6e9976452a45564) introdusse `picture = form_soviet_union` senza la risorsa. La ricerca storica di DDS, TGA e PNG omonimi nel repository e nell'installazione Steam con A House Divided e Heart of Darkness non aveva trovato corrispondenze. Il fork ha aggiunto il DDS approvato in `e7ef8ca2b`. Il riesame del Task 4/46 a `cae3e2e18` conferma la risoluzione a livello di sorgenti e dati statici.

La ricerca storica individuò `Unused Files/DecisionImages/transition_to_soviet_union.dds` (95 × 95, foto di gruppo con insegna in cirillico). Era in `TGC/gfx/pictures/decisions/` nel 2020, fu spostato fra le immagini inutilizzate nel 2021 e rimosso nel 2023, prima dell'introduzione della decisione nel 2025. La foto rimane un riferimento storico di provenienza, redistribuzione e collegamento con la decisione non accertati. L'altro DDS storico, `soviet_cities.dds` (90 × 90), mostra una scena di propaganda industriale.

Cronologia dei DDS storici. [Aggiunta](https://github.com/The-Grand-Combination/The-Grand-Combo/commit/5d4f5c4fab98c6eadd16a87176ae18a955cfd325) · [Spostamento](https://github.com/The-Grand-Combination/The-Grand-Combo/commit/862bd5119719b9a01f9d6cd96b41595bc1e66926) · [Rimozione](https://github.com/The-Grand-Combination/The-Grand-Combo/commit/319e7144d717d9a1c2ae5455a427b0de6a2c38fb)

**Asset e profili.** Il DDS coincide byte per byte con il blob di `e7ef8ca2b`. L'intestazione e i 36.228 byte confermano 95 × 95 px, ARGB8888 non compresso, pitch di 380 byte, nessuna mipmap e alfa interamente opaco. SHA-256 `5e4c98223a344b80e1d8097304312ac020b05edc7483205956ced8a2384fb45c`. Il riscontro originario conserva il confronto RGB con il PNG approvato. I cataloghi di deployment risolvono la decisione e il DDS del core in `core`, `core+1966`, `core+extender` e `core+extender+1966`, oltre che nei due assemblati Alice dedicati. La Timeline dipende dal core e non sostituisce le directory interessate. Gli inventari effettivi non contengono override o omonimi concorrenti per la risorsa. [DDS](../TGC/gfx/pictures/decisions/form_soviet_union.dds) · [RUS.txt](../TGC/decisions/RUS.txt#L1984) · [TGC.mod](../TGC.mod) · [Timeline 1966](../TGC_Timeline_1966.mod)

**Motori.** L'icona nativa `establish_the_sovnarkom.dds` della copia Steam 3.04 ha le stesse dimensioni e lo stesso formato pixel con le stesse maschere. In Alice 1.3.0 il parser cerca il DDS nella directory delle immagini delle decisioni. Il caricatore texture prova il DDS anche quando il riferimento interno usa il suffisso `.tga` e il decodificatore supporta le maschere del DDS non compresso a 32 bit. [Alice · parser](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/parsing/parsers_declarations.cpp#L2089-L2122) · [Caricamento texture](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/graphics/texture.cpp#L783-L819) · [Decodifica a 32 bit](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/graphics/texture.cpp#L345-L379)

**Limite runtime.** Il warning storico di Alice è documentato nei log del Task 52, riga 162 per core e 207 per core + Timeline. Nei sorgenti il warning scatta quando tutti i formati candidati sono assenti. Il DDS presente soddisfa quel controllo staticamente. La scomparsa del warning in uno scenario rigenerato e la resa dell'immagine in Victoria II 3.04 restano non osservate. Nessuna decisione tecnica dipende oggi da queste osservazioni. Riesaminare la risoluzione del riferimento se una modifica di codice o composizione la mette in dubbio, oppure se ricompare il warning o viene segnalata un'immagine assente o illeggibile su un deployment verificato. [Criterio del laboratorio](deployment/runtime_lab_matrix.md#criterio-di-necessità-delle-prove-live)

Provenienza, questione distributiva e candidatura upstream sono registrate nella [scheda PICTURE del registro upstream](upstream_delta_register.md#picture--provenienza-e-redistribuzione).

### EMPTY_ALLOW — Condizione allow vuota in Russia

**E · Bassa · P3 · Sorgenti · Motore · Entrambe.** La chiave nulla dà la stessa eleggibilità dell’assenza del blocco in Alice. Il warning del Task 32 è slittato alla riga 1991.

Decisioni. Riesaminare se cambia il consumatore di allow. Stato Registrata.

**Traccia.** 0 errori e 1 warning. Log 210. [RUS.txt](../TGC/decisions/RUS.txt#L1991) · [Alice · parsers_declarations.cpp](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/parsing/parsers_declarations.cpp#L2314-L2319) · [Alice · commands.cpp](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/gamestate/commands.cpp#L2118-L2130)

### FACTORY_STATE — Presenza di fabbriche nello stato

**Corretta staticamente · Alice 1.3.0, core e Timeline.** Le rivolte 10150 e 200049 richiedono almeno una fabbrica costruita, anche chiusa. I due controlli statali generici di Alice invocano un helper che restituisce sempre vero. L'overlay assembla un unico trigger statale con i 35 tipi di fabbrica effettivi e lo usa negli otto controlli. Il consumatore per tipo cerca istanze nelle sole province possedute dal titolare dello stato. Esclude stati vuoti, cantieri senza fabbrica completata e fabbriche di altri titolari in una regione divisa. Il test verifica l'inventario dei tipi nelle due composizioni e limita le sostituzioni agli otto controlli. [Helper generico](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/economy/economy_stats.cpp#L1281-L1289) · [Ricerca per tipo](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/economy/economy.cpp#L387-L399) · [Trigger](<../tools/deploy/alice_overlay/scripted triggers/tgc_state_has_completed_factory.txt>)

I quattro profili Victoria II 3.04 conservano `has_factories = yes`. Il valutatore Steam 3.04 a `0x009013e0` confronta il conteggio della lista dello stato con il booleano. Il cantiere della prima fabbrica entra nella lista prima del completamento. Il distinto `has_building = factory` a `0x008ce600` richiede, nello scope statale, un livello positivo, meno di 11 giorni senza input e assenza di chiusura manuale. In scope solo provinciale legge le strutture provinciali. La differenza sul primo cantiere fra i profili TGC è approvata. Le evidenze TGC restano statiche. [Catalogo dei valutatori 3.04](https://github.com/maxioten/Victoria2-Reverse-Engineering/blob/main/Engine/data/trigger-vtables.txt) · [Struttura delle fabbriche](https://github.com/maxioten/Victoria2-Reverse-Engineering/blob/main/Economy/object-storage.md)

**Alice dopo 1.3.0 · contributo upstream FACTORY_STATE.** Alla revisione
`ed7941d246198687d44ac07d4770eedfd2daecdf` i due helper generici restituiscono sempre vero.
La PR #2364 propone il commit `4f5a62e574b1f73a814503eec9a48c119b052607`
del branch `Dumcem/Project-Alice:codex/factory-presence-triggers` verso il `main`
ufficiale. L'helper statale legge fabbriche costruite e cantieri nelle province
dell'effettiva istanza statale e termina al primo riscontro. L'helper
provinciale legge la singola provincia. L'alias scriptato Alice
`has_building = factory` conserva lo scope statale anche quando parte da una provincia.
[PR #2364](https://github.com/schombert/Project-Alice/pull/2364) · [Commit pubblicato](https://github.com/Dumcem/Project-Alice/commit/4f5a62e574b1f73a814503eec9a48c119b052607) · [Disattivazione del 2025](https://github.com/schombert/Project-Alice/commit/64615ec85e8a51596f34904dd21e7256569f1d9b)

Le build locali Windows Debug e Release SSE e le fixture per trigger nativi
scalari e vettoriali, FIF e controlli per tipo sono passate. L'audit indipendente
ha verificato anche 93 asserzioni su funzioni generate da LLVM in Windows Release SSE.
Nel benchmark dell'helper la penalità sugli stati vuoti si è ripetuta. Nel
modificatore POP sintetico, le mediane nei due ordinamenti sono 11,82–14,99 ns
per POP con il ripristino, 12,03–19,49 ns con la scansione storica e 3,74–3,94 ns
con lo stub. Le differenze appaiate rispetto alla scansione storica cambiano segno
fra le esecuzioni. Nei modificatori POP di TGC figurano 54 occorrenze, fra cui
nove nei pesi provinciali di destinazione. Più destinazioni possono ripetere la
verifica per lo stesso stato. Restano da misurare il costo del ciclo POP e da
verificare il comportamento del JIT in campagna.
[Percorso POP di Alice](https://github.com/schombert/Project-Alice/blob/ed7941d246198687d44ac07d4770eedfd2daecdf/src/economy/demographics.cpp)

Al 30 novembre 2026, Build Matrix e Build AppImage sulla #2364 risultano
`action_required` con zero job avviati. Compilazioni, packaging e test
automatizzati in CI restano senza riscontro per questo commit.
[Build Matrix](https://github.com/schombert/Project-Alice/actions/runs/46486111940) · [Build AppImage](https://github.com/schombert/Project-Alice/actions/runs/46486111965)

Il predicato generico ripristinato nel checkpoint Dumcem può correggere regole statali anche fuori dai due eventi TGC, incluse promozione e migrazione dei POP. Per le rivolte TGC si conservano i due carrier e il predicato per le fabbriche completate. Il predicato generico conta anche i cantieri. L'eventuale sostituzione richiede un controllo equivalente sui runtime supportati oppure una decisione esplicita sui cantieri. [Esito Task 09](#alice-task-09)

Un commento del 1º dicembre 2026 ricorda possibili ragioni ulteriori rispetto alle prestazioni per la disattivazione di `has_factory`. Il commento non le identifica. La motivazione storica resta aperta e il contratto tecnico verificato resta quello già documentato. [Commento alla PR #2364](https://github.com/schombert/Project-Alice/pull/2364#issuecomment-7316450652)

### CARRINGTON_SCHEDULING — Annuncio storico del settembre 1859

**Riattivata con verifica statica · entrambi i motori · core e Timeline.** Il progetto ha approvato una sola tempesta intorno al 1º settembre 1859. La vecchia decisione spettava a UTI, priva di province e quindi saltata dalla valutazione IA ordinaria. La ricorrenza giornaliera `53`, avviata da Jan Mayen, esegue il ramo alla prima ricorrenza utile di settembre 1859. Alice numera i mesi da 1, quindi il filtro usa 9 e nega 10. Il binario Steam 3.04 numera da 0, quindi usa 8 e nega 9. Il confronto inclusivo `corrente >= soglia` è verificato per anno e mese in entrambi i motori. Una campagna con la ricorrenza attiva raggiunge la finestra il 1º settembre. Un vecchio salvataggio senza flag ripreso durante settembre può eseguire il ramo al primo aggiornamento utile. Da ottobre la finestra è chiusa. La guardia si imposta anche se non esistono paesi idonei o grandi potenze, evitando recuperi tardivi dopo nuove invenzioni.

**Salvataggi compatibili.** Il flag storico `carrington_event_fired` impedisce di riattivare la tempesta. L'ID `21501` conserva notizia e scelta. Un'istanza vecchia in coda o già aperta può ancora mostrare l'annuncio, ma la sua opzione non riapplica il modificatore. Se la versione storica aveva registrato il flag prima di applicare il modificatore, quel salvataggio conserva l'annuncio senza recupero degli effetti. I modificatori già applicati restano nello stato salvato. Un vecchio salvataggio privo sia del flag sia di una traccia interrogabile di un popup pre-guardia può ancora mostrare una notizia storica aggiuntiva, senza ripetere gli effetti.

**Evidenza.** In 3.04 i confronti `CMonthTrigger` (`0x008BA9DA–0x008BA9DE`) e `CYearTrigger` (`0x008BA425–0x008BA428`) confrontano il valore corrente con il letterale e usano `SETGE`. L'audit delle sei composizioni controlla il carrier Loader, la stessa ricorrenza e le condizioni di calendario. Non sono stati generati scenari né avviati i motori. [Aggiornamento core](../TGC/events/JANFlavor.txt#L2491) · [Aggiornamento Loader](../TGCScriptExtender/events/JANFlavor.txt#L2441) · [Trigger Alice](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/parsing/trigger_parsing.hpp) · [Calendario Alice](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/common_types/date_interface.cpp)

### CARRINGTON_RECIPIENTS — Effetti separati dall'annuncio

**Corretta staticamente · entrambi i motori · core e Timeline.** L'aggiornamento seleziona una provincia del paese che lo esegue. Da quello scope visita i paesi esistenti, applicando `magnetic_interference` per 60 giorni a chi possiede `early_railroad` e `telegraph_coordination`. Solo dopo, una grande potenza esistente estratta a caso riceve la notizia. Può essere priva dei requisiti tecnici. Se non esistono grandi potenze, gli effetti sugli altri paesi si applicano ugualmente. Se nessun paese soddisfa i requisiti, si può ricevere la notizia senza modificatori. In 3.04 `CRandomOwnedEffect` azzera lo scope nazionale del figlio (`0x0088B435–0x0088B457`) e i selettori nazionali escludono solo il paese nello scope in ingresso. Alice usa la variante provinciale dei due selettori. Il proprietario della provincia passa quindi dagli stessi filtri di tutti gli altri. [Selettori Alice](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/parsing/effect_parsing.cpp#L137) · [Notizia](../TGC/events/NaturalDisasters.txt#L42)

### GREAT_WAR_ALLIANCE — Rimosso il filtro obsoleto del 96025

**Risolta a livello statico · limite runtime documentato.** Il lettore di `great_war_temp_alliance` è attestato almeno dal 2015 e compare nella storia TGC con l'importazione `4e64f2e8f` del 2020. Legacy conserva il lettore. Nei quattro profili supportati e nei dati storici ispezionati non è emerso un produttore attivo. Il core e l'overlay Extender rimuovono il solo controllo nel selettore del 96025 e il manifest registra l'impronta aggiornata. L'upstream ha già applicato la stessa rimozione in `b96f4838c`, perciò una PR sarebbe duplicata. [Attestazione del 2015](https://github.com/vic2mod/ParadoxPlazaMod/blob/24ca8dca9ab3af09e478221ef15c86947f20a4fa/ParadoxPlazaMod/events/GreatWar_Events.txt#L1823) · [Rimozione upstream](https://github.com/The-Grand-Combination/The-Grand-Combo/commit/b96f4838c901c106c525c23aa123100a4b40d9b1)

**Verifiche.** Il confronto statico conferma la stessa selezione a flag assente. Con il flag presente, un candidato che supera tutti gli altri filtri torna selezionabile. Il confronto byte per byte, normalizzati i fine riga, conferma che gli altri filtri, gli scope, gli inviti ripetuti e le assegnazioni e cancellazioni di `enemy_of_my_enemy` e `calling_all_allies` conservano lo stesso script. Superati il validator 1966, il drift in entrambe le direzioni senza FAIL o WARN, gli 11 test Extender e l'assemblaggio delle quattro composizioni con verifica dell'hash. Audit pari alla baseline per esiti e riepiloghi (0 FAIL, 1.828 WARN, 2.972 INFO). Nessuna occorrenza residua nelle sorgenti runtime. La compatibilità del cambio è sostenuta staticamente per Alice 1.3.0 e Victoria II 3.04. La deduplicazione della coda di Alice opera per evento, destinatario e data finché l'evento è in coda. La consegna in Victoria II 3.04 e il comportamento delle istanze pendenti non sono stati verificati in gioco. [Coda Alice](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/scripting/events.cpp#L460-L492)

**Limite dell'evidenza.** Caricamento dei profili, inviti pendenti e stati storici o esterni con il flag restano non osservati. Usare fixture compatibili già disponibili se emerge un problema concreto. Gli inviti duplicati restano fuori dal perimetro della correzione.

### LTU_CORE_CLEANUP — Ordine della pulizia SIC e PAP

**Corretta staticamente · core e Timeline · Victoria II 3.04 e Alice 1.3.0.** Nell'opzione C di `10417`, upstream visitava i core SIC di un tag estinto e rimuoveva invece PAP. La correzione ortografica del fork (`0500fc93e`) rimuoveva il core corretto prima di poterlo convertire in un core LTU. Lo stesso ordine affliggeva PAP. Ora ciascun ramo per un tag estinto converte prima i suoi core sulle province possedute dal decisore e rimuove poi i core residui. Le conversioni successive per i tag esistenti conservano posizione e condizioni. Proprietà, diplomazia e core estranei restano fuori dagli effetti.

**Verifica.** Il modello indipendente su 16.384 combinazioni copre due tag, quattro province, proprietà LTU o terza, core sovrapposti e un core estraneo. La correzione cambia 6.861 esiti di proprietà dei core rispetto al fork precedente e conserva lista e ordine dei candidati di ogni estrazione. La conversione deterministica opera nel ramo casuale che già esisteva. Nel binario 3.04 il contesto letterale accetta il tag registrato anche senza territorio (`0x00876265–0x00876293`), mentre `exists` controlla il territorio posseduto. `CAllCoreEffect` salva il successore prima degli effetti (`0x0088A67A`) e la rimozione elimina il nodo corrente (`0x004B644F–0x004B64B5`). Alice raccoglie le province prima di modificarle. Le sei composizioni usano lo script del core. Nessuna prova in gioco. [Evento](../TGC/events/FRAFlavourExtra.txt#L875) · [Iterazione Alice](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/scripting/effects.cpp#L970-L1015) · [Regressione](../tools/tests/test_upstream_task49.py)

### PETROGRAD_LEGACY — Premi già riscossi nei salvataggi storici

**Aperta · Dati · Entrambi.** Prima di `837a451a0`, il ripristino cancellava `peters_city_renamed` e non lasciava un flag sul sovrano. Un salvataggio dopo quel ciclo può avere gli stessi flag di uno senza premi pregressi. Se tornano i requisiti, ciascun paese può riscuotere ancora una volta prima che scatti la propria nuova guardia. Il solo flag storico blocca ancora la rinomina russa finché è presente. Riaprire la migrazione solo con un indicatore persistente affidabile per paese e per singolo premio, verificato su salvataggi compatibili. [Matrice del riesame](upstream_delta_register.md#petrograd--decisioni-e-rinomine-della-provincia-994)

### PETROGRAD_NAME_STATE — Nome visibile e flag nazionale divergenti

**Confermata staticamente · Dati · Entrambi · Politica conservata.** L’opzione di rinomina dell’evento 16 può applicare il ramo del vassallo di un germanico dopo il ramo Petrograd pur lasciando acceso `peters_city_renamed`. Il sovrano idoneo vede quindi una decisione di ripristino quando la mappa mostra già St. Petersburg. Un trasferimento di 994 può perdere il collegamento con il flag del cedente; se il nuovo proprietario non ha un ramo applicabile, il passaggio periodico lascia il nome precedente. L’evento non assegna i premi. Riaprire se viene richiesto che nome e idoneità coincidano o che lo stato della rinomina segua la provincia attraverso le cessioni. Verificare anche la regione divisa, poiché Alice modifica la definizione regionale condivisa. [Evento 16](../TGC/events/Renaming.txt#L1743) · [Decisione germanica](../TGC/decisions/RUS.txt#L5368)

### GOLD_RUSH_SCOPE — Proprietà divisa e trasferimenti durante la corsa all'oro

**Aperta · Dati e motore · Entrambi.** Il percorso globale già presente nel fork può abilitare un proprietario di San Francisco estraneo alla refutazione, anche esterno a MEX/CAL/DES/TEX/USA. La refutazione di TEX o DES non richiede la proprietà di San Francisco. La proprietà della 104 determina il destinatario, mentre i cinque effetti provinciali possono raggiungere altri sovrani e i POP si limitano ai possedimenti del destinatario. Si conserva l'idoneità territoriale dimostrata e il pacchetto per ID. Riesaminare il filtro soltanto con una regola di progetto per paesi terzi e regione divisa che preservi le cessioni attese. In Alice 1.3.0 il cambio di proprietario svuota i modificatori della provincia ceduta, quindi può troncare i 365 giorni anche se `cali_gold_rush` resta vero. La durata del bonus dopo il trasferimento in 3.04 resta incerta e distinta dagli effetti permanenti e dall'esecuzione unica. [Matrice](upstream_delta_register.md#gold-rush--california-e-flag-persistenti) · [Cessione Alice](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/provinces/province.cpp#L1063-L1081)

### GOLD_RUSH_TEXT — Refuso nel numero di migranti

**Risolta staticamente · Localizzazione · Entrambi.** In `EVTDESC99903` la seconda occorrenza della cifra ora riporta `300,000`, come la prima. Il testo inglese usa il 1848 per la scoperta e per i primi arrivi. La scoperta risale al 24 gennaio 1848 e i primi flussi seguirono nello stesso anno. La chiave, la struttura CSV e le altre colonne sono preservate. Core e Timeline 1966 usano la stessa riga. [Descrizione](../TGC/localisation/00_events_0090000.csv#L2107) · [California State Parks](https://www.parks.ca.gov/?page_id=1081) · [Contesto storico di Empire Mine](https://www.parks.ca.gov/pages/980/files/appendix%20f-1%20-%20historical%20context%281%29.pdf)

**Data storica e data di gioco.** Il blocco di 99903 ha una soglia `year = 1848`, altre condizioni di idoneità e un MTTH di 13 mesi. In Alice 1.3.0 la soglia confronta l'anno di gioco con 1848 usando `>=`, quindi ammette anni successivi se le altre condizioni sono soddisfatte. Il dispatch registra la data corrente di gioco nell'evento pendente. Il popup usa l'anno di quella data in entrambe le sostituzioni, anche se il calendario avanza mentre il popup è aperto. Un'attivazione nel 1849 avrebbe quindi attribuito al 1849 la scoperta e i primi arrivi. Con l'anno in chiaro, entrambi i motori leggono le date storiche come testo del CSV. [Evento](../TGC/events/USA_Minors.txt#L1326) · [Soglia Alice](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/parsing/trigger_parsing.hpp#L84-L91) · [Anno di gioco](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/scripting/triggers.cpp#L1174-L1176) · [Dispatch Alice](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/scripting/events.cpp#L233-L240) · [Data pendente e anno](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/gui/gui_event.cpp#L42-L49) · [Sostituzione](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/gui/gui_event.cpp#L157-L161) · [Descrizione del popup](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/gui/gui_event.cpp#L324-L351)

**Verifica residua aperta: `$YEAR$` su Victoria II 3.04.** Per il testo precedente resta indimostrato staticamente se 3.04 risolva il token e quale data usi, anche per un popup aperto a cavallo del cambio d'anno. Il limite rimane aperto per eventuali altre descrizioni che usano il token. Per 99903 la correzione è indipendente da quella semantica. [Ricerca sul sistema eventi di Victoria II](https://github.com/maxioten/Victoria2-Reverse-Engineering/blob/main/Engine/Event_System.md) · [Candidatura del refuso](upstream_delta_register.md#contributi-presentati-e-candidature-residue)

### ANATOLIA — Perimetro di 500291 e verifiche runtime

**Perimetro approvato · verifica funzionale aperta.** Il progetto conferma un accordo geopolitico più ampio delle sei regioni. B e C restituiscono a GRE i possedimenti russi con core GRE, anche fuori regione. B riserva nove province alla sicurezza degli stretti russi. C cede tutta Adrianopoli e Costantinopoli. Le proprietà di terzi sono protette. L'audit riguarda l'applicazione di questo perimetro, l'ordine degli effetti, la capitale e il vassallaggio. [Matrice e fonti](upstream_delta_register.md#anatolia--evento-500291)

**Guardie verificate.** B e C rivalutano la proprietà russa durante il secondo passaggio e verificano il tag del decisore prima del ramo GRE. Un popup salvato prima di RUS → SOV non può più cedere i possedimenti sovietici o eseguire quel ramo diplomatico. L'opzione C verifica il possesso greco di 860 dopo il tentativo di vassallaggio prima di assegnarla come capitale. In 3.04 l'effetto capitale nativo controlla l'ID ma non il proprietario. Se 860 appartiene a un terzo, C può ancora eseguire le altre cessioni. Le verifiche coprono anche GRE umana e i casi con RUS ridotta alle tre province richieste. In Alice, la perdita dell'ultima provincia con C porta all'eliminazione di RUS e alla fine della campagna del suo giocatore. B lascia 860 a RUS se la possiede ancora. [Regressioni](../tools/tests/test_upstream_task49.py)

**ANATOLIA_VASSAL_PROPERTY · Approvata e verificata staticamente.** B e C
tentano il vassallaggio solo con una provincia russa ancora posseduta e
una GRE AI territoriale e indipendente. Un rapporto russo già esistente
e un sovrano terzo restano in vigore. Su entrambi i motori la guardia salta
l'operazione se GRE possiede una provincia con core russo controllata da
GRE o RUS. Sono le condizioni con cui il comando nativo 3.04 potrebbe
cedere quella provincia alla Russia. In assenza di questi ostacoli si
mantiene l'effetto politico originario, incluso il cambio di governo nativo
in 3.04. Il controllo della capitale di C resta indipendente. In D resta
aperto il caso di TUR riemerso mentre il popup è in attesa.

**ANATOLIA_DEPORTATION · Approvata e verificata staticamente.** In 500294
si usano soltanto 1195, 1197, 1199 e 1202 quando appartengono a RUS. La
scelta mantiene il sorteggio uniforme per ciascun POP idoneo e l'effetto
di conversione a contadini prima del trasferimento. Con una sola
destinazione l'assegnazione è diretta. Con zero destinazioni nessuna
conversione o movimento viene eseguito. La stessa opzione ricontrolla
che le province di partenza appartengano a RUS. Le 15 combinazioni
con almeno una destinazione usano filtri POP espliciti perché 3.04 non
valuta limiti all'interno dei rami numerici di `random_list`. La regressione
copre tutte le 16 combinazioni, inclusa l'assenza di destinazioni.
[Script](../TGC/events/RUSFlavor.txt#L9150) · [Verifica](../tools/tests/test_upstream_task49.py)

**Casi di riferimento.** La matrice seguente conserva le condizioni delle ricette. Usarla per analisi statica e riproduzioni deterministiche. Una prova live richiede l'applicazione del [criterio di necessità](#verifiche-runtime) e una singola variante pertinente.

| Caso | Varianti di riferimento per il riesame |
| --- | --- |
| Proprietà, ordine e cessioni multiple | Riprodurre le prime due righe della matrice con GRE in AI. Nella seconda assegnare 869 a un terzo e far occupare 873 da quel paese senza cambiare il proprietario. Confrontare l'elenco completo degli ID trasferiti, i nuovi core e i controllori. Ripetere senza core preesistente su 873 e con core già presente. Un ID russo saltato indica un problema di ordine o iterazione. |
| GRE territoriale o senza terra | Prima di B e C, provare GRE AI indipendente e vassalla di un terzo. Ripetere con GRE umana in sessione multigiocatore e controllo umano di RUS, poi con GRE mai emersa nello scenario o annessa prima del dispatch. Confrontare conteggio di proprietà, governo, capitale, relazione e sovrano. Registrare il caso di GRE ricostituita senza 834 e quello con 834 ceduta da RUS. Verificare se la cessione è sufficiente per attraversare subito il filtro AI/esistenza. Se 3.04 lascia GRE senza terra o cambia una Grecia umana, riaprire il percorso del destinatario. Il titolare del tag veramente mancante è un ramo difensivo di Alice, fuori dal caricamento ordinario. |
| Capitale e popup pendente | Per C con GRE AI, partire con 860 capitale russa scegliendo prima 500188 G e lasciare 994 alla Russia. Verificare capitale GRE a 860 e il riassestamento della capitale russa. Ripetere C dopo che un terzo acquisisce 860 a popup già aperto. Verificare la possibilità di scegliere, l'eventuale trasferimento delle altre province, la validità delle due capitali e la separazione dal vassallaggio. Provare anche B e C con Russia ridotta a 860, 873 e 876, per verificare la perdita dell'ultimo territorio solo in C. |
| Controlli A e D | In A confrontare tutti i proprietari, il core ANT a 883 e i campi ANT con tag senza terra e con ANT già territoriale. Verificare il successivo 500294. In D confrontare la ricomparsa di TUR, le cessioni 862, 865 e 866, il mantenimento di 860 e l'assegnazione di governo, capitale e sovrano. |

L'audit statico copre il perimetro delle cessioni e il comportamento delle guardie. Il momento della riassegnazione della capitale russa su 3.04 resta indeterminato se 860 era la capitale. Le prove in partita restano sospese. Il [controllo dei passaggi marittimi](#canal_control--controllo-marittimo-degli-attraversamenti) ha un perimetro separato.

## Ricerca, economia e unità

Le schede sui modificatori condividono il controllo dello scope del parser Alice. Conservano firme distinte per consentire verifiche mirate sul consumatore di ciascun campo.

### TECH_AI — Condizione AI nel contesto errato

**Mitigata · Media · P2 · Sorgenti e Dati · Timeline.** Alice 1.3.0 segnala e scarta `is_greater_power = yes` al livello principale di `ai_chance`, dove la grammatica non ammette trigger. In `experimental_radar` la condizione è stata spostata subito dopo `factor = 2` nel primo `modifier`. Il bonus regionale di quel blocco è così riservato alle grandi potenze. Il confronto statico conferma che l'intero `ai_chance` coincide con quello di `advanced_radar_applications` e che gli altri coefficienti e trigger sono preservati. [army_tech.txt](../TGC_Timeline_1966/technologies/army_tech.txt#L4657) · [Grammatica Alice](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/parsing/parser_defs.txt#L652-L661) · [Compilazione del modifier](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/parsing/trigger_parsing.cpp#L921-L950)

**Compatibilità statica.** Alice 1.3.0 accetta la forma corretta e usa il proprio `ai_weight` per scegliere la ricerca, senza consultare `ai_chance`. Gli script originali di Victoria II 3.04 attestano il trigger dentro un `modifier` tecnologico. L'esecuzione e il trattamento della forma malformata in Victoria II restano non verificati. Validator 1966, audit (0 FAIL, 1.830 WARN, 2.974 INFO) e drift inverso (0 FAIL, 0 WARN) completati. La tecnologia è specifica della Timeline. [Selettore Alice](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/ai/ai_campaign.cpp#L115-L255)

**Limite dell'evidenza.** Il log storico, riga 7, riporta un errore e zero warning per questa scheda. L'assenza della firma in un nuovo log di scenario Alice core + Timeline resta non osservata. I controlli statici 1966 non coprono il parser di `ai_chance`.

**Divergenza intenzionale.** La ricerca Alice usa il proprio selettore `ai_weight`. La differenza di preferenze IA con dati validi non è di per sé un difetto. L'assegnazione al livello errato di `ai_chance` era un difetto dello script già corretto. [Selettore 1.3.0](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/ai/ai_campaign.cpp#L115-L255)

### SCHOOL — Scuola culturale senza definizione

**Corretta e verificata staticamente. Limiti dell'evidenza riportati di seguito.** La scuola `culture_tech_school` esisteva in Victoria II e in TGC. Upstream ha trasferito le specializzazioni ai modificatori nazionali, lasciando lo slot delle scuole ai titoli, e ha sostituito lo stesso trigger con `has_country_modifier = ts_culture` in due invenzioni culturali del core. [Precedente upstream](https://github.com/The-Grand-Combination/The-Grand-Combo/commit/c80d3e98d1cc915f9d8171c1990f5913d070e593)

In `chicago_school`, `modern_primary_education`, `modern_secondary_education` e `professional_educators` la Timeline ora usa `has_country_modifier = ts_culture` con `factor = 1`. Il bonus intenzionale è di +1 punto percentuale per le nazioni idonee con il modificatore culturale. Prima Alice 1.3.0 scartava la condizione sconosciuta e saltava il segmento, con quattro errori di compilazione (log 29–32). Requisiti, base, altri modifier ed effetti restano invariati. [Script Timeline](../TGC_Timeline_1966/inventions/NEW_culture_inventions.txt#L137) · [Scope della probabilità in Alice](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/parsing/cultures_parsing.cpp#L568-L571) · [Somma dei fattori](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/scripting/triggers.cpp#L5892-L5905)

**Validazione.** Validator strutturale 1966 superato. Audit invariato rispetto a `3d2ea2edd` (0 FAIL, 1.828 WARN, 2.974 INFO). Drift superato nei due sensi con `--fail-on-warn`, con 0 FAIL e 0 WARN in entrambi. Gli inventari di `core` e `core+extender` escludono il file, quelli di `core+1966` e `core+extender+1966` selezionano la sorgente canonica con le quattro sostituzioni. Superati gli 11 test dei profili Extender e `git diff --check`. La ricerca nelle tre sorgenti runtime non trova più il riferimento obsoleto. I log di uno scenario Alice 1.3.0 rigenerato e le probabilità in partita in Victoria II 3.04, anche con Loader, restano non osservati. La patch riguarda soltanto la Timeline del fork.

### TEXTILE — Merci industriali inesistenti

**Corretta tramite scorporo e verificata staticamente · Media · P2 · Dati · Timeline.** La mod storica `Test` aveva una filiera di tappeti e tessili per la casa con le merci `regular_textile` e `luxury_textile`, fabbriche, produzioni artigianali e domanda POP dedicate. Il fork importò nel 2024 `perfected_power_loom` e `mechanized_tufting_machine` con due bonus industriali da +0,05 ciascuna, senza le relative merci e fabbriche. Il file delle invenzioni passò poi alla Timeline 1966. [Importazione 2024](https://github.com/Dumcem/The-Grand-Combo/commit/2d15c2d71fc3f0654983598ade2ebbb6fb14a5a8) · [Split Timeline](https://github.com/Dumcem/The-Grand-Combo/commit/c5ae7219aec87ba5c35388bc51bd9892fa4cb0dd)

La decisione di progetto rinvia l'integrazione della filiera. La Timeline rimuove entrambe le invenzioni e le loro quattro chiavi di localizzazione. La Timeline rimuove anche le due stringhe Bigelow, prive di consumatori. L'archivio storico `Legacy/TestTGCExtension/Test` conserva le invenzioni originali e le loro dipendenze per un eventuale progetto separato, ancora da approvare.

**Verifica statica.** La scansione dei quattro profili non ha trovato consumatori delle invenzioni rimosse. L'assemblaggio conferma che i profili senza Timeline sono identici e che i profili con Timeline perdono solo i due blocchi e le quattro stringhe. Le altre invenzioni sono identiche. In Alice 1.3.0 i quattro errori storici `Invalid commodity` (log 33–36) scendono da 4 a 0 in previsione statica. Validator 1966 superato. Audit da 0 FAIL, 1.828 WARN, 2.974 INFO a 0 FAIL, 1.828 WARN, 2.972 INFO. Drift con `--fail-on-warn` superato in entrambe le direzioni. [Lookup delle merci in Alice](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/parsing/parsers_declarations.cpp#L1715-L1725)

**Limite dell'evidenza.** Alice salva le invenzioni attive per ID e verifica il checksum dello scenario al caricamento. La riapertura di salvataggi anteriori con il nuovo scenario e la gestione delle invenzioni rimosse nei salvataggi 3.04 restano non osservate. Si applica il best effort.

**Test di inventario risolto · P3 · Tooling 1966.** Su `465fc6a5` la suite generale riproduce un solo fallimento su 185 test. Il confronto indipendente prima e dopo `7796f9a7f` isola la rimozione di `perfected_power_loom` e `mechanized_tufting_machine`: l'inventario controllato passa da 626 a 624 definizioni e da 232 a 230 invenzioni. Il difetto era nell'aspettativa del test. Il confronto tra parser e inventario indipendente per identità e posizione resta in vigore, con conteggi fissi per ciascuno dei cinque file di invenzioni. Il test mirato e tutti i 185 test generali passano. Nella composizione dei profili i file diretti di invenzioni contengono 623 definizioni in core e core+extender, e 853 in core+1966 e core+extender+1966 (855 prima dello scorporo). Il test è specifico alla Timeline del fork. [Test](../tools/tests/test_1966_analysis.py#L441) · [Rimozione delle due invenzioni](https://github.com/Dumcem/The-Grand-Combo/commit/7796f9a7f909c05cec9ef3909f42080c2bbed89c)


### NAV_ORG — Organizzazione navale negli effetti unità

**A · Media · P2 · Sorgenti · Motore · Timeline.** Nove naval_organisation in navy_base sono scartati. default_organisation ha una rappresentazione distinta.

In Alice il modificatore nazionale `naval_organisation` moltiplica l'organizzazione massima delle navi per `1 + modificatore`. In 3.04 la forma annidata cade nella ricerca di una merce (`0x005BB2EE`), e il trasferimento diretto al livello principale della tecnologia non raggiunge il parser dei modificatori nazionali. Attivare i valori con modificatori nazionali condizionati dalle tecnologie introdurrebbe bonus finora assenti in entrambi i motori. La somma dichiarata è +0,18 prima del 1966 e +0,27 contando le tre tecnologie datate alla fine della Timeline. Si raccomanda di rinviare `NAV_ORG_ACTIVATION` fino alla calibrazione navale. Un'eventuale attivazione deve conservare i quattro profili e riconciliare il carrier Loader. [Consumatore Alice](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/military/military.cpp#L6542-L6552)

**Traccia.** 9 errori e 0 warning. Log 8, 10–11, 13–18. [navy_tech.txt](../TGC_Timeline_1966/technologies/navy_tech.txt#L3584) · [Alice · parser_defs.txt](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/parsing/parser_defs.txt#L869-L890) · [Alice · culture.cpp](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/culture/culture.cpp)

### BLOCKADE — Efficienza del blocco navale ignorata

**A · Media · P2 · Sorgenti · Motore · Timeline.** Sei assegnazioni, tre in scope unità e tre a livello di effetto invenzione, sono scartate da parser distinti.

Il consumatore Alice riduce il blocco alla presenza di una flotta nemica idonea. Non usa un coefficiente d'intensità. Riesaminare con un consumatore che possa rappresentare l'effetto, oltre al supporto dei due parser. [Blocco Alice](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/military/military.cpp#L794-L816)

**Traccia.** 6 errori e 0 warning. Log 9, 12, 38, 47–49. [NEW_navy_inventions.txt](../TGC_Timeline_1966/inventions/NEW_navy_inventions.txt#L167) · [navy_tech.txt](../TGC_Timeline_1966/technologies/navy_tech.txt#L3585) · [Alice · parser_defs.txt](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/parsing/parser_defs.txt#L869-L890) · [Alice · parsers_declarations.cpp](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/parsing/parsers_declarations.cpp#L1791-L1807)

### NAV_ATTR — Attrito navale nell’invenzione ignorato

**A · Media · P2 · Sorgenti · Motore · Timeline.** naval_attrition in navy_base viene scartato e non modifica l’attrito da quella invenzione.

Il parser accetta anche `naval_attrition` a livello nazionale, forma usata da tre invenzioni core e da una aggiuntiva Timeline. Il calcolo dell'attrito in mare ignora il modificatore nazionale in Alice 1.3.0. Portare la chiave al livello superiore eliminerebbe il diagnostico di parsing senza ripristinare l'effetto. Riesaminare quando il consumatore usa il campo. [Attrito Alice](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/military/military.cpp#L6224-L6271)

**Traccia.** 1 errori e 0 warning. Log 37. [NEW_navy_inventions.txt](../TGC_Timeline_1966/inventions/NEW_navy_inventions.txt#L127) · [Alice · parser_defs.txt](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/parsing/parser_defs.txt#L869-L890)

**Alice dopo 1.3.0 · intervento upstream correlato.** La PR aperta #2362 propone variazioni nell'attrito e nel danno navale. Il modificatore nazionale `naval_attrition` resta senza consumatore verificato, mentre `main` usa `supply_range`. Un eventuale contributo sul modificatore nazionale ha portata più circoscritta dell'analogo effetto per unità. Richiede il contratto 3.04 o degli autori e fixture con valori positivi e negativi. [Consumatore](https://github.com/schombert/Project-Alice/blob/ed7941d246198687d44ac07d4770eedfd2daecdf/src/military/military.cpp#L6775-L6824) · [PR #2362](https://github.com/schombert/Project-Alice/pull/2362)

### UNIT_BASKET — Paniere di rifornimento da invenzione

**A · Media · P2 · Sorgenti · Motore · Timeline.** Quattro supply_cost nei modificatori unità vengono scartati. Alice usa il paniere base e lo scala con supply_consumption, che non cambia il mix di merci.

Il parser 3.04 riusa `CSubUnitDefinition` per gli effetti tecnologia per tipo di unità e passa `supply_cost` al parser delle merci (`0x005BACD9–0x005BACEC`). La presenza nel parser non dimostra che la simulazione applichi il paniere da invenzione. Riesaminare quando è possibile tracciare i consumatori effettivi di entrambi i motori. Il mix non si riproduce con un moltiplicatore unico.

**Traccia.** 4 errori e 0 warning. Log 19–22. [NEW_army_inventions.txt](../TGC_Timeline_1966/inventions/NEW_army_inventions.txt#L216) · [Alice · parser_defs.txt](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/parsing/parser_defs.txt#L512-L528) · [Alice · parser_defs.txt](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/parsing/parser_defs.txt#L869-L890) · [Alice · economy.cpp](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/economy/economy.cpp#L1058-L1066)

### UNIT_MORALE — Morale per unità ignorato

**A · Media · P2 · Sorgenti · Motore · Timeline.** Quattro effetti morale in scope unità non arrivano alle statistiche Alice.

Progressione militare. Riesaminare se il campo raggiunge il consumatore per unità. Conservare ampiezza e semantica originali.

**Traccia.** 4 errori e 0 warning. Log 23, 25–26, 28. [NEW_army_inventions.txt](../TGC_Timeline_1966/inventions/NEW_army_inventions.txt#L1327) · [Alice · parser_defs.txt](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/parsing/parser_defs.txt#L869-L890)

### UNIT_REINF — Rinforzi per unità ignorati

**A · Media · P2 · Sorgenti · Motore · Timeline.** Due reinforce_rate in scope unità sono scartati. Il campo nazionale ha una platea diversa.

Logistica militare. Riesaminare se viene implementato un consumatore per unità. Il ripristino richiede equivalenza dello scope.

**Traccia.** 2 errori e 0 warning. Log 24, 27. [NEW_army_inventions.txt](../TGC_Timeline_1966/inventions/NEW_army_inventions.txt#L1367) · [Alice · parser_defs.txt](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/parsing/parser_defs.txt#L210-L215) · [Alice · parser_defs.txt](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/parsing/parser_defs.txt#L869-L890)

### UNIT_STRENGTH — Forza massima ignorata

**A · Media · P2 · Sorgenti · Motore · Timeline per gli errori, entrambe per lo scarto silenzioso.** Quattro max_strength in modificatori d’invenzione sono scartati. Nelle definizioni base Alice scarta il campo in silenzio, in 21 unità core e 23 con Timeline.

Il parser 3.04 registra `max_strength` in `CSubUnitDefinition` a `+0xB0` (`0x005BAA7C–0x005BAA91`). Resta da tracciare il valore applicato a forza, recupero e combattimento nel motore. In Alice un cambio dello scafo agirebbe su una meccanica distinta.

**Traccia.** 4 errori e 0 warning. Log 39, 41, 43, 45. [NEW_navy_inventions.txt](../TGC_Timeline_1966/inventions/NEW_navy_inventions.txt#L250) · [Alice · parser_defs.txt](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/parsing/parser_defs.txt#L512-L542) · [Alice · parser_defs.txt](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/parsing/parser_defs.txt#L869-L890)

### UNIT_WEIGHT — Pesi dichiarati ignorati

**A · Media · P2 · Sorgenti · Motore · Timeline per gli errori, entrambe per lo scarto silenzioso.** Quattro weighted_value in modificatori d’invenzione sono scartati. Nelle definizioni base lo scarto è silenzioso, in 21 unità core e 23 con Timeline.

Unità e AI. Riesaminare se il peso raggiunge un consumatore. Conservare l’intento originale prima di cambiare la selezione.

**Traccia.** 4 errori e 0 warning. Log 40, 42, 44, 46. [NEW_navy_inventions.txt](../TGC_Timeline_1966/inventions/NEW_navy_inventions.txt#L251) · [Alice · parser_defs.txt](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/parsing/parser_defs.txt#L512-L542) · [Alice · parser_defs.txt](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/parsing/parser_defs.txt#L869-L890)

**Alice dopo 1.3.0 · problemi strutturali.** Il nuovo schema continua a scartare i campi annidati delle schede NAV_ORG, BLOCKADE, NAV_ATTR e UNIT_*. Il blocco resta binario e il consumo usa il paniere base anche con la nuova logistica. Prima di implementare questi effetti servono scope e consumatori verificabili. L'attivazione nazionale dei valori NAV_ORG inerti anche su 3.04 è invece una decisione di bilanciamento. [Schema](https://github.com/schombert/Project-Alice/blob/ed7941d246198687d44ac07d4770eedfd2daecdf/src/parsing/parser_defs.txt#L913-L930) · [Blocco](https://github.com/schombert/Project-Alice/blob/ed7941d246198687d44ac07d4770eedfd2daecdf/src/military/military.cpp#L928-L950) · [Paniere](https://github.com/schombert/Project-Alice/blob/ed7941d246198687d44ac07d4770eedfd2daecdf/src/military/military.cpp#L113-L126)

### STEAM — Chiave steam nelle definizioni navali

**C · Bassa · P3 · Sorgenti · Motore · Timeline. Corretta e verificata staticamente. Limiti dell'evidenza riportati di seguito.** Eliminate le due direttive `steam = yes` da [aircraftcarrier.txt](../TGC_Timeline_1966/units/aircraftcarrier.txt) e [submarine.txt](../TGC_Timeline_1966/units/submarine.txt). Il confronto con il genitore conserva tutti i 28 campi rimanenti per unità, compresi i blocchi di merci e le classi `big_ship` e `light_ship`. Verificati i riferimenti a modelli, animazioni, suoni e invenzioni di sblocco.

**Alice 1.3.0.** Lo schema delle unità omette `steam`. Il parser segnala la chiave sconosciuta senza assegnare alcun valore alla definizione. La rimozione elimina in previsione statica i due errori storici (log 5–6, zero warning) e conserva i dati usati dal motore. Lo schema separato degli edifici riconosce e scarta la chiave. [Schema unità](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/parsing/parser_defs.txt#L512-L558) · [Schema edifici](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/parsing/parser_defs.txt#L271-L285) · [Gestione chiavi sconosciute](https://github.com/schombert/Project-Alice/blob/v1.3.0/ParserGenerator/parser_generator.cpp#L805-L845)

**Victoria II 3.04.** Il binario originale esaminato registra il token generale `steam` (`0x0A5A`). Il controllo mirato non ne ha dimostrato l'uso nel lettore delle unità. Le 21 definizioni vanilla effettive di HoD 3.04, compreso `steam_transport`, funzionano senza la chiave, che compare invece in `common/buildings.txt` per `steamer_shipyard`. La parità per le due unità Timeline è attesa e resta non osservata.

**Validazione.** Validator strutturale 1966 superato. Audit sul genitore 0 FAIL, 1.830 WARN, 2.974 INFO. Dopo la correzione 0 FAIL, 1.828 WARN, 2.974 INFO. I due warning rimossi riguardavano `steam`. Drift con `--fail-on-warn` superato in entrambe le direzioni. Gli inventari di `core` e `core+extender` escludono entrambe le unità. `core+1966` e `core+extender+1966` includono le definizioni corrette. Superati gli 11 test dei profili Extender e `git diff --check`.

**Limite dell'evidenza.** La rimozione delle due direttive elimina la causa delle firme. I log di uno scenario rigenerato e la parità in partita su 3.04 con Timeline, incluso Loader, restano non osservati.

**Upstream.** Nessuna candidatura per queste due rimozioni. Le definizioni interessate appartengono alla Timeline del fork e sono assenti nell'upstream verificato a `4661c1b5a`.

### ARTILLERY — Riconoscimento dell’artiglieria per nome

**E · Bassa · P3 · Sorgenti · Motore · Entrambe.** Il fallback assegna l’ID artillery e unit_type support resta valido. Nessuna perdita funzionale accertata dal fallback.

Unità terrestri. Riesaminare solo se cambia il criterio di selezione o il consumatore. Stato Registrata.

**Traccia.** 0 errori e 1 warning. Log 208. [artillery.txt](../TGC/units/artillery.txt) · [Alice · military_parsing.cpp](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/parsing/military_parsing.cpp#L90-L121) · [Alice · system_state.cpp](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/gamestate/system_state.cpp#L2846-L2853)

## Workaround navali

<a id="sub-unit-task-10c"></a>

### Task 11 — Verifica delle vittorie teocratiche e della cattura di Santa Anna

[Soglia di militanza](#rebel_party_support--militanza-dopo-la-vittoria-teocratica) ·
[Unicità e contratto della cattura](#battle_event--catena-della-cattura-di-santa-anna)

Le sei composizioni di deployment ereditano gli script del core. Le 210
regressioni statiche TGC e i 13 casi già compilati di Alice per il gancio di
battaglia e la composizione con le concessioni navali passano, con 424
asserzioni nelle fixture del motore. Il drift rispetto a `70a894eef`
riporta zero FAIL e WARN in entrambe le direzioni. I file modificati
sono fuori dal perimetro del validator e dell'audit di bilanciamento 1966.

Su `f126b642` il laboratorio Windows Sandbox ha generato lo scenario 193 e
lo ha caricato fino alla finestra iniziale dopo `plan → apply → verify`
della revisione `0bf8f38b0`. La verifica si ferma prima della campagna.
Il confronto per firma con il Task 10C rimuove esattamente i venti errori
di parsing dei ribelli per profilo. Le altre firme coincidono, compresi
i 34 errori preesistenti di tecnologie e invenzioni Timeline.

| Profilo | Errori prima → dopo | Avvisi invariati | SHA-256 dello scenario |
| --- | ---: | ---: | --- |
| `core+alice` | 20 → 0 | 320 | `452ce531e9af0b89a888df565ee0d1acc3e20f5f967f5cdc2b3d61e61540a123` |
| `core+alice+1966` | 54 → 34 | 320 | `7ce6cfa327c5d9cbec379dbc583ad10e1875b05df2b515aa6a3797bcaffd608f` |

Ricevute di deployment, run e log nelle sessioni locali
`task11-dumcem-core` e `task11-dumcem-1966` del [laboratorio](deployment/runtime_lab_operations.md).
La suite di deployment conta 137 casi, con sei salti dovuti ai privilegi
del filesystem e un caso che fallisce in tre profili. La nuova regressione
dei sei inventari passa.

**Difetto incidentale del test Loader · Risolto nel Task 12.**
`test_profiles_inherit_upstream_event_modifiers_without_legacy_income`
confronta il file attivo con un blob storico che esclude il modificatore
`beiyang_fleet_under_construction` del Task 10C. Le stesse tre asserzioni
falliscono su una working copy pulita di `70a894eef` per Core, Core+1966
e Core+Loader. La selezione del file corretta precede il confronto dei
byte che fallisce. Il Task 12 riconcilia l'atteso con l'aggiunta
Beiyang, conserva il confronto indipendente con il blob storico e aggiunge
al test il profilo Loader con Timeline. La regressione continua a rilevare
modificatori legacy reintrodotti o definizioni upstream perse.
[Test](../tools/deploy/tests/test_extender_profile.py#L130) ·
[Modificatore Beiyang](https://github.com/Dumcem/The-Grand-Combo/commit/f0570f759)

### Task 10C — Contratto Beiyang e chiusura delle concessioni navali

**Nove percorsi ripristinati sui target del fork.** La modernizzazione mantiene
i requisiti, le infrastrutture, le riforme, la ricerca e gli effetti politici
originali, inclusi CHI e KMT. L'invito è un effetto separato. Estrae un solo
paese fra ENG, GER e GCF quando esiste, è una grande potenza, possiede la
tecnologia richiesta e non è in guerra con Qing. Se nessuno è idoneo al
momento dell'effetto, la modernizzazione prosegue e non parte un invito.

| Stato | Transizione verificata nello script |
| --- | --- |
| Richiesta | Il fornitore conserva il proprio flag e Qing marca la richiesta prima di accodare `99951`. Una risposta richiede entrambi i flag e Qing come mittente. Il rifiuto chiude la richiesta e conserva il costo in prestigio e relazioni. Non viene selezionato un sostituto. |
| Accettata | `99951` ricontrolla l'idoneità, consuma la richiesta e, se valida, marca l'accettazione su Qing. `99952` arriva dopo 5 giorni con il fornitore come mittente. |
| Pagata | `99952` richiede Qing esistente, accettazione pendente e mittente selezionato. Consuma l'accettazione prima del nuovo controllo di cassa e idoneità. Se valido, addebita 80.000 a Qing e accredita 50.000 al fornitore nella stessa opzione. Un esito negativo non sposta denaro e una nuova esecuzione non ripete il pagamento. |
| In costruzione o in attesa | Il pagamento imposta lo stato pagato e il modificatore senza effetti economici di durata 730 giorni. Trascorso il termine, `99953` può scattare al successivo controllo degli eventi solo se Qing esiste e ha un porto proprio controllato. In assenza di porti il contratto resta pagato, senza ripianificare eventi né ripetere pagamenti. |
| Consegnata | L'effetto immediato ricontrolla stato, data e porto. Il selettore sceglie Weihaiwei se idonea, altrimenti un altro porto proprio e controllato da Qing. Concede sette ironclad nella stessa provincia e consuma lo stato pagato. L'opzione del messaggio non esegue effetti. |

Il termine è applicato dal modificatore. Dumcem rimuove i modificatori
temporanei dopo la data di scadenza e controlla gli eventi autonomi a blocchi
su un ciclo di 32 giorni. Victoria II usa il suo controllo periodico degli
eventi. La consegna può quindi seguire il termine di costruzione di alcuni
giorni anche se il porto è già disponibile. Se Qing scompare definitivamente, il contratto
non viene assegnato ad altri paesi e non genera rimborsi. I popup e contratti
precedenti senza i nuovi stati non sono recuperati. Il vecchio flag di
modernizzazione resta valido e il flag storico del costruttore non viene
letto come prova di pagamento. Le vecchie opzioni sopravvissute a una
ricarica non possono da sole muovere denaro o creare navi. La rigenerazione
dello scenario Alice può rendere incompatibili i salvataggi del vecchio
scenario.

Le condizioni nelle opzioni usano il paese destinatario come `THIS` e il
mittente come `FROM`. Gli effetti di pagamento si eseguono nella stessa
opzione in scope Qing e fornitore. Il ramo di consegna è un evento autonomo
con controllo anche nell'effetto immediato. [Sorgente della decisione](../TGC/decisions/China.txt#L2202) ·
[Eventi](../TGC/events/China.txt#L8043) · [Coda Alice](https://github.com/Dumcem/Project-Alice/blob/f126b642cff401e229765c1f29486eaa3ba0e616/src/scripting/effects.cpp#L4261-L4275) ·
[Scadenza dei modificatori in Alice](https://github.com/Dumcem/Project-Alice/blob/f126b642cff401e229765c1f29486eaa3ba0e616/src/gamestate/modifiers.cpp#L958-L970) ·
[Controllo periodico in Alice](https://github.com/Dumcem/Project-Alice/blob/f126b642cff401e229765c1f29486eaa3ba0e616/src/scripting/events.cpp#L609-L667) ·
[Confini di esecuzione in 3.04](https://github.com/maxioten/Victoria2-Reverse-Engineering/blob/main/Engine/script-execution-boundaries.md)

La correzione generica `f0570f759` mantiene le guardie Alice per i target
upstream che ne hanno bisogno. `9ece62837` le ritira dal contratto nel fork.
[Candidatura e composizione con #445](upstream_delta_register.md#sub_unit--concessioni-navali)

**Regressioni.** Passano 209 test statici TGC, 12 test dei profili e le 11
fixture Dumcem già compilate (437 asserzioni). I test del contratto leggono
le decisioni e gli eventi effettivi. Coprono la selezione, i pagamenti, le
opzioni duplicate, i cambi di controllo, la scomparsa di Qing e il termine
di costruzione. Gli inventari dei sei profili confermano gli stessi file
per catena, modificatore e localizzazione e le 166 chiamate navali. I
controlli di drift nelle due direzioni non riportano FAIL o WARN. I
controlli 1966 dedicati non sono richiesti dai file condivisi modificati.

**Scenari Dumcem.** Contenuti di `9ece62837`, distribuiti con
`plan → apply → verify` in Windows Sandbox sul checkpoint `f126b642`.
Generazione e caricamento fino alla finestra iniziale sono verifiche di
scenario. La consegna in campagna non è stata osservata.

| Profilo | Generazione e caricamento | Errori non fatali / avvisi | SHA-256 scenario 193 |
| --- | --- | --- | --- |
| `core+alice` | Riusciti | 20 / 320, diagnostici identici al Task 10B | `a1aca10306d40857d811d0344589a1f91b44f1a20a2d3c054253663a8c978d77` |
| `core+alice+1966` | Riusciti | 54 / 320, diagnostici identici al Task 10B | `33422a6f79f439e7ce260cd9ed2214a493200068d7a30f92bc672654e0f197dc` |

Ricevute di deployment, diagnostici e log nelle sessioni locali
`task10c-dumcem-core` e `task10c-dumcem-1966` del laboratorio.

### Task 10B — Ripristino su Victoria II 3.04 e Alice Dumcem

**Esito del Task 10B, prima della correzione Beiyang.** Il fork supporta
Victoria II 3.04 e Dumcem `f126b642`. La decisione del Task 10B ritira
l'indicatore proposto nel Task 10. Gli stessi script alimentano tutti i sei
profili. I 166 effetti restano dichiarati, 159 nei rami riaperti e 7 in
Beiyang. Le quantità contano le chiamate, anche nelle branche alternative.

| Percorso | Victoria II 3.04 e Dumcem |
| --- | --- |
| SUB_AI_GP, SUB_AI_SP | Guardie Alice rimosse all'ingresso e nell'effetto. Restano controllo del porto, verifica cumulativa del saldo, controllo del cooldown prima dell'esecuzione e tutti i rami originali. Il cooldown GP di 545 giorni conserva il suo ordine. |
| SUB_FRA | Un solo selettore originale per gli 11 trasporti e l'infamia −15. Il flag e gli eventi coloniali precedono la selezione del porto. |
| SUB_SWE | Göteborg (329) deve essere posseduta e controllata dal decisore prima del pacchetto. Il controllo si ripete prima del prelievo POP, dell'incrociatore e del flag. |
| SUB_FISH | Occorre almeno un porto posseduto e controllato anche al momento dell'effetto. I sorteggi 75% e 5% e la penalità POP si applicano ai porti dove avviene la requisizione. Costo 10.000, prestigio, tecnologia e cooldown condiviso di 3.650 giorni conservano gli effetti originari. |
| SUB_EIC | Rilascio SRI e acquisizione da ENG in ordine originario. L'opzione, anche se pendente, concede 21 navi di linea, 19 commerce raider e 10 trasporti soltanto se Colombo (1321) risulta britannica e controllata da ENG dopo il trasferimento. |
| SUB_JAP, SUB_RUS | Proprietà e controllo di Edo (1649) e San Pietroburgo (994) al momento dell'acquisto e dell'effetto. Costi, flotte IA e giocatore, tecnologie, benefici e decisioni indipendenti conservati. |
| SUB_BEIYANG | Victoria II mantiene la catena originale e i relativi difetti. Dumcem mantiene la sola modernizzazione e protegge le opzioni contrattuali, comprese quelle pendenti. Per riaprire servono una scelta sul fornitore e sul pagamento unico, la condotta se Qing perde il controllo del porto durante i 730 giorni e il trattamento dei contratti già avviati. |

Le condizioni territoriali sono correzioni generiche, tracciate separatamente
dalla rimozione delle guardie Alice. Le protezioni storiche della 1.3.0
restano documentate per eventuali contributi ai target di TGC upstream.
[Registro upstream](upstream_delta_register.md#sub_unit--concessioni-navali)

**Regressioni.** Passano i 207 test della suite statica TGC, inclusi i 15
dei Task 34/35, e i 12 test dei profili che verificano anche il contenuto
navale effettivo nei due Loader. Passano le 11 fixture Dumcem già compilate
per `[scripted_navy],[tgc_format]` (437 asserzioni). Drift Core–Timeline in
entrambe le direzioni rispetto a `739bcb895`, con zero FAIL o WARN. I due
controlli 1966 dedicati non sono richiesti dagli script condivisi modificati.

**Scenari Dumcem.** Verificati in Windows Sandbox dal deploy di `0b74f8668`
con `plan → apply → verify` e il pacchetto completo del checkpoint `f126b642`.
Generazione e caricamento fino alla finestra iniziale sono controlli separati
dalla consegna delle flotte in campagna.

| Profilo | Generazione e caricamento | Errori non fatali / avvisi | SHA-256 scenario 193 |
| --- | --- | --- | --- |
| `core+alice` | Riusciti | 20 / 320, come Task 09 | `315a8f42f31dea4800be095753992083323a435e46b419c38820e6e6b78be66c` |
| `core+alice+1966` | Riusciti | 54 / 320, come Task 09 | `2f72a21ba3bd0b11b580c4425fd43f0aa91e590adbf4182020bbe9ebb32cd1a1` |

L'unica differenza nei diagnostici di entrambi i profili è la riga di un
avviso preesistente in `RUS.txt`, da 1991 a 1997. Ricevute e log sono nelle
sessioni locali `task10b-dumcem-core` e `task10b-dumcem-1966` del laboratorio.

### Quadro storico fino al Task 10

In Alice 1.3.0 i quattro handler di `sub_unit` non creano unità. Le guardie evitavano costi o effetti accoppiati a una consegna impossibile. In Victoria II originale, con il flag `project_alice` assente, i percorsi sotto conservavano gli effetti e l’ordine originali. Il Task 36 verificò il caricamento dello scenario. La consegna in partita restava da provare.

| ID e percorso | Chiamate | Disponibilità su Alice 1.3.0 | Victoria II e verifica specifica prima del ripristino |
| --- | ---: | --- | --- |
| SUB_AI_GP · `ai_give_warships_steamer` in [3_Clean-Up](../TGC/decisions/3_Clean-Up.txt) | 45 | Pacchetto AI per grandi potenze ed EIC escluso nel `potential`. Addebiti, consegna e cooldown restano accoppiati. | Conservati tutti i rami, la selezione e gli effetti. Verificare requisiti di grande potenza/EIC e porto controllato da `THIS`, poi addebiti, cooldown e consegne ripetute di ciascun ramo. |
| SUB_AI_SP · `ai_give_warships_steamer_secondary_power` in [3_Clean-Up](../TGC/decisions/3_Clean-Up.txt) | 14 | Pacchetto AI per potenze secondarie escluso prima degli effetti. | Conservati tutti i rami originali. Verificare requisiti delle potenze secondarie e porto controllato da `THIS`, poi addebiti cumulativi, cooldown e quantità. |
| SUB_FRA · `ai_french_west_africa` in [France](../TGC/decisions/France.txt) | 11 | Restano effetti coloniali, flag una tantum e riduzione d’infamia alle condizioni AI originali. La guardia salta i trasporti. | Conservati concessione e ordine originali. Verificare il porto selezionato e il suo controllore, gli undici trasporti e l'esecuzione una sola volta di infamia ed effetti coloniali. |
| SUB_SWE · `svenska_pansarbats_foreningen` in [SWE](../TGC/decisions/SWE.txt) | 1 | Decisione esclusa prima del prelievo dai risparmi dei POP e degli effetti del pacchetto. | Conservati prelievo, condizioni e concessione. Verificare prelievo dai POP, flag e destinatario a Göteborg (329), anche con la provincia occupata. |
| SUB_FISH · `conscript_fishermen` in [UncivFlavor](../TGC/decisions/UncivFlavor.txt) | 2 | Decisione esclusa prima dell’addebito di 10.000, delle penalità e del cooldown condiviso di 3.650 giorni. | Conservato il pacchetto. Verificare il controllo dei porti scelti, gli esiti casuali per i due tipi di nave, penalità, flag, costo e cooldown condiviso. |
| SUB_BEIYANG · [Decisione](../TGC/decisions/China.txt) ed [eventi 99951–99953](../TGC/events/China.txt) | 7 | Resta la modernizzazione. Il contratto estero, l’accredito di 50.000 al fornitore, l’addebito di 80.000 a Qing e la consegna sono esclusi. Gli eventi già in coda possono mostrare il testo. | Conservati attori, condizioni, province, tempi ed effetti originali. Verificare catena nuova e opzioni accodate, soggetti e importi, ritardo di 730 giorni e controllore effettivo di Weihaiwei (1569) alla consegna delle sette unità. |
| SUB_EIC · evento 9990013 in [EIC](../TGC/events/EIC.txt) | 50 | Restano il trasferimento di Ceylon e gli sviluppi successivi. Il ramo navale a Colombo è escluso. | Conservati trasferimento e flotta. Verificare, anche da un evento accodato, rilascio di SRI e acquisizione da ENG prima di leggere il controllore di Colombo (1321) e consegnare le 50 unità. |
| SUB_JAP · `imperial_japanese_navy` in [JAP](../TGC/decisions/JAP.txt) | 16 | Esclusi pacchetto, costo di 80.000 e benefici. Restano ricerca ordinaria e *Line of Advantage*. | Conservato il pacchetto originale. Verificare ricerca, effetti portuali e diplomatici, costo di 80.000, controllore di Edo (1649) e consegne dei rami AI/giocatore. Controllare anche la decisione indipendente. |
| SUB_RUS · `russian_navy_reforms` in [RUS](../TGC/decisions/RUS.txt) | 20 | Esclusi pacchetto, costi e benefici. Restano ricerca ordinaria e riforma autonoma dell’esercito. | Conservato il pacchetto originale. Verificare rami AI/giocatore, costi di 100.000/150.000, tecnologie, benefici e controllore di San Pietroburgo (994) alla consegna. Controllare anche la riforma indipendente. |
| **Totale per composizione** | **166** | **Nove percorsi** | Il profilo Timeline usa gli stessi file core. |

Origine delle guardie nei commit [3dadb6622](https://github.com/Dumcem/The-Grand-Combo/commit/3dadb66229261876b8b5eba463f52d8e21d9d9fe), [7696c503a](https://github.com/Dumcem/The-Grand-Combo/commit/7696c503a9a984aa6e48a6b02ebfa4a8f9418613) e [8ccb9326d](https://github.com/Dumcem/The-Grand-Combo/commit/8ccb9326db0bbeef603b17405a9bf84e6e2abe7b). Il contratto e la distinzione fra guardie d’ingresso e guardie nelle opzioni sono descritti nell’[audit tecnico](../TGC/docs/1966_balance_audit.md#alice-130-naval-construction-and-scripted-grants). [Handler Alice 1.3.0](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/scripting/effects.cpp#L4365-L4380)

**Controllo delle code.** Nei sei inventari i percorsi condividono gli script
core. Per Beiyang e EIC, nella 1.3.0 anche una definizione raggiunta da
un evento pendente valuta il limite dello scope provincia prima dei suoi
effetti. Il ramo navale resta escluso. EIC conserva i due effetti
territoriali e una finestra Beiyang già accodata può mostrare il testo.
[Compilazione scope](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/parsing/effect_parsing.cpp#L1367-L1383) · [Esecuzione](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/scripting/effects.cpp#L1332-L1344)

### Task 10 — Riesame del riconoscimento e dei destinatari

**Esito storico, superato dalla decisione del Task 10B.** Evidenze conservate
nel commit `739bcb895`. Al checkpoint
TGC `32d828444`, gli script e le guardie sono identici nei sei profili. In
Victoria II 3.04 rimane il comportamento originale con le correzioni di
solvibilità. In Alice 1.3.0 rimangono esclusi acquisti senza consegna e relativi
cooldown. Dumcem `f126b642` implementa la consegna, ma applica ancora le stesse
guardie di Alice ufficiale. In entrambi gli Alice rimangono colonialismo e
infamia francesi, modernizzazione Beiyang, trasferimenti di Ceylon, ricerca
ordinaria, Line of Advantage e riforma autonoma dell'esercito russo.
[Checkpoint Dumcem](https://github.com/Dumcem/Project-Alice/tree/tgc-checkpoint-2026-12-02)

I due compilatori trasformano `has_global_flag = project_alice` nella stessa
costante. Gli altri nomi consultano bit allocati durante la compilazione,
inizializzati a zero, modificabili dagli effetti e presenti nel salvataggio.
Gli scripted trigger Alice usano il medesimo stato. Le game rule rappresentano
impostazioni modificabili. L'inventario del parser e il ripristino in #2365
non espongono un predicato per la consegna navale. Anche una sonda con
`sub_unit` creerebbe entità in campagna e richiederebbe inizializzazione e
invalidazione affidabili a ogni ricarica. L'overlay attuale è identico nei due
motori per ciascuna composizione. Un profilo o un flag di deployment senza
legame verificato con il motore all'avvio potrebbe autorizzare addebiti dopo
una sostituzione del binario.
[Parser 1.3.0](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/parsing/trigger_parsing.hpp#L3107-L3115) ·
[Parser Dumcem](https://github.com/Dumcem/Project-Alice/blob/f126b642cff401e229765c1f29486eaa3ba0e616/src/parsing/trigger_parsing.hpp#L3135-L3143) ·
[Serializzazione 1.3.0](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/gamestate/serialization.cpp#L711-L719) ·
[Overlay](deployment/local_deployment.md#project-alice-profiles) ·
[PR #2365](https://github.com/schombert/Project-Alice/pull/2365)

**Proposta del Task 10, ritirata dal Task 10B.** Autorizzare un indicatore immutabile e circoscritto
nel motore, abbinato all'implementazione navale. Un candidato è riservare un
token nuovo nel parser di `has_global_flag`, sul modello del riconoscimento
della famiglia Alice. Il motore capace lo compila come costante senza scope
nazionale o provinciale. Su 1.3.0 lo stesso testo è un flag ordinario che TGC
deve lasciare assente, senza inizializzazione o effetti che lo scrivano. La
regressione deve dimostrare questa invariante su avvio, salvataggi ammessi e
opzioni accodate. Occorrono inoltre il controllo della valutazione compilata,
la rigenerazione delle cache e la qualificazione del checkpoint. L'alternativa
è un overlay minimo vincolato a un runtime verificato anche all'avvio, con
modifica al contratto del deployer e al controllo di integrità del payload.
Quest'ultima introduce più accoppiamento operativo per la stessa guardia.

| Percorso | Esito del riesame e condizione per riaprire |
| --- | --- |
| SUB_AI_GP | Riapribile per capacità. Nove selettori richiedono un porto controllato da `THIS`. Preservare i rami cumulativi, i controlli di solvibilità all'ingresso e nell'effetto e i 545 giorni. Il cooldown precede i selettori e può essere applicato se nessuno trova un porto. È un caso limite preesistente del corpo della decisione. |
| SUB_AI_SP | Riapribile per capacità. I cinque selettori richiedono `controlled_by = THIS`. Addebiti e cooldown delle singole branche (720, 545 o 1.095 giorni dove previsti) dipendono dal porto selezionato. Il ramo commerce raider non imposta un cooldown proprio. Conservare le due verifiche di saldo e il controllo del cooldown in esecuzione. |
| SUB_FRA | Riapribile per capacità. Il porto originale è posseduto, controllato dal decisore, non coloniale e non d'oltremare, con proprietario IA. Conservare un solo ramo di infamia −15 e i due gruppi di eventi coloniali in ordine, con il flag una tantum. Aggiungere solo gli 11 trasporti al ramo capace. |
| SUB_SWE | Göteborg (329) deve essere posseduta, ma può essere occupata. Il decisore preleva dai propri POP (`money = -0.1`, in Alice un delta additivo ai risparmi con minimo zero) e imposta il proprio flag mentre il controllore riceve l'incrociatore. Prima di riaprire scegliere fra il contratto letterale e il rinvio dell'intero pacchetto quando il decisore non controlla il porto. |
| SUB_FISH | I porti sono posseduti, senza filtro di controllo, e la decisione richiede la guerra. Costo, penalità e cooldown si applicano al decisore; ciascun porto può assegnare fregata (75%) e nave di linea (5%) all'occupante. Escludere porti occupati cambierebbe l'insieme dei sorteggi e delle penalità locali. Occorre stabilire se ritardare il pacchetto o come trattare i porti occupati. |
| SUB_BEIYANG | La modernizzazione è indipendente. Il percorso estero può invitare più grandi potenze fra ENG, GER e GCF: l'idoneità di uno nell'`allow` non filtra gli inviti agli altri. `99951` accredita ogni fornitore che accetta e accoda `99952` per QNG a 5 giorni. Dumcem deduplica le code con stesso evento, paese e data, senza impedire l'accredito del fornitore. Accettazioni in giorni diversi possono produrre più addebiti. `99952` addebita 80.000 senza ricontrollare saldo o contratto e accoda `99953` a 730 giorni. Quest'ultimo consegna sette corazzate al controllore di 1569, che può essere cambiato. Gli ingressi diretti o pendenti aggirano la decisione e non verificano uno stato contrattuale. Occorre definire unicità del contratto, destinatario, sorte dei pagamenti parziali e condotta in caso di porto perso. |
| SUB_EIC | `9990013` rilascia SRI, fa ereditare SRI a ENG e poi legge il controllore di Colombo (1321). In Dumcem una cessione effettiva assegna anche il controllo a ENG. Se Colombo era già di ENG e occupata, o era di un terzo non coinvolto nelle cessioni, il ramo può assegnare le navi all'occupante. Le 50 chiamate sono 21 navi di linea, 19 commerce raider e 10 trasporti a vapore, a prescindere dai commenti 20/20. Conservare gli effetti territoriali e decidere se la consegna debba richiedere il controllo britannico. |
| SUB_JAP | Il Giappone paga 80.000. Due corazzate sono comuni e il ramo IA aggiunge sei corazzate e otto trasporti, tecnologie e il ripristino del livello portuale a Edo. Il pacchetto comune contiene ricerca, prestigio, relazione con ENG e riduzione delle basi nella regione. Edo (1649) può essere occupata o perduta, senza impedire l'addebito. Stabilire se rimandare il pacchetto quando Edo non è sotto controllo giapponese. Line of Advantage resta indipendente. |
| SUB_RUS | Il ramo IA paga 100.000 per otto corazzate e otto trasporti, con tecnologie e servizio obbligatorio. Il ramo giocatore paga 150.000 per quattro corazzate e due tecnologie. Il requisito comune di pace non garantisce proprietà o controllo di San Pietroburgo (994). Stabilire se rimandare il pacchetto in assenza del controllo del decisore. La riforma dell'esercito resta autonoma. |

Per i rami a porto fisso, un controllo riapplicato prima dell'addebito,
oppure dopo gli effetti territoriali di EIC, conserva `current` e ritarda o
esclude la consegna quando manca il destinatario previsto. Una concessione
esplicita cambia invece chi riceve le navi nella provincia contesa. Per
Beiyang serve una scelta separata anche sulla riserva di fondi e sul rinvio,
annullamento o rimborso dopo i 730 giorni. In Dumcem una provincia senza
controllore nazionale valido non produce una nave. L'esito nativo in questo
caso resta aperto dal Task 04B. [Consegna Dumcem](https://github.com/Dumcem/Project-Alice/blob/f126b642cff401e229765c1f29486eaa3ba0e616/src/scripting/effects.cpp#L4424-L4451) ·
[Cambio del proprietario](https://github.com/Dumcem/Project-Alice/blob/f126b642cff401e229765c1f29486eaa3ba0e616/src/provinces/province.cpp#L1505-L1509) ·
[Deduplicazione](https://github.com/Dumcem/Project-Alice/blob/f126b642cff401e229765c1f29486eaa3ba0e616/src/scripting/events.cpp#L478-L490)

**Verifiche.** L'inventario dei decision/event file dei sei profili conferma
166 chiamate in otto file identici al core e la stessa decisione iniziale
Beiyang. Passano 15 test dei Task 34/35, 11 dei profili e 11 fixture
`[scripted_navy],[tgc_format]` (437 asserzioni) sul binario Release già
qualificato. Drift in entrambe le direzioni rispetto a `HEAD`, senza FAIL o
WARN. Le regressioni restano quelle del contratto attuale. Al ripristino
verificare separatamente il predicato, i blocchi originali su 3.04, gli
effetti assenti su 1.3.0 e ciascuna transizione di controllo, saldo e coda sui
rami abilitati. Poiché i dati runtime non cambiano, valgono le precedenti
evidenze di caricamento. La validità e il bilanciamento dell'estensione 1966
restano fuori da questo riesame degli script condivisi. Un futuro adattamento
richiede scenari rigenerati e caricati dai deployment verificati sui due
Alice nel laboratorio. Le fixture del motore non certificano la consegna
delle nove catene in campagna.

**Upstream.** I controlli di solvibilità GP/SP sono candidati TGC autonomi
e meritano una proposta minima al riesame, insieme alle correzioni dei
destinatari o del contratto Beiyang una volta concordato il comportamento.
Le mitigazioni Alice 1.3.0 meritano una proposta separata se TGC upstream
sostiene quella versione. Un overlay vincolato al pacchetto Dumcem rimane
locale. Per Alice ha senso proporre il singolo indicatore insieme al supporto
navale, previo allineamento con #2365 e approvazione separata. Il suo valore
è consentire alle mod di distinguere una consegna effettiva da un effetto
riconosciuto dal parser e privo di implementazione.

**SUB_AI_AFFORDABILITY · Approvata e verificata staticamente.** Le due
decisioni richiedono il saldo per l'intero pacchetto compatibile con
invenzioni, cultura e porti correnti. Il controllo si ripete prima di
qualsiasi effetto della decisione accodata, incluso il cooldown. Il caso
britannico richiede 28.500 con il bonus corazzate o 43.500 con anche gli
incrociatori protetti. Per le potenze secondarie i due cumuli sopra la
soglia originaria richiedono 3.750 o 4.250. I prezzi, le unità, l'ordine e
le condizioni di ciascun ramo sono verificati contro il corpo originale.
Il modello somma gli addebiti dei rami idonei in 480 stati per pacchetto
e controlla il fondo minimo e quello immediatamente inferiore. I pagamenti
indipendenti conservano il proprio ingresso. Le guardie escludono i
pacchetti non supportati sia all'ingresso sia all'effetto in Alice.
[Decisioni navali](../TGC/decisions/3_Clean-Up.txt#L674) · [Regressione](../tools/tests/test_task34_naval.py)

**SUB_UNIT_NAVAL · PR #2365.** Il branch pubblico
`Dumcem:codex/naval-sub-unit-effect` punta a
`730383d1ed1da12899a2b5d4e3655558f66d6a6d`, commit di merge
pubblicato nel Task 04D con push fast-forward.
Al Task 04D la [PR #2365](https://github.com/schombert/Project-Alice/pull/2365)
risultava aperta e integrabile su `main` a
`a3006d9e8d229dc52877a5dd76a6cfab230a745d`.
I quattro handler sono vuoti
sul [main ufficiale verificato `ed7941d2`](https://github.com/schombert/Project-Alice/blob/ed7941d246198687d44ac07d4770eedfd2daecdf/src/scripting/effects.cpp#L4371-L4386).
La [PR #2039](https://github.com/schombert/Project-Alice/pull/2039/files),
dipendente dalla [#2019](https://github.com/schombert/Project-Alice/pull/2019),
si è chiusa senza integrazione. Tentava la concessione navale in `current`
usando il proprietario e richiedendo una costa. Lasciava vuoti `THIS` e
`FROM` e leggeva la provincia dallo scope nella forma numerica.

In Steam 3.04, SHA-256
`62d48c204364dd706584777c2e2b3c7ab3c5f1dd0170872554943575d53d6648`,
il parser è a `0x00886DB0` e l'esecuzione a `0x00886410`. Sono riscontri
statici sul binario nativo. Il campo del controllore in `current` è distinto
dal proprietario, come conferma il confronto in `CControlledByTrigger`
a `0x008CA361`. La risoluzione di `THIS` e `FROM` legge rispettivamente
la provincia e il campo `from_province` dello scope radice. L'ID letterale
viene letto dal payload. [Layout nativo degli scope ed effetti](https://github.com/maxioten/Victoria2-Reverse-Engineering/blob/main/Engine/triggers-and-scopes.md)

| Forma implementata in Alice | Destinazione | Destinatario |
| --- | --- | --- |
| `current` | Provincia primaria | Controllore al momento dell'effetto |
| `THIS` | Provincia della radice `THIS` | Nazione primaria |
| `FROM` | Provincia in `FROM` | Nazione primaria |
| ID numerico | Provincia dell'ID mappato | Nazione primaria |

Per ogni chiamata navale valida, 3.04 alloca direttamente una nave e una
nuova flotta, con forza e organizzazione al 100% ed esperienza zero. Il
percorso `0x008865B1–0x00886733` aggira la coda, i costi e i beni di
costruzione, i requisiti tecnologici, il disarmo, i vincoli di
costa/base/oltremare, la capacità navale e `limit_per_port`. I riferimenti
provinciali espliciti permettono una destinazione diversa dal territorio
controllato dal destinatario. È verificata l'assegnazione anche a province
interne. Navigazione, posizione grafica e simulazione successiva in 3.04
restano fuori dalla prova statica. Il ricalcolo nativo del tetto
(`0x0051F990`) conta la nuova nave nella flotta nazionale. Il momento di
aggiornamento della cache nel percorso scriptato resta da accertare.
[Contratto del tetto 3.04](../TGC/docs/1966_balance_audit.md#raw-values-versus-engine-applied-values)

Il commit Alice locale `dcb6c477948f5d89447fe2eedafff57a26e05232` crea
una flotta per chiamata con le relazioni e il piazzamento militari
esistenti. Il compilatore registra lo scope nazionale nel bytecode
numerico dentro la cella opcode esistente. Il Task 04B usa il controllo
di versione di Alice per escludere le vecchie cache scenario. Gli ID invalidi
e `current` senza controllore nazionale sono no-op difensivi in Alice.
Ciò include il controllo di una fazione ribelle, che Alice rappresenta
con una relazione distinta. Una flotta nell'interno mantiene la posizione
assegnata e la navigazione ordinaria continua a richiedere un collegamento
al mare per uscire. La compilazione di `THIS` nei riferimenti provinciali
`on_battle_won` e `on_battle_lost` conserva la registrazione preesistente
dello scope come nazione. La verifica Task 04A copre invece l'ingresso da
`province_event` e la successiva consegna di `FROM` a un evento nazionale.
La componente terrestre resta una questione distinta.
[Registrazione on-action](https://github.com/schombert/Project-Alice/blob/ed7941d246198687d44ac07d4770eedfd2daecdf/src/parsing/parsers_declarations.cpp#L2014-L2041)

Con MSVC 2022 e Ninja, `Alice`, `AliceIncremental` e `tests_project`
compilano in Windows Debug x64 e Release SSE. In ciascun profilo passano
6 fixture navali con 240 asserzioni e 15 casi CTest selezionati. Le
fixture eseguono parser ed effetti, scope ed eventi accodati, occupazione,
consegne ripetute, classi inattive, input invalidi, ricalcolo di
capacità impiegata e round-trip scenario/save in memoria. Sono verificate
le sostituzioni della localizzazione dei tooltip. Passano anche le 15
regressioni statiche TGC dei Task 34 e 35.

Nella composizione temporanea con la [PR #2363](https://github.com/schombert/Project-Alice/pull/2363)
a `1fd89dc06c2184afaa2232aa65bbccfb9c48ae72`, due concessioni della
stessa classe a fronte di un solo posto consentito producono entrambe la
nave. Dopo la prima concessione il normale comando di costruzione viene
rifiutato, anche dopo la seconda. Il conteggio composto è subito pari a
due, senza ordini in coda. In Debug x64 e Release SSE passano 14 casi
Catch2 con 368 asserzioni e gli stessi 14 casi via CTest. Il selettore
NAVAL_AI legge le navi dalle stesse relazioni usate dalla patch, verificato
a livello sorgente. La matrice ufficiale Visual Studio 2026 e Linux
Clang 23 resta da eseguire sul contributo.

Le 166 chiamate su ciascuna delle due composizioni TGC usano `current`
in otto file effettivi condivisi. La patch rende tecnicamente eseguibili
le consegne di tutti i nove percorsi. Il supporto è integrato nel
[checkpoint adottato](#alice-task-09). Serve un adattamento per capacità
per riaprire i percorsi su Dumcem preservando Victoria II e la protezione
su Alice ufficiale. Ogni modifica alle guardie resta soggetta alle
verifiche in tabella e a una decisione esplicita sul singolo ramo.

#### SUB_UNIT_NAVAL — Verifica indipendente Task 04B

**Contratto nativo.** Sullo stesso binario Steam 3.04, il parser
`0x00886E29–0x00886EA3` conferma i tre selettori e l'ID letterale.
L'esecuzione a `0x00886460–0x00886489` legge `THIS+0x10`, `THIS+0x34`
(provincia di `FROM`) o la provincia primaria, secondo la forma. Le
forme esplicite usano il riferimento nazionale `+0x08/+0x0C` dello
scope corrente. `current` lo sostituisce con `provincia+0x130/+0x134`
a `0x008864B5–0x008864C5`. Il confronto del controllore con il
proprietario (`+0x12C`) è a `0x008CA361`. Le allocazioni sono
`0x008865B1` e `0x008865EA`. Il collegamento della nave è a
`0x00886733` e il piazzamento scrive la provincia in `flotta+0xDC`
a `0x005CB79D`, senza confrontarne il controllore con il destinatario
né richiedere un porto. Il controllo virtuale a `0x0088649B` distingue
la definizione valida da quella nulla (`0x00A31490` e `0x0058CFD0`),
senza imporre sblocchi nazionali. Il costruttore inizializza `+0x3C` e
`+0x40` al valore pieno e `+0x34` a zero. Il serializzatore
`0x005BEC50` identifica rispettivamente i campi tramite i token
`strength`, `organisation` ed `experience`. Il percorso di
concessione non interroga il tetto di costruzione, mentre il ricalcolo
`0x0051FA56–0x0051FAB5` conta le navi registrate per classe. Resta
indeterminato quando questa concessione aggiorni la cache nativa,
insieme alla simulazione successiva di una flotta nell'interno e al
risultato nativo in province ribelli o senza controllore nazionale.
[Layout degli scope](https://github.com/maxioten/Victoria2-Reverse-Engineering/blob/main/Engine/triggers-and-scopes.md)

**Eventi e scope.** Il fix del riferimento raggruppato a un evento
provinciale già censito resta nel candidato come prerequisito diretto di
`sub_unit = { ... value = THIS }`. In Alice il runtime usa la provincia
destinataria come primaria e `THIS`, anche per l'opzione di un giocatore.
Il compilatore della forma breve e il ramo per riferimento non ancora
censito adottavano già questo tipo. Il fix corregge anche effetti
preesistenti. Una catena con ritardi attraversa paese → provincia → paese
e usa `set_country_flag` per distinguere il proprietario raggiunto da
`THIS`, il paese chiamante in `FROM` e la provincia chiamante trasmessa
al secondo evento. In 3.04 il costruttore di scope fissa `THIS` alla
nuova radice. `CProvinceEventEffect` (`0x0088D6B0`) copia la provincia
bersaglio e associa il riferimento del chiamante. `CCountryEventEffect`
(`0x0088D370`) valorizza anche il campo provincia del chiamante quando
disponibile. Alice conserva uno slot `FROM` tipizzato e accoda anche
gli effetti evento senza ritardo per il giorno corrente. La parità
generale nell'ordine degli effetti, con chiamanti di tipi diversi per
lo stesso ID o con campi nativi simultanei resta fuori da questo fix.
La registrazione provinciale di `THIS` in `on_battle_won` e
`on_battle_lost` resta un'anomalia separata.

**Cache, salvataggi e invarianti Alice.** Il commit locale
`f955eec3ecda1992f23bac51ab0585d8bb3c63df` invalida le cache e
corregge la selezione del bersaglio IA per le flotte interne. Il flag della forma numerica
`0x8000` è distinto dai flag scope e resta fuori da `code_mask`.
Il compilatore e il deduplicatore conservano la cella intera. Dispatch
e tooltip condividono il decoder, e la sezione scenario serializza gli
effetti e i loro indici. La versione scenario passa da 184 a 186 nel
candidato autonomo. La versione 185 è già usata dalla PR #2363. Una
composizione che debba distinguersi da entrambe le versioni autonome
richiede un nuovo numero. Nel Task 04B il formato save era ancora 45
con i controlli di checksum esistenti. Le code serializzano ID e
scope, e gli effetti si risolvono dallo scenario caricato. Un eventuale
caricamento di un save storico resta subordinato alla corrispondenza
con lo scenario rigenerato. La fixture navale interna verifica
piazzamento, attrito, eiezione, assenza di una rotta e conteggio della
capacità usata. Alice ricalcola la capacità logistica al normale
aggiornamento. Il bersaglio IA ora ignora le flotte nemiche senza
sbocco prima del confronto delle distanze, evitando che un candidato
interno cancelli un bersaglio marittimo valido. Una flotta interna
resta elencabile nella finestra militare e priva dell'icona portuale.
La diagnostica di scenario per gli ordini di battaglia sull'interno
ha un percorso distinto. Spostare la consegna alla costa cambierebbe
la destinazione richiesta dallo script.

**Regressioni Task 04B e composizione storica.** MSVC 2022 e Ninja ricompilano `Alice`,
`AliceIncremental` e `tests_project` in Windows Debug x64 e Release SSE.
Passano nove casi Catch2, 322 asserzioni e gli stessi nove casi via
CTest per profilo. Le aggiunte coprono cache 184 e 185, dispatch
differito, opzione accodata, flag preesistenti, flotte nell'interno
e round-trip con un'opzione nazionale e un evento provinciale pendenti.
Passano anche le 15 regressioni statiche TGC dei Task 34 e 35.
GitHub conferma la testa di #2363 a `1fd89dc0`. La prova 04A resta
applicabile al conteggio delle concessioni: il merge a tre vie
integra i due percorsi IA distinti e segnala il solo conflitto sulla
versione scenario. Il contributo resta indipendente da #2363, #2364
e NAVAL_AI. La combinazione con un nuovo numero di formato resta da
verificare.
[PR #2363](https://github.com/schombert/Project-Alice/pull/2363)

**Allineamento Task 04D.** L'unico conflitto, in
`assets/localisation/en-US/alice.csv`, è risolto conservando
`scripted_naval_unit`, `leader_entry_tt` e `show_assigned_leaders_tt`.
La routine condivisa di arrivo imposta la data fuori raggio in mare
aperto e la azzera a terra. La consegna in mare accoda il ricalcolo
delle rotte nemiche nella destinazione e agli estremi delle adiacenze
che quella provincia marittima può bloccare. La nave nuova parte
con zero giorni di rifornimento insufficiente e segue le regole
ordinarie di attrito e dismissione IA. La scarsità di rifornimenti
può causare danni anche a una nave che non risulta fuori raggio.

Lo scenario passa da 186 a **187** e il save da 45 a **46**. Il nuovo
schema upstream sostituisce il contatore navale con una data persistente,
aggiunge i giorni di scarso rifornimento alle navi e cambia la
rappresentazione delle adiacenze bloccabili. Il controllo di versione
esclude le cache e i salvataggi precedenti. Si applica la politica
di checksum esistente.

**Regressioni Task 04D.** In Windows Debug x64 e Release SSE, MSVC 2022
e Ninja compilano `Alice`, `AliceIncremental` e `tests_project`.
Per ogni profilo passano 10 casi Catch2 con 377 asserzioni e gli stessi
10 casi via CTest. Le fixture coprono tooltip, concessioni in mare,
porto ed entroterra, invalidazione logistica, attrito, esclusione delle
unità appena concesse dalla dismissione e rilettura degli stati navali, degli
effetti compilati e degli eventi pendenti. Le composizioni con
`limit_per_port` e BATTLE_EVENT sono riscontri storici della base
precedente. La nuova revisione è stata verificata autonomamente.

**CI ufficiale al 2 dicembre 2026.** Sul commit `730383d1`,
[Build Matrix](https://github.com/schombert/Project-Alice/actions/runs/46900452961)
e [Build AppImage](https://github.com/schombert/Project-Alice/actions/runs/46900452990)
sono in `action_required`, in attesa di autorizzazione, con zero job
avviati. Questo è lo stato storico della CI della PR. Il [checkpoint
adottato](#alice-task-09) contiene la correzione locale e le condizioni
dell'audit continuano a valere. Prima di un eventuale ritiro di ciascuna delle
nove guardie valgono la validazione degli scenari delle due composizioni
e le verifiche specifiche della tabella iniziale.

**Rischi nei dati TGC.** Il controllo allo scope di consegna è presente
in SUB_AI_GP, SUB_AI_SP e SUB_FRA. I primi due accoppiano gli addebiti
ai rami idonei. Per SUB_FRA, se manca un porto idoneo, la selezione
salta sia gli undici trasporti sia la riduzione di infamia. Il flag
una tantum e i due cicli di eventi coloniali vengono prima della selezione.

| Percorso | Esito dell'audit statico degli script |
| --- | --- |
| SUB_SWE | Göteborg deve essere posseduta. Il prelievo POP e il flag avvengono anche se l'occupante è il destinatario del cruiser. |
| SUB_FISH | I porti sono selezionati per proprietà e costa. Il costo, le penalità e il cooldown precedono due estrazioni indipendenti per porto. Le estrazioni possono dare zero navi oppure premiare gli occupanti dei porti selezionati. |
| SUB_BEIYANG | L'ingresso verifica la tecnologia e l'assenza di guerra per almeno un candidato, poi invita tutte le grandi potenze ammesse per tag senza ripetere questi due requisiti. Il fornitore che accetta riceve 50.000 e avvia l'evento Qing a cinque giorni. L'opzione Qing addebita 80.000 senza ricontrollare il saldo e mette in coda i sette ironclad a 730 giorni. La consegna spetta a chi allora controlla Weihaiwei, senza verifica di proprietà o controllo Qing. Più fornitori possono incassare. L'eventuale accorpamento degli eventi Qing nel motore originale resta da dimostrare. |
| SUB_EIC | L'opzione dell'EIC, accodata a 20 giorni, prima rilascia SRI e fa ereditare a ENG le province di SRI, poi consegna 20 manowar, 20 commerce raider e 10 steam transport al controllore di Colombo. In Alice un trasferimento effettivo imposta anche il controllore. Se Colombo rimane fuori dal trasferimento, ad esempio dopo una precedente perdita territoriale, lo script legge comunque il controllore di 1321. La presenza di questa condizione è provata staticamente. Il comportamento di un trasferimento sotto occupazione nel motore originale resta da confermare. |
| SUB_JAP | Il Giappone spende 80.000 per il pacchetto, con due ironclad per il giocatore e altre 14 navi per l'IA. Entrambi i rami leggono il controllore di Edo senza verificare che sia giapponese. La decisione *Line of Advantage* resta indipendente. |
| SUB_RUS | L'IA paga 100.000 per otto ironclad e otto trasporti, il giocatore 150.000 per quattro ironclad. Il requisito di pace non verifica il possesso di San Pietroburgo. La consegna spetta al controllore di 994. La riforma autonoma dell'esercito resta indipendente. |

Le consegne al controllore sbagliato e i costi senza consegna sono
riproducibili come esiti condizionali della struttura degli script
anche in Victoria II 3.04. L'audit non attribuisce a questi esiti una
frequenza in campagna. Le guardie restano attive in attesa dell'adattamento
per capacità. La correzione motore adottata è riusabile da altre mod.
Le correzioni generiche ai dati TGC
andranno valutate separatamente prima di una candidatura a TGC upstream.

## Riallineamento alla compatibilità adottata

Il riesame del Task 12 prende come base TGC `8edbc2c41`, TGC upstream
`85f173164` e Alice Dumcem `f126b642`. Il ramo Alice `tgc` a
`f4df684f` aggiunge documentazione al codice adottato. Il tag
`tgc-checkpoint-2026-12-02` resta il riferimento del runtime.
[Policy del fork Alice](https://github.com/Dumcem/Project-Alice/blob/f4df684f672796403a90ff22057d79e705d8e5c8/docs/tgc_fork_maintenance.md) ·
[Riferimento upstream TGC](upstream_delta_register.md)

### Overlay Alice effettivo

Il [manifest](../tools/deploy/alice_overlay.json) ha quattro sostituzioni
con impronta e due aggiunte. Entrambi i cataloghi Alice applicano i medesimi
carrier. Le impronte del core coincidono, la Timeline non sovrascrive queste
sei voci e il confronto strutturale circoscrive i cambiamenti agli eventi
sotto elencati. Il catalogo adatta anche `map/default.map` al percorso del
profilo assemblato. Quella trasformazione serve al caricamento della mappa
ed è indipendente dai workaround di gameplay.
[Catalogo](../tools/deploy/components_alice.json) ·
[Inventari di deployment](../tools/deploy/tests/test_alice_profile.py)

| Voce | Esito e condizione di riesame |
| --- | --- |
| `events/CountryAid.txt` | La capacità di 12 opzioni del parser, della GUI e dell'IA Dumcem rende superflua la suddivisione per capienza. Le differenze strutturali sono i cinque menu di importo da 10 opzioni e le loro seconde pagine `100014–100018`. Candidata P3 alla rimozione. Verificare su importi, ordine, destinatario e `FROM`, pesi, rifiuto, scadenze e opzioni di salvataggi già aperte prima di adottare il file comune. |
| `events/Canals Construction.txt` | Le differenze strutturali rimaste sono `36996` da 11 scelte e la pagina `37001`. Candidata P3 dopo Country Aid, con verifica propria di tutte le coppie di contributi, dei pesi, della scelta automatica e delle code del timer. Le correzioni comuni sul finanziamento, le due sponde, il flag di trattativa, l'autorità di chiusura e il timer `37002` hanno un requisito indipendente dalla paginazione. |
| `localisation/tgc_alice_event_options.csv` | Le due chiavi etichettano le seconde pagine. Eliminare ciascuna chiave dopo la rimozione del suo ultimo chiamante e ritirare il file quando entrambe sono senza lettori. |
| `events/GERFlavor.txt` | Necessario. Il solo delta è il predicato di fabbrica completata nel trigger di `200049`. |
| `events/LiberalRevolutions.txt` | Necessario. Le sette sostituzioni in `10150` applicano lo stesso predicato nel trigger e negli effetti. |
| `scripted triggers/tgc_state_has_completed_factory.txt` | Necessario per i due carrier. Il predicato risponde al requisito sulle fabbriche completate, compresi gli impianti chiusi e con filtro sul titolare. L'helper generico ripristinato dal motore conta anche i cantieri. Riesaminare solo con un predicato equivalente o una decisione sulla prima fabbrica in costruzione. |

Per Country Aid e Chunnel le regressioni ordinarie devono prima confrontare il
carrier con lo script comune e le due composizioni effettive. Valutare generazione
e caricamento al checkpoint che rimuoverà le pagine se restano rischi per la
capienza della finestra, le chiavi o gli eventi pendenti. Gli scenari del
Task 11 riguardano il catalogo con paginazione. La mitigazione rimane utile
su motori vincolati a otto opzioni. Una futura candidatura TGC a monte
dipende dal target effettivo e da una decisione sulla stessa composizione.
[OPTIONS_AID](#options_aid--opzioni-di-country-aid-oltre-il-limite) ·
[OPTIONS_CANAL](#options_canal--opzioni-di-finanziamento-del-chunnel) ·
[FACTORY_STATE](#factory_state--presenza-di-fabbriche-nello-stato)

### Responsabilità tra TGC e Alice

| Esito del riesame | Area e motivazione |
| --- | --- |
| Correzioni generiche TGC da mantenere | Unicità di Santa Anna, solvibilità e destinatari delle concessioni, contratto Beiyang e correzioni comuni del Chunnel. Tutelano le regole del mod su entrambi i target. Il [registro upstream](upstream_delta_register.md#contributi-presentati-e-candidature-residue) distingue le patch riutilizzabili dalle scelte specifiche del fork. |
| Correzioni del motore da mantenere | Il checkpoint integra `limit_per_port`, presenza generica delle fabbriche, `sub_unit` navale, dispatch di battaglia e selezione navale IA costruibile. Mantenere nel motore i relativi contratti e test. Riesaminare la divergenza dopo accettazione o sostituzione upstream e qualifica di un checkpoint. [Contributi Alice](#alice-task-08-checkpoint) |
| Mitigazioni ancora necessarie | L'IA nativa del checkpoint costruisce banche e università con precondizioni di tipo, policy e provincia. Conservare le due esclusioni `project_alice` negli eventi `6200/6201` per evitare un secondo percorso IA da script. In Loader valgono gli ingressi di `buildings_ai`. Conservare il ramo di Carrington in core e Loader, poiché `month` ha base diversa nei due motori. [Costruzione Alice](https://github.com/Dumcem/Project-Alice/blob/f126b642cff401e229765c1f29486eaa3ba0e616/src/ai/ai_economy.cpp#L565-L590) · [Loader](deployment/script_extender_profile.md#dipendenze-e-contenuti) · [Carrington](#carrington_scheduling--annuncio-storico-del-settembre-1859) |
| Mitigazioni superate localmente | Le guardie navali storiche sono già ritirate nei nove percorsi. Le seconde pagine sono superate per capienza ma la rimozione dei carrier è candidata alle condizioni sopra. Conservare il predicato funzionale sulle fabbriche. |
| Mitigazioni ancora utili a monte | La #445 offre le guardie per il caso documentato di Alice ufficiale 1.3.0, indipendentemente da Dumcem. Riesaminare dopo una release rilevante per i target effettivi di TGC upstream che consegni le unità navali. [Concessioni navali](upstream_delta_register.md#sub_unit--concessioni-navali) |
| Scelte del fork e adattamenti ereditati | Le rivoluzioni confessionali e la Timeline sono intenzionali. L'avviso Alice `54` è informativo. `playing_alice` modifica militanza e coscienza in core e Loader. Il motore legge i file Lua in `common`, compreso `zalice_tweaks.lua`. Rimuovere questi adattamenti modificherebbe il comportamento corrente. Le basi quantitative dei parametri Alice restano nel riesame di bilanciamento. [Caricamento dei define](https://github.com/Dumcem/Project-Alice/blob/f126b642cff401e229765c1f29486eaa3ba0e616/src/gamestate/system_state.cpp#L2375-L2388) |
| Equivalenti già recepiti | Le correzioni #428–442 e gli ID delle partizioni #427 hanno riscontri nel [registro hunk per hunk](upstream_delta_register.md#pr-428442-riconciliate-per-hunk). Mantenere solo eccezioni tracciate. `SUB_UNIT` e il nuovo dispatch sono già effettivi nel checkpoint adottato pur avendo PR aperte nel motore ufficiale. |
| Evidenza ancora necessaria | Tempi di costruzione, modificatori navali/valori inerti, ripieghi storici di tecnologie e invenzioni e adattamenti pregressi come `db631a1b2` richiedono confronto per singolo consumatore. Le correzioni di coda e costruzione cambiano i presupposti dell'audit storico. Non ritirare valori o adattamenti condivisi sulla sola base dell'etichetta «compatibilità Alice». [Modello di bilanciamento](../TGC/docs/1966_balance_audit.md#raw-values-versus-engine-applied-values) |

La scansione degli script effettivi trova sei letture di `project_alice`
nei profili condivisi Victoria II e Alice. Due sono in
`BanksAndUniversities.txt`, due nel calendario Carrington, una nell'avviso
e una in `playing_alice`. Nei profili Loader restano le quattro letture
negli ultimi tre casi, dai carrier `JANFlavor.txt` e
`triggered_modifiers.txt`. Il flag resta un identificatore del motore.
I test e le procedure devono selezionare contenuto e checkpoint adottati
tramite i cataloghi e i riferimenti Git.

Il deployer mantiene i sei profili, la Timeline opzionale, l'ownership,
gli hash, lo stato transazionale e il rollback. La ricetta adottata dei
Task 10C e 11 chiama il deployer nel guest con i nomi `core+alice` e
`core+alice+1966`. Le modalità Alice versionate di `runtime_lab.py`
usano ancora i nomi della ricetta 1.3.0. Valutare il riallineamento della
ricetta al prossimo checkpoint di scenario con fixture di isolamento,
cataloghi e ricevute. La verifica del Task 12 richiede solo i test dei profili.
[Ricetta del laboratorio](deployment/runtime_lab_operations.md) ·
[Garanzie del deployer](deployment/local_deployment.md)

### Prossimi passi e verifiche residue

L'ultimo checkpoint runtime è il [Task 11](#task-11--verifica-delle-vittorie-teocratiche-e-della-cattura-di-santa-anna),
con TGC `0bf8f38b0` e Alice `f126b642`. Il Task 12 chiude Santa Anna,
corregge il test Loader e aggiorna le istruzioni. Il suo diff locale riguarda
test e documentazione, per cui le ricevute esistenti restano applicabili agli
script invariati. Nessun aggiornamento delle installazioni operative fa parte
di questo checkpoint. Il controllo in sola lettura del Task 12 trova ancora
i venti filtri teocratici precedenti e l'evento `44840` senza guardia nella
radice Steam, nelle due radici Loader e nei due profili Alice operativi.
Il binario Alice operativo coincide con quello qualificato. Il prossimo
deployment operativo deve quindi includere le due correzioni del Task 11.
Scegliere allora i profili da aggiornare, esaminare il piano e conservare
pacchetto qualificato e [rollback](#alice-task-09).

**Verifiche Task 12.** Passano le 210 regressioni statiche TGC e la suite di
deployment di 137 casi, con sei salti sulle funzioni di collegamento del
filesystem. Il test Loader mirato passa e i conteggi delle guardie
corrispondono all'inventario dei sei profili. La [PR #448](https://github.com/The-Grand-Combination/The-Grand-Combo/pull/448)
è verificata staticamente da sola su `85f173164`. Il perimetro non ha
richiesto scenari, build, prove di campagna, validator o audit 1966.

| Priorità | Lavoro, dipendenze e condizione di ripresa |
| --- | --- |
| P2 · Diagnostica Timeline | Raggruppare le 34 firme di tecnologie e invenzioni dalle ricevute del Task 11 per causa, risolvere riferimenti e verificare definizioni e composizione con i controlli 1966 pertinenti. Livello 2 per diagnosi e fix. Accorpare il livello 3 sulla revisione che correggerà errori di generazione e caricamento. |
| P2 · OOB e altri avvisi | Partire da [OOB_NO_POP](#oob_no_pop--reggimenti-privi-di-pop-soldato) e [OOB_OWNER](#oob_owner--provincia-dorigine-sotto-altro-proprietario). Verificare effettivi, reclutamento, proprietà e inventario avvisi del Task 11. Classificare gli altri avvisi per impatto osservabile. Livello 2 prima di valutare un nuovo scenario. |
| P2 · Meccaniche navali, valori inerti e bilanciamento 1836–1966 | Riprendere [NAVAL_TIMING, NAVAL_AI e BALANCE](#questioni-rinviate) con la revisione delle assunzioni dell'auditor. Scegliere una famiglia e stabilire ruoli, finestre operative e misure di progressione, infrastrutture, logistica e portaerei prima della taratura. Confrontare i consumatori sui due target. Livello 2, poi eventuale livello 3 o 4 legato a un rischio dimostrato. |
| P3 · Paginazione e procedure Alice | Applicare le condizioni per Country Aid, Chunnel e localizzazione qui sopra. Sfruttare un checkpoint previsto per verificare la ricetta del laboratorio. Rimuovere i carrier solo dopo aver verificato le regressioni di scope, sequenza e costi. |
| P3 · Candidature upstream | Seguire le PR senza nuove proposte implicite. Dare precedenza ai fix minimi con contratto condiviso. I candidati con scelte di gameplay, campi inerti o salvataggi mantengono le dipendenze indicate nel [registro](upstream_delta_register.md#contributi-presentati-e-candidature-residue). Livello 1 per refusi isolati e livello 2 per correzioni scriptate, con l'eventuale verifica richiesta dal target upstream. |
| P1 condizionale e ricerca rinviata | [CRASH_1949](#questioni-rinviate) richiede una fixture identificabile e un nuovo mandato. [SCENARIO_CHECKSUM](#scenario_checksum) si riprende se il checksum incide su una decisione concreta di compatibilità o multiplayer. Qualsiasi nuova prova di campagna segue il criterio più restrittivo del Project Hub. |

## Questioni rinviate

| ID e area | Gravità, blocco e priorità | Evidenza, decisione aperta e condizione di riesame |
| --- | --- | --- |
| NAVAL_AI · portaerei e selezione AI | Alta condizionata allo scenario di ricerca · No · P2 · Rinviata | **Sorgenti**, Alice 1.3.0, criterio in entrambe le composizioni e concorrenza della portaerei nella Timeline. Per le nuove costruzioni Alice sceglie una classe per categoria usando lo scafo base e poi verifica il porto, senza un secondo candidato. Nello scenario con tutte le classi attive, scafo 65 perde contro 70 e 80 anche con porto 7. Il refit usa criteri diversi. La composizione delle flotte in partita e il confronto V2 restano aperti. Riesaminare nel workstream navale o quando cambia la selezione, con una decisione su varietà delle flotte e ruolo delle categorie. [Diagnostica AI](../TGC/docs/1966_balance_audit.md#alice-naval-ai-selection-diagnostics) |
| NAVAL_TIMING · costruzione e logistica navale | Media · No · P2 · Rinviata | **Sorgenti**, Alice 1.3.0, entrambe. La curva provvisoria conserva il tempo base 90 e porta i tempi nazionali dei trasporti a 45/35 con tutti gli effetti diretti. Questi valori regolano l’approvvigionamento. La consegna dipende anche dalla soglia di 90 giorni dall’accodamento, dalla posizione e dalle merci. Su 3.04 è verificato il calcolo della durata programmata all'accodamento, con contributi nazionale e provinciale. Restano aperti i nomi script dei due slot nativi, l'avanzamento della coda, i tempi effettivi e la capacità produttiva. Riesaminare quando si calibra la progressione navale o cambia il consumatore Alice, mantenendo la positività e verificando la coda. [Curva provvisoria](../TGC/docs/1966_balance_audit.md#provisional-transport-production-curve) · [Accodamento 3.04](../TGC/docs/1966_balance_audit.md#victoria-ii-304-naval-construction-at-enqueue) · [Contratto Alice](../TGC/docs/1966_balance_audit.md#alice-130-naval-construction-and-scripted-grants) |
| ALICE_REMAINING · compatibilità residua dei campi | Media · No · P2 · Aperta | L'audit storico 1.3.0 rilevava `priority` scartato in 21 unità core e 23 con Timeline, e `limit_per_port` in 10 e 12. Il checkpoint adottato applica il tetto nazionale per classe, calcolato dai porti idonei e confrontato con flotte e ordini in coda. Restano `priority`, almeno legato alla precedenza dello sprite in 3.04, UNIT_STRENGTH, UNIT_WEIGHT e gli altri campi da riesaminare per consumatore durante il lavoro unità/IA. Ricalibrare le proiezioni dell'audit sulla base verificata. [Schema storico](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/parsing/parser_defs.txt#L512-L542) · [Contratto applicato](../TGC/docs/1966_balance_audit.md#raw-values-versus-engine-applied-values) |
| BALANCE · bilanciamento 1836–1966 | Da stimare · No · P2 · Aperta | L'audit ora normalizza la disciplina terrestre e rispetta la precedenza adiacente degli ID di ricerca in Alice. Nessun valore di gioco è stato ritoccato. Le soglie legacy restano non validate. La collisione `social_psychology` ora segue la precedenza di Alice nella datazione applicata, con limite di ricerca 1910 per `scholarships`. Il prossimo punto di ripresa è definire ruoli e finestre operative misurabili per una sola famiglia, quindi confrontare requisiti, valori applicati e disponibilità effettiva. [Contratto legacy](../TGC/docs/1966_balance_audit.md#legacy-normative-contract) |
| CRASH_1949 · stabilità di campagna | Alta · Condizionale · P1 · In attesa di evidenza | Il rapporto storico colloca l'arresto a fine aprile 1949. Il riesame statico di checkout, archivio sintetico e Hub non ha trovato una fixture identificabile o una data esatta negli script. Data approssimativa e sola etichetta di un evento non consentono attribuzione. Riprendere con motore, revisione, profilo e salvataggio o traccia a ridosso del giorno fatale. Nessuna campagna o prova live è stata avviata. |

**NAVAL_TIMING · correzione inclusa in Dumcem.** La #2324 rimuove il minimo legato alla data di accodamento. Il tempo nazionale moltiplicato per il fattore globale regola l'approvvigionamento e i giorni di progresso necessari. Avanza la testa della coda se il porto è controllato. Servono giorni sufficienti e paniere completo. Il tempo richiesto può cambiare durante i lavori, a differenza del termine programmato all'accodamento in 3.04. Prima di ritarare i valori, verificare coda, carenze e curve su Victoria II 3.04 e sul checkpoint adottato. [PR #2324](https://github.com/schombert/Project-Alice/pull/2324) · [Avanzamento](https://github.com/schombert/Project-Alice/blob/ed7941d246198687d44ac07d4770eedfd2daecdf/src/economy/construction.cpp#L1182-L1259)

**NAVAL_AI · PR #2367.** Il Task 03B ha riallineato senza conflitti il
selettore al `main` ufficiale `a3006d9e8d229dc52877a5dd76a6cfab230a745d` e ha
aggiunto una regressione sul superamento della capacità di rifornimento navale.
La revisione pubblicata al Task 03B era `4e58db274eb71e9d099039c1f68a60d64a781a7e`. Il `main`
lascia la coda vuota se la classe preferita richiede un porto di livello 2 e
l'unico porto è di livello 1, anche con un'alternativa sbloccata e costruibile.
La patch seleziona una classe per categoria e per ciclo, per scafo base e ID a
parità, e verifica ogni ordine prima di accodarlo. Conserva priorità dei porti,
regola della coda nazionale, budget e refit. [PR #2367](https://github.com/schombert/Project-Alice/pull/2367)
· [Selettore upstream](https://github.com/schombert/Project-Alice/blob/a3006d9e8d229dc52877a5dd76a6cfab230a745d/src/ai/ai.cpp#L515-L650)

La #2362 conserva il calcolo della dimensione desiderata della flotta. La
penalità globale si applica al rifornimento e ai rinforzi delle flotte. La
fixture con uso di 36 punti su 30 e fattore 0,8 conferma il ripiego per il
decimo trasporto e il rispetto del budget di combattimento. Attrito,
dismissione e sostenibilità nel corso di una campagna restano distinti
dall'ammissibilità degli ordini navali. La patch autonoma conserva
scenario/save 184/45 e lo schema DataContainer del `main` verificato. [PR #2362](https://github.com/schombert/Project-Alice/pull/2362)

Con MSVC 2022 e Ninja, Windows Debug x64 e Release SSE compilano `Alice`,
`AliceIncremental` e `tests_project`. In ciascun profilo passano 9 casi Catch2
con 45 asserzioni e 18 CTest selezionati. La composizione isolata
`64237f52` con la #2363 a `1fd89dc0` sulla nuova base passa in Release SSE
con 3 casi mirati e 66 asserzioni, i 7 casi della #2363 con 102 asserzioni
e 10 CTest. Le fixture coprono navi esistenti e ordini pendenti, ripiego
a tetto già raggiunto, blocco prima dell'ordine che supererebbe il tetto
e contabilizzazione degli ordini effettivi. Il tetto per classe resta
distinto dalla penalità globale. La composizione usa scenario 192 e save 45.
[PR #2363](https://github.com/schombert/Project-Alice/pull/2363)

Build Matrix e Build AppImage hanno superato le verifiche ufficiali su
`4e58db27` dopo la pubblicazione.
[Build Matrix](https://github.com/schombert/Project-Alice/actions/runs/46922543863)
· [Build AppImage](https://github.com/schombert/Project-Alice/actions/runs/46922544463)

<a id="alice-naval-ai-review-2367"></a>

**Follow-up della review del 4 dicembre 2026.** La PR #2367 è aperta, con
review `COMMENTED`. La revisione pubblicata
[`c8e7acdb`](https://github.com/Dumcem/Project-Alice/commit/c8e7acdb3001ad2f99a335b74b36624d381c6bb3)
prova prima la miglior classe sbloccata e cerca il ripiego in modo
incrementale. La graduatoria conserva scafo base e ID più basso a parità.
Il riepilogo raccoglie anche il costo di rifornimento minimo delle classi
sbloccate. L'ammissibilità per il budget della classe selezionata resta
distinta dalla costruibilità.
[Risposta nel thread](https://github.com/schombert/Project-Alice/pull/2367#discussion_r4796862252)

Al primo ripiego che li richiede, il selettore calcola i livelli massimi
delle basi costiere possedute e controllate, per tutti i porti e per quelli
domestici. Li riusa fino alla fine del ciclo di quella nazione. L'attivazione,
la proprietà, il controllo e la capitale sono riletti a ogni ciclo. Il
predicato legge anche gli ordini accodati durante il ciclo e, con #2363, lo
spazio residuo per classe. Una cache duratura della classe vincente avrebbe
bisogno di invalidazioni anche per scenari, caricamenti, effetti scriptati e
scadenza del disarmo. Il riepilogo usa solo dati correnti e memoria locale.

Il selettore elimina vettori e ordinamenti delle classi e conserva
l'ordinamento dei porti. Con tre classi in ordine crescente di scafo e 24
porti, il modello conta 1→1 chiamate al predicato se la preferita può usare il
primo porto, 49→25 se due classi richiedono basi troppo avanzate, 72→24 se
tutte richiedono basi troppo avanzate e 25→26 se la preferita è a tetto e il
miglior ripiego è esaminato dopo un'alternativa costruibile. Nei casi di
ripiego il riepilogo può richiedere una lettura dei livelli dei 24 porti.
Con tutte le classi a tetto il limite resta 72 chiamate. Su MSVC il precedente
ordinamento di tre classi usa da due a cinque confronti di scafo secondo
l'ordine degli ID. Il percorso della preferita ne usa due. Sono conteggi di
operazioni, senza misure dei tempi di esecuzione.

Su Windows x64, MSVC 2022 e Ninja compilano `Alice`, `AliceIncremental`
e `tests_project` in Debug e Release SSE. In ciascun profilo autonomo
passano 11 casi Catch2 con 184 asserzioni e 20 CTest. Le fixture nuove
confrontano 24 permutazioni di ID con il selettore ordinato e rieseguono
il ciclo dopo cambi di attivazione, base navale, controllo, capitale e
proprietà. La composizione isolata Release SSE applica il selettore a
`64237f52`, che include #2363 a `1fd89dc0`, e supera 10 casi Catch2 con
168 asserzioni e 10 CTest. Il merge
[`0deda14d`](https://github.com/Dumcem/Project-Alice/commit/0deda14dfe3a87d0ea725d5d86e756c87c3d61c1)
sul ramo consolidato `tgc` supera in entrambi i profili 48 casi Catch2 con
1.376 asserzioni e 48 CTest, comprese le interazioni tra le cinque
correzioni del motore. I formati scenario/save restano quelli delle basi
verificate. Le verifiche si limitano a build e fixture deterministiche.
Alla pubblicazione, la CI ufficiale su `c8e7acdb` richiede autorizzazione.
[Build Matrix](https://github.com/schombert/Project-Alice/actions/runs/47290657581)
· [Build AppImage](https://github.com/schombert/Project-Alice/actions/runs/47290657566)

Il ripiego su una classe costruibile è incluso nel
[checkpoint Dumcem adottato `f126b642`](#alice-task-09) nella revisione
originaria. Varietà delle flotte,
ruolo delle portaerei, bilanciamento navale e confronto con Victoria II
restano aperti.

**ALICE_REMAINING · contributo upstream per `limit_per_port`.** Il difetto è
confermato in Alice alla revisione [`ed7941d2`](https://github.com/schombert/Project-Alice/commit/ed7941d246198687d44ac07d4770eedfd2daecdf).
La [PR #2363](https://github.com/schombert/Project-Alice/pull/2363) è
aperta verso `schombert/Project-Alice:main` da
[`Dumcem/Project-Alice:codex/naval-limit-per-port`](https://github.com/Dumcem/Project-Alice/tree/codex/naval-limit-per-port)
al commit `1fd89dc06c2184afaa2232aa65bbccfb9c48ae72`. La prima revisione,
`ec825953a936fae711aa7ed94d2f135fd7383bea`, includeva le correzioni di
localizzazione e dei lotti dell’audit indipendente.
L'evidenza nativa è nel [contratto 3.04](../TGC/docs/1966_balance_audit.md#raw-values-versus-engine-applied-values).
Con MSVC 2022 passano localmente Debug x64 e Release SSE per `Alice`,
`AliceIncremental` e `tests_project`. Entrambi i profili superano 7 test
navali con 85 asserzioni, 21 casi CTest selezionati inclusi i test navali
e 2 test di parsing dei file di gioco.

Al 30 novembre 2026, Build Matrix ha compilato Windows Debug con Visual Studio
2026 e Linux Debug con Clang 23 sul commit pubblicato. Build AppImage ha
compilato, confezionato e caricato l'artefatto Linux. Le regressioni Catch2 e
CTest sono locali. A quel punto la PR era Draft dopo sei commenti inline aperti sulle
precondizioni dei comandi navali e sulla copertura del checksum dello
scenario. Il passaggio a Ready for review era ancora sospeso in quel checkpoint.
[Build Matrix](https://github.com/schombert/Project-Alice/actions/runs/46365946380) · [Build AppImage](https://github.com/schombert/Project-Alice/actions/runs/46365946208) · [Revisione](https://github.com/schombert/Project-Alice/pull/2363#pullrequestreview-6111741102)

Il seguito del Task 01D è stato pubblicato con il Task 01E.
I quattro rami dell'IA verificano `can_start_naval_unit_construction`
prima di chiamare l'esecutore `void`. Le code del giocatore e dell'host
validano ogni ordine sullo stato aggiornato. La regressione sul writer
reale conferma che alterare il solo `limit_per_port` cambia il checksum
nell'header, mentre i byte della sezione DataContainer hashati da upstream
restano identici. Le definizioni delle unità sono serializzate prima di
`checksum_offset`. Il contributo al checksum resta limitato alle classi
navali con tetto configurato e preserva il digest precedente per scenari
senza tetti navali a parità di dati serializzati. In Windows Debug x64 e
Release SSE con MSVC 2022 sono stati
compilati `Alice`, `AliceIncremental` e `tests_project`. In entrambi i
profili passano gli 8 casi navali con 144 asserzioni e gli stessi 8 casi
via CTest. La descrizione della Draft PR riporta queste verifiche. Sono
state pubblicate le risposte sulla [separazione dei comandi](https://github.com/schombert/Project-Alice/pull/2363#discussion_r4744328140)
e sul [checksum](https://github.com/schombert/Project-Alice/pull/2363#discussion_r4744328519).
I sei thread restano irrisolti. GitHub li segnala come riferiti a righe
superate dal nuovo commit.

Su `87e4c440` sono passati [Build Matrix](https://github.com/schombert/Project-Alice/actions/runs/46495100928)
(Windows Debug con Visual Studio 2026 e Linux Debug con Clang 23) e
[Build AppImage](https://github.com/schombert/Project-Alice/actions/runs/46495101037).
Ai riscontri sul commit `87e4c440`, la PR era Draft e i sei thread erano irrisolti.

Nel Task 01F il revisore ha confermato che il checksum degli scenari
esclude la sezione handwritten e ha raccomandato di rinviare la copertura
alla correzione generale del motore. La prova del Task 01D confrontava
due serializzazioni con il solo `limit_per_port` diverso. Cambiavano i byte
prima di `checksum_offset`, mentre la sezione DataContainer sottoposta a
hash da upstream era identica. La variazione del checksum nell'header
misurata allora dipendeva dal contributo supplementare sperimentale.
[Osservazione del revisore](https://github.com/schombert/Project-Alice/pull/2363#discussion_r4746580026) ·
[Fixture del confronto](https://github.com/Dumcem/Project-Alice/blob/87e4c440a02a30e083e644be4cb4d0a9906ee10a/tests/naval_construction_tests.cpp#L126)

Il commit `1fd89dc06c2184afaa2232aa65bbccfb9c48ae72`, pubblicato nel Task 01G,
ripristina il writer upstream e rimuove il test che imponeva un hash
specifico per il tetto. `limit_per_port` resta serializzato. La versione
scenario 185 richiede di rigenerare le cache, comprese quelle prodotte con
il checksum sperimentale. A parità di dati DataContainer, differenze nei
campi handwritten, incluso il tetto, possono passare inosservate al
confronto del checksum nel multiplayer. Per il multiplayer servono gli
stessi dati scenario. La descrizione della Draft PR riporta il percorso
originale e le conseguenze per la compatibilità. I sei thread restano
irrisolti e GitHub li segnala come riferiti a righe superate dal diff.
[Risposta tecnica](https://github.com/schombert/Project-Alice/pull/2363#discussion_r4750886152)

Sul nuovo commit passano localmente le build Windows Debug x64 e Release SSE di
`Alice`, `AliceIncremental` e `tests_project` con MSVC 2022.
In entrambi i profili passano i 7 casi navali con 102 asserzioni e gli
stessi 7 casi via CTest.
Al 2 dicembre 2026 entrambi i workflow di `1fd89dc0` sono riusciti. Build Matrix
ha compilato Linux Debug con Clang e Windows Debug, inclusi `Alice` e
`AliceIncremental` su Windows. Build AppImage ha compilato, confezionato e
caricato il pacchetto Linux. Nei job non risultano regressioni eseguite.
[Build Matrix](https://github.com/schombert/Project-Alice/actions/runs/46602633046) · [Build AppImage](https://github.com/schombert/Project-Alice/actions/runs/46602633040)

**Ricognizione su Alice `a3006d9e`.** La ricognizione iniziale usava analisi statica e simulazione Git. La tabella include le verifiche di composizione del Task 03B.

| Contributo | Esito sulla nuova base |
| --- | --- |
| [limit_per_port #2363](https://github.com/schombert/Project-Alice/pull/2363) | Il Task 03B verifica la composizione con NAVAL_AI e la ricostruzione del limite da scenario e save nello schema aggiornato. Il tetto per classe e gli ordini in coda restano distinti dalla penalità globale di rifornimento. |
| [FACTORY_STATE #2364](https://github.com/schombert/Project-Alice/pull/2364) | Compatibile senza modifiche apparenti. Relazioni di fabbriche, cantieri e province dello stato utilizzate dalla patch invariate. I predicati upstream restano stub. |
| [SUB_UNIT #2365](https://github.com/schombert/Project-Alice/pull/2365) | Allineamento circoscritto alla localizzazione inglese. Verifiche mirate di arrivo e persistenza da eseguire alla ripresa. |
| [NAVAL_AI #2367](https://github.com/schombert/Project-Alice/pull/2367) | Allineato e verificato sulla nuova base. La composizione con #2363 usa il selettore NAVAL_AI al posto delle quattro guardie IA sovrapposte e applica il tetto per classe nel comando di costruzione. |

<a id="alice-task-08-checkpoint"></a>

**ALICE_REMAINING · Task 08 · stato al 2 dicembre 2026.** Alla pubblicazione il ramo
[`Dumcem/Project-Alice:tgc`](https://github.com/Dumcem/Project-Alice/tree/tgc)
e il tag [`tgc-checkpoint-2026-12-02`](https://github.com/Dumcem/Project-Alice/tree/tgc-checkpoint-2026-12-02)
puntavano a `f126b642cff401e229765c1f29486eaa3ba0e616`. Il `main` del fork
è stato allineato in fast-forward alla base ufficiale
[`a3006d9e`](https://github.com/schombert/Project-Alice/commit/a3006d9e8d229dc52877a5dd76a6cfab230a745d).
Le cinque PR erano aperte e Ready for review. Le revisioni sotto sono
integrate nel checkpoint pubblicato e il ramo conserva la provenienza
di ciascun contributo. La colonna CI riporta la fotografia upstream del
Task 08. Qualificazione e [adozione locale](#alice-task-09) hanno evidenze proprie.

| PR | Revisione integrata | CI ufficiale alla verifica |
| --- | --- | --- |
| [#2363 · limit_per_port](https://github.com/schombert/Project-Alice/pull/2363) | `1fd89dc0` | [Build Matrix](https://github.com/schombert/Project-Alice/actions/runs/46602633046) e [Build AppImage](https://github.com/schombert/Project-Alice/actions/runs/46602633040) superate |
| [#2364 · FACTORY_STATE](https://github.com/schombert/Project-Alice/pull/2364) | `4f5a62e5` | `action_required` |
| [#2365 · SUB_UNIT](https://github.com/schombert/Project-Alice/pull/2365) | `730383d1` | `action_required` |
| [#2366 · BATTLE_EVENT](https://github.com/schombert/Project-Alice/pull/2366) | `f3122382` | `action_required` |
| [#2367 · NAVAL_AI](https://github.com/schombert/Project-Alice/pull/2367) | `4e58db27` | `action_required` |

**Verifiche e build.** MSVC 2022 e Ninja compilano `Alice`,
`AliceIncremental` e `tests_project` in Windows Debug x64 e Release SSE.
Per ogni profilo passano 46 casi Catch2 con 1.237 asserzioni e gli stessi
46 casi in CTest, comprese le interazioni fra le correzioni, il round-trip
dei dati e il rifiuto delle versioni incompatibili. Il checkpoint usa
scenario **193** e save **47**. La build locale Release SSE include launcher,
asset e librerie runtime e si trova nel pacchetto
`2026-12-02-f126b642-win64-sse` con `BUILD.json` e `SHA256SUMS.txt`.
Il Task 09 ha rilevato che questo primo pacchetto ometteva i binding
generati in `assets/lua/engine`. Per la qualifica runtime usare il
[pacchetto ripristinato](#alice-task-09).
La [politica permanente del fork](https://github.com/Dumcem/Project-Alice/blob/tgc/docs/tgc_fork_maintenance.md)
disciplina contributi, monitoraggio delle PR, sincronizzazioni e autonomia
del ramo consolidato.

<a id="alice-task-09"></a>

**Task 09 · qualificazione del checkpoint.** All'epoca Victoria II 3.04 e
Project Alice ufficiale 1.3.0 erano i riferimenti minimi. Il ramo
[`Dumcem/Project-Alice:tgc`](https://github.com/Dumcem/Project-Alice/tree/tgc)
è il motore Alice supportato dal Task 10B al checkpoint qualificato e adottato.
Il checkpoint adottato `f126b642` usa i formati scenario 193 e save 47.
Per i contributi e le sincronizzazioni si applica la
[politica del fork Alice](https://github.com/Dumcem/Project-Alice/blob/tgc/docs/tgc_fork_maintenance.md).

**Adozione operativa · Task 09B.** Dal 3 dicembre 2026 il checkpoint
Dumcem `f126b642` (tag `tgc-checkpoint-2026-12-02`) è il motore Alice
normalmente utilizzato. Le cinque correzioni del Task 08 sono implementate,
pubblicate, integrate e adottate a questo checkpoint. Lo stato delle
relative PR upstream segue il proprio iter. La radice è
`%USERPROFILE%/Games/Victoria2-TGC-Alice`, accanto alle radici Loader,
con i soli dati base copiati da Steam e il pacchetto runtime corretto.
Il collegamento **Project Alice - TGC** nel menu Start avvia il launcher
con quella directory di lavoro. Steam conserva il deployment Victoria II
`core+1966` a `608d1867d` e resta separata dai profili Alice.

Il deployer ha pubblicato `core+alice` e `core+alice+1966` da `d9a919060`
con due cicli `plan → apply → verify`. Core è stato generato prima di
aggiungere Timeline per evitare la selezione ambigua con `-modsMask`.
Entrambi gli scenari 193 sono stati caricati fino alla finestra iniziale
responsiva con ambedue i profili presenti. I conteggi coincidono con il
Task 09 e provengono da una nuova generazione sulla radice operativa.
Cambiano solo i riferimenti di riga per i tre avvisi sui canali.

| Profilo | Errori non fatali / avvisi | Scenario operativo | SHA-256 |
| --- | ---: | --- | --- |
| `core+alice` | 20 / 320 | `TGC-Dumcem-Core-193.bin` | `e7b0a63b5c359c0e7a03d1d15e7795f1c82730fb9ed82222cb35c35fcf2b38cf` |
| `core+alice+1966` | 54 / 320 | `TGC-Dumcem-Timeline1966-193.bin` | `05b1dc8b4a476a96303f2632aa83b20273b9e377621e0f10035b189b67a82083` |

I 713 file del pacchetto, compresi i 141 binding Lua, sono stati verificati
prima della copia e nella radice operativa. I binari ufficiali sono stati
tolti dalla radice Steam dopo aver verificato il backup e l'avvio di Dumcem.
DLL e asset residui della 1.3.0 restano in Steam per evitare modifiche a
componenti condivisi. Il confronto integrale di Steam e Loader ha rilevato
solo la rimozione dei cinque eseguibili Alice in Steam. Nei dati Alice sono
cambiate le cache degli scenari. I caricamenti hanno aggiunto due directory
vuote per i salvataggi e nuove righe al log di console, preservandone il
contenuto precedente. Salvataggi e configurazioni personali sono identici.
Nello stato del deployer sono stati aggiunti solo i registri delle due
transazioni per la nuova radice.

Per gli aggiornamenti TGC, eseguire `plan → apply → verify` nella radice
Alice per ciascun profilo interessato e rigenerare lo scenario dal deployment
verificato. Per un aggiornamento del motore, qualificare esplicitamente il
nuovo checkpoint, verificare il pacchetto completo e rigenerare gli scenari
con la composizione prevista. [Checklist del pacchetto Windows](https://github.com/Dumcem/Project-Alice/blob/faae1ad76f29508eac6f9c8e85e85db43a7435ab/docs/tgc_fork_maintenance.md#windows-runtime-packages)

Il launcher del checkpoint prova ancora `Alice512.exe` e `AliceSSE.exe`
in alcuni percorsi. Un aggiornamento deve mettere da parte le vecchie
varianti, per evitare che vengano avviate con scenari 193. Il pacchetto
del checkpoint fornisce la build Release SSE come `Alice.exe`. Il percorso
multiplayer chiede `AliceSSE.exe` e richiede un nome di eseguibile verificato
prima dell'uso. Le verifiche del Task 09 riguardano il caricamento locale.
[Selezione degli eseguibili nel launcher](https://github.com/Dumcem/Project-Alice/blob/f126b642cff401e229765c1f29486eaa3ba0e616/src/launcher/launcher_main_win.cpp#L244-L333)

**Pacchetto runtime corretto.** Il launcher del primo pacchetto si
arrestava in `custom_ffi.lua` con `ffi` non inizializzato. CMake genera i
binding Lua nel checkout sotto `assets/lua/engine`. L'assemblato distribuiva
solo gli asset copiati nella directory del launcher. Il pacchetto locale
`2026-12-03-f126b642-win64-sse-runtime` integra i 141 file Lua già prodotti
dalla stessa compilazione. Mantiene i binari originali e registra 713 file
con SHA-256 nel nuovo manifesto. [Generazione CMake](https://github.com/Dumcem/Project-Alice/blob/f126b642cff401e229765c1f29486eaa3ba0e616/CMakeLists.txt#L630-L639)

**Validazione nel laboratorio Windows.** Entrambi i profili Alice hanno
superato `plan → apply → verify` da `ee133e0d`. In ogni guest gli stessi
file TGC verificati hanno alimentato la generazione con il launcher
ufficiale e quella con Dumcem. Gli scenari incorporano la radice base
e la directory della composizione prevista. Dumcem ha caricato entrambi
gli scenari 193 con la finestra iniziale responsiva e uscita 0. Le prove
si sono fermate prima dell'ingresso in campagna. Il formato save 47 è
attestato dal checkpoint e dalle regressioni sintetiche del Task 08.

| Profilo | Alice 1.3.0, errori non fatali / avvisi | Dumcem, errori non fatali / avvisi | SHA-256 scenario Dumcem |
| --- | --- | --- | --- |
| `core+alice` | 57 / 295 | 20 / 320 | `e6a7b46c60f3c3619b72be5b5e64022eed9161da352b3e4b00a838a9b059ed4e` |
| `core+alice+1966` | 91 / 295 | 54 / 320 | `6e773d169130566b7654a70d57f4e76924c59fe97e9432ad177cef6159690092` |

I manifest dei deployment sono `78c93c5bf9429f06256ef3e8fa2f27d1e96873293515416162996a6872b030c3`
per Core e `fdcc792e3832e83cf371abf679577487e32e793b6cf59ba4b9febf716527dbbd`
per Timeline. Le ricevute e i log sono archiviati come `task09-dumcem-core-retry2`
e `task09-dumcem-1966` nel [laboratorio](deployment/runtime_lab_operations.md).
Le generazioni riuscite riusano la configurazione offline con vGPU del
Task 16. Il guest senza vGPU si era fermato su `WGL_ARB_create_context`.
Alla chiusura di entrambe le sessioni risultano invariati 105 ambiti host
protetti e coincidono le impronte del supplemento Lua.

**Lettura della diagnostica.** I 20 errori nuovi in ciascun profilo riguardano
`agree_with_ruling_party = yes` negli effetti dei ribelli. Lo schema di
Alice tipizza il parametro come numero in entrambe le versioni. Il parser
1.3.0 ignorava le lettere e restituiva zero. Il parser della base ufficiale
`a3006d9e` segnala il token invalido e il chiamante conserva zero come
ripiego. È un problema di dati reso visibile dal parser più rigoroso.
Il [riesame del Task 11](#rebel_party_support--militanza-dopo-la-vittoria-teocratica)
ricostruisce il confronto su Victoria II 3.04 e documenta la correzione.
[Parser 1.3.0](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/parsing/float_from_chars.cpp#L30-L67) · [Parser upstream del checkpoint](https://github.com/schombert/Project-Alice/blob/a3006d9e8d229dc52877a5dd76a6cfab230a745d/src/parsing/float_from_chars.cpp#L30-L67)

In entrambi i profili scompaiono le due segnalazioni di registrazione di `44840` e le
quattro sui successori. La regressione sintetica del motore copre il
dispatch. La verifica della catena TGC si ferma prima della campagna. Spariscono i 57
errori OOB della 1.3.0 e restano avvisi su effettivi e ricerca di POP
soldato. Restano i 34 errori aggiuntivi della Timeline relativi a tecnologie
e invenzioni. Il confronto include otto avvisi sul collegamento GFX dei terreni
e un avviso sulla relazione `-400` di `PRG_oob.txt`. Il motore limita la
relazione all'intervallo da −200 a 200.

Il validator 1966 supera i controlli del manifesto. L'audit riporta
0 FAIL, 1.828 WARN e 2.972 INFO. Le proiezioni di motore dell'audit
restano riferite alla 1.3.0 e le soglie numeriche rimangono prive di
validazione normativa.

**Ripristino operativo.** Il backup `task09b-official-1.3.0` nell'archivio
locale `ProjectAliceInstallations` contiene il manifesto d'installazione,
le 438 impronte del payload ufficiale e la copia delle cache 183. Conservare
i salvataggi nel formato originale. A motori chiusi, per tornare alla
configurazione precedente disattivare il collegamento Dumcem, mettere da
parte le due cache 193, ripristinare i cinque eseguibili ufficiali e le
cache 183 dal backup e verificarne le impronte. Il deployer gestisce
l'eventuale rollback delle due transazioni TGC nella radice dedicata.
[Procedura di rollback TGC](deployment/local_deployment.md#rollback-and-interrupted-publication)

**Interferenze dei workaround.** Le verifiche di sorgente hanno incluso
`test_task34_naval`, `test_task35_sub_unit` e `test_alice_profile`.
Sono passati 15 casi navali e 11 casi dei profili Alice.

| Area | Alice ufficiale 1.3.0 | Interferenza e condizione di riesame per Dumcem | TGC upstream |
| --- | --- | --- | --- |
| `limit_per_port` | Il parser scarta il campo. | Il checkpoint applica i valori esistenti a costruzioni e coda. Nessuna mitigazione TGC diretta rilevata. Conservare le definizioni delle classi e il significato nativo dei limiti. | Correzione del motore già in #2363. |
| NAVAL_AI | La classe preferita può lasciare la coda vuota. | Nessun workaround TGC dedicato alla selezione. Il checkpoint seleziona un'alternativa costruibile. La composizione delle flotte resta una questione distinta. | Correzione del motore già in #2367. |
| FACTORY_STATE | L'overlay evita il vero incondizionato del predicato generico. | Conservare il predicato a 35 tipi negli otto controlli per 10150 e 200049. Conta fabbriche completate anche chiuse e filtra per titolare. Il generico ripristinato considera anche i cantieri. Sostituirlo allargherebbe il requisito approvato. Le prestazioni complessive e le ragioni storiche della disattivazione restano aperte. | Valutare una patch solo se il progetto originale adotta il medesimo requisito e una composizione Alice equivalente. |
| [SUB_*](#workaround-navali) | Alla qualifica del Task 09, le guardie proteggevano nove percorsi con 166 effetti navali per profilo. | I Task 10B e [10C](#sub-unit-task-10c) ripristinano tutti i percorsi con i controlli di solvibilità, destinatario e contratto. | Le guardie storiche sono nella #445. Il contratto Beiyang è un candidato separato. |
| BATTLE_EVENT | La catena 44840–44844 manca di dispatch. | Dumcem ripristina il dispatch. TGC usa il solo gancio originale con guardia di unicità. Il Task 12 accetta le condizioni di cattura e le risposte pendenti attuali. | La #2366 riguarda il dispatch del motore. La guardia TGC è indipendente. |
| OPTIONS_AID e OPTIONS_CANAL | L'overlay preserva le opzioni oltre le otto supportate. | Il checkpoint eredita il limite 12 da #2251. Le 10/11 scelte originali rientrano nel parser, mentre l'overlay conserva ancora la paginazione. I carrier sostituiscono il file e non duplicano gli eventi. Riesaminare la sola paginazione per capacità, mantenendo correzioni comuni del Chunnel e verificando scadenze, pesi IA, destinatari e timer. | Conservare la mitigazione per i target che ne hanno bisogno. Valutare un contributo se upstream adotta gli stessi profili. |

<a id="scenario_checksum"></a>

**SCENARIO_CHECKSUM · Rinviato · fuori dal programma corrente di
compatibilità TGC–Alice.** La copertura del digest lascia fuori
campi handwritten non locali. Di conseguenza, due scenari che
differiscono solo in uno di questi campi potrebbero presentare lo
stesso digest all'handshake multiplayer. Le conseguenze effettive
in una sessione multiplayer restano senza riscontro runtime. Le
evidenze su checksum, cache, layout e versioni restano registrate.
L'eventuale inclusione automatica dei campi handwritten non locali,
la distinzione dai campi locali e la stabilità del digest fra
piattaforme ricadono in un eventuale mandato separato. Il contributo
e le ulteriori indagini sono rinviati.

**Validità dei formati dopo #2362.** Il confronto dal checkpoint
`ed7941d2` a `a3006d9e` lascia lo scenario a 184 e il save a 45.
La PR sostituisce il campo salvato `canal_or_blockade_province` con
la relazione `blocking_prov`, aggiunge `days_low_supply` alle navi
e rimpiazza il contatore fuori portata delle flotte con
`outside_naval_range_since` di tipo data. Il formato DataContainer
identifica i campi per record. Nei record correnti il riferimento
`blocking_prov` figura sia nello scenario sia nel save e la lettura
ricostruisce l'indice inverso. L'uguaglianza dei numeri di versione
non basta a garantire il recupero dei valori precedenti. L'esito
dei caricamenti incrociati e l'eventuale correzione generale restano
da verificare. I rami allineati [#2365](https://github.com/schombert/Project-Alice/pull/2365)
(`730383d1`) e [#2366](https://github.com/schombert/Project-Alice/pull/2366)
(`f3122382`) dichiarano rispettivamente scenario/save 187/46 e 191/45.
[Schema](https://github.com/schombert/Project-Alice/compare/ed7941d2...a3006d9e)
· [Versioni upstream](https://github.com/schombert/Project-Alice/blob/a3006d9e8d229dc52877a5dd76a6cfab230a745d/src/gamestate/serialization.hpp#L193-L205)

**Cache e checksum.** Una modifica alla semantica del CSV richiederebbe
scenari rigenerati anche a layout invariato. Il digest BLAKE2b copre
la sezione scenario DataContainer, compreso `blocking_prov`, e parte
dopo il blocco scritto a mano, che include la tabella degli ID canale.
Il caricamento ordinario verifica la versione del save e il checksum
dello scenario associato. Questo controllo è distinto dall'ammissione
di una cache con la stessa versione scenario. [Confine del digest](https://github.com/schombert/Project-Alice/blob/a3006d9e8d229dc52877a5dd76a6cfab230a745d/src/gamestate/serialization.cpp#L797-L808)
· [Scrittura del digest](https://github.com/schombert/Project-Alice/blob/a3006d9e8d229dc52877a5dd76a6cfab230a745d/src/gamestate/serialization.cpp#L1094-L1110)
· [Lettura del save](https://github.com/schombert/Project-Alice/blob/a3006d9e8d229dc52877a5dd76a6cfab230a745d/src/gamestate/serialization.cpp#L1405-L1436)

Il [checkpoint adottato](#alice-task-09) include il ripiego su classi
costruibili e il tetto per classe. La precedenza grafica completa di
`priority` e gli altri consumatori del campo rimangono da verificare.

## Verifiche runtime

Prima di autorizzare una prova live occorrono una domanda tecnica concreta, l'esito delle verifiche già esaurite su codice, documentazione, sorgenti dei motori e test deterministici, il motivo per cui solo il motore può rispondere, la decisione tecnica che dipende dall'esito e l'esperimento minimo sufficiente. Completezza, prudenza, copertura sistematica e conferma generica sono motivi insufficienti. Se manca una condizione, la prova resta sospesa e si registra il limite dell'evidenza. Motori e profili si scelgono in funzione della domanda. Restano obbligatori i controlli statici, la validazione di scenario, i validator, gli audit e le regressioni deterministiche applicabili secondo [AGENTS.md](../AGENTS.md). Il criterio si applica anche alle prove live citate nelle ricette storiche del registro upstream e degli altri documenti di riferimento. La compatibilità dei vecchi salvataggi resta best effort. [Criterio operativo e casi](deployment/runtime_lab_matrix.md#criterio-di-necessità-delle-prove-live)

Il checkpoint documentato dalle ricevute Steam è `608d1867d`, profilo
`core+1966`. I resoconti del medesimo checkpoint attestano la verifica
strutturale delle due installazioni Loader. L’[evidenza storica](upstream_reconciliation.md#evidenza-runtime-e-di-recupero)
copre altri assetti e rimane datata. Le differenze da recepire e le candidature
si seguono nel [registro upstream](upstream_delta_register.md).

Il Task 10 ha verificato pubblicazione e rollback del payload `core+1966`
su una radice sintetica con stato dedicato. L'avvio isolato è stato qualificato dai task successivi.
[Riscontro infrastrutturale](deployment/runtime_lab.md#riscontro-del-task-10) · [Matrice delle prove](deployment/runtime_lab_matrix.md)

Il Task 11 ha archiviato le evidenze del Task 10 con verifica SHA-256 e
collaudato la ricostruzione locale della fixture sintetica. Al Task 11 Windows Sandbox era disabilitata sull'host esaminato. Le qualifiche successive sono registrate sotto.
[Archivio, comandi e stato](deployment/runtime_lab_operations.md#riscontro-del-task-11)

| ID | Evidenza disponibile e condizione di riesame |
| --- | --- |
| DEPLOY_STEAM | Task 14 chiuso per `core` e `core+1966` a `3c3be0d63` su Victoria II 3.04 x86. Avvio in finestra, avanzamento, salvataggio e riapertura in un nuovo processo osservati in due guest offline separati con vGPU effettivamente disattivata e rendering WARP. Fixture, diagnosi e ricetta sono nell'archivio del laboratorio. [Riscontro](deployment/runtime_lab_operations.md#task-14--victoria-ii-304-x86) |
| DEPLOY_LOADER | Task 15 chiuso per entrambi i profili Loader 3.0.0 a `3c3be0d63`. In finestra e con WARP sono verificati i due plugin, avanzamento, salvataggio, riapertura e isolamento di CB e cache. Fixture distinte al 3 gennaio 1836 con checksum `AKGB` e `FNKX`. Riesaminare il crash storico a schermo intero se ricorre in finestra o se lo schermo intero diventa un requisito. Restano aperte le questioni funzionali Loader indicate nella matrice. Le prove live sono sospese. [Risultati e ricetta](deployment/runtime_lab_operations.md#task-15--qualifica-dei-profili-grand-loader) |
| Bitdefender (Task 15) | **Procedura mitigata, attribuzione aperta.** Il log conferma il rifiuto di `CreateProcess` per il primo tentativo e il successivo recupero nel guest con un comando distinto. La notifica Bitdefender è riportata dal Task 15. Restano da recuperare l'evento del prodotto e la correlazione con il processo per attribuire il rifiuto o verificare un falso positivo. Il generatore versionato di `userdir.txt` elimina la necessità del recupero dinamico per il CRLF. [Cronologia e condizione di riesame](deployment/runtime_lab_operations.md#diagnosi-e-avviso-bitdefender) |
| SANDBOX_CONSOLE_DISCONNECT | **Aperta, non bloccante.** Il dialogo di riconnessione dopo alcune sessioni è attestato dalla segnalazione dell'utente. Nell'archivio locale dei Task 13–16, gli 11 `sandbox-after-stop.json` contengono un array vuoto e i corrispondenti controlli host hanno dato esito positivo. Dieci export ordinari sono verificati. La sessione 3.04 del Task 16 ha un arresto intenzionale documentato e un export parziale separato. Il Task 14 documenta anche una perdita della sola console durante un'esecuzione in cui il guest è rimasto attivo. Manca una correlazione fra il dialogo di fine sessione e lo stato di client e guest. Le ricette locali di chiusura dei Task 14 e 15 possono scambiare una risposta senza array per una lista vuota. Tutti gli undici output conservati contengono l'array. La [procedura di chiusura](deployment/runtime_lab_operations.md#verifica-della-chiusura-da-cli) ora esplicita il controllo e preserva i passaggi di export. Riesaminare se si recuperano ora UTC del dialogo, ID del guest, esito e ora di `stop`, lista e log client/guest della stessa sessione. |
| DEPLOY_ALICE | Task 13 ha verificato la riapertura in partita di salvataggi sintetici in entrambe le composizioni di Alice 1.3.0 a `3c3be0d63`. Il primo ingresso Timeline si è bloccato e il secondo è riuscito. La causa del blocco e il guasto intermittente JIT Windows restano aperti. [Riscontro](deployment/runtime_lab_operations.md#riscontro-del-task-13) |
| EVENT_REF, EVENT_MILITARY | Task 13 ha confermato l'assenza della firma di `4102182` e la permanenza di tutte le 16 firme del ramo inattivo in entrambe le composizioni. La disponibilità da console e la riapertura di salvataggi storici con eventi già pendenti restano da verificare se diventano requisiti. Le verifiche dei percorsi attivi sono nelle schede USS_VICTORY_SCOPE e MILITARY_HIRE_PAYMENT. [Confronto](event_orphan_review.md#confronto-diagnostico-alice-130) |
| EVENT_ORPHAN, BATTLE_EVENT | Al Task 13 risultavano 45 firme EVENT_ORPHAN e le due firme di 44840. La correzione successiva di Indus ha evidenza statica. Dumcem include il dispatch. La [cattura di Santa Anna](#battle_event--catena-della-cattura-di-santa-anna) è chiusa con il contratto accettato e l'evidenza del Task 11. [Condizioni di riesame dei casi rimanenti](event_orphan_review.md#condizioni-per-un-eventuale-riesame-runtime) |
| Yinxu | Task 16, riesame statico concluso. Alice 1.3.0 core conferma A e persistenza. Per B è verificata la sola richiesta pendente QNG con FROM RUS. In 3.04 core sono stati completati deployment e avvio. La campagna si è fermata per decisione progettuale prima della prova in partita. Nessun’altra prova live è necessaria o autorizzata. [Esito e fixture](event_orphan_review.md#yinxu--esito-del-task-16) |
| TEMPERANCE | Gli ID 180–191 preservano i riferimenti. Il comportamento delle code storiche resta non osservato. Usare fixture già disponibili per analisi deterministica se sorge un requisito concreto di compatibilità. |
| SONDERBUND | `bf55d38a2` preserva le risposte registrate in aggiunta alla guardia per destinatario. Alice 1.3.0 scrive il flag prima di accodare e ricontrolla il trigger al dispatch. Il singolo popup pendente non è interrogabile dal percorso esaminato. Un popup anteriore alle guardie può ricomparire. Il caso è accettato senza migrazione. La parità in partita resta non osservata. [Dispatch Alice](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/scripting/events.cpp#L200-L262) |
| PR #429 e #433 | Riesaminare staticamente la guardia finlandese durante SWE → SCA e le grafie storiche del flag messicano. Copertura in partita e sui salvataggi storici non osservata. [Evidenza statica](upstream_reconciliation.md#riconciliazione-selettiva-428442) |
| PETROGRAD | Riesame statico o deterministico di ingressi, rinomine, beneficiari e guardie per regione divisa, vassallaggio e flag storico. La persistenza in partita resta non osservata. [Matrice](upstream_delta_register.md#petrograd--decisioni-e-rinomine-della-provincia-994) |
| DEPLOY_BILLING | Il modello delle due campagne migratorie applica 0, −0,2 o −0,4 per ricorrenza secondo i modificatori nazionali attivi. Direct Immigration aggiunge −0,02 per provincia con selettore e −0,01 per provincia con immigratore. La ricostruzione mensile della guardia trova gli altri servizi rimasti attivi. Il movimento può restare zero senza destinazioni o POP idonei, anche quando l'addebito è dovuto. Restano da verificare il gettito effettivo 3.04 e la corrispondenza con il costo descritto. |
| LOADER_TREATY | Il caso ottomano 22/23 registra `SE_TREATY_TERM_INVALID` dopo la validazione iniziale. Il codice circoscrive la causa alla rivalidazione contestuale della clausola. Gli artefatti conservati non identificano la clausola né l'addebito. Il costo finale dell'obiettivo `acquire_province` resta aperto. |
| GOLD RUSH | Analisi di dispatch, refutazione, flag, storico e pacchetto provinciale per MEX, USA, CAL e proprietari terzi. Lo scope al cambio di proprietario di 104 tra dispatch e scelta su 3.04 resta da chiarire. I vecchi salvataggi compatibili sono fixture facoltative. [Evidenza statica](upstream_delta_register.md#gold-rush--california-e-flag-persistenti) |
| LOADER_PEACE | Il modello di sei transizioni mostra che 96094 può chiudere prima della firma umana. La seconda guerra rinvia solo la chiusura generale. La deduplicazione finisce con l'apertura dell'editor. Resta condizionale la scelta tardiva di 96021 già consegnato. La firma richiederebbe un segnale del Loader per governare 96094. |
| LOADER_ECONOMY | Modello del netto positivo, somma dei due strati di modificatori e cambio nel 1990 verificati sui sorgenti 3.0.0. La soglia è fuori dall'orizzonte Timeline. Mancano osservazioni abbinate dei pagamenti effettivi e degli addebiti di 53. |
| [USER_DATA](#user_data--divergenza-dimpronta-paradox) | **Aperta.** Divergenza di metadati verificata nel Task 66 del 12 novembre 2026 UTC. I dati disponibili circoscrivono l'intervallo e la directory. Il singolo elemento cambiato e il processo responsabile restano indeterminati. |
| PERFORMANCE / JIT Alice | I log qualificano l'inizializzazione del Performance Patch. Il confronto ha senso al prossimo quesito prestazionale specifico. L'archivio storico identifica la rilocazione COFF di LLVM 18.1.8, comune alle tre varianti Windows. Mancano indirizzi e simbolo della rilocazione fallita al momento dell'arresto. La Timeline non è necessaria a produrla. [Traccia completa del checkpoint JIT](https://github.com/Dumcem/The-Grand-Combo/commit/ed3e2ad179e7c844e28d279a732c7b01cee6ae29) |

Per le composizioni Loader valgono i [contratti dei consumatori](deployment/script_extender_profile.md#contratti-dei-consumatori).
I [riscontri di progettazione e il piano storico](https://github.com/Dumcem/The-Grand-Combo/blob/11bab1312d7c3351b0abe5e3020596b26527c97a/docs/deployment/script_extender_task57.md#sessione-finale-unica)
conservano i casi di prova dettagliati. La copertura funzionale resta parziale. Un eventuale esperimento richiede il criterio di necessità e le condizioni di osservabilità e isolamento pertinenti.

**JIT Alice · problema strutturale rinviato.** La ricerca pubblica e il `main` esaminato non hanno confermato una correzione Windows per `ADDR32NB`. ORC usa ancora il collegamento predefinito. LLVM documenta il controllo dell'intervallo relativo a ImageBase e un caso con firma analoga. Riaprire con simbolo, oggetto, sezioni, indirizzi e impronte del binario e di LLVM. Il cambio di LLVM in CI Ubuntu non qualifica Windows. [ORC](https://github.com/schombert/Project-Alice/blob/ed7941d246198687d44ac07d4770eedfd2daecdf/src/scripting/fif.hpp#L5185-L5215) · [Controllo COFF](https://github.com/llvm/llvm-project/blob/llvmorg-18.1.8/llvm/lib/ExecutionEngine/RuntimeDyld/Targets/RuntimeDyldCOFFX86_64.h#L101-L111) · [Caso LLVM](https://github.com/llvm/llvm-project/issues/65641)

### USER_DATA — Divergenza d'impronta Paradox

Nel Task 66, la verifica prima/dopo di `Documents/Paradox Interactive`
(`paradox_user`) ha segnalato la sola differenza fra i cinque ambiti
protetti. `audit-local.py` calcolava SHA-256 sui record
`lstat` di percorsi relativi, dimensioni, `mtime_ns` e attributi Windows
di file e directory in ordine deterministico, comprese le directory vuote.
Includeva i reparse point senza attraversarli. `protected-before.json`
conservava soltanto il conteggio e l'impronta aggregata per radice.

| Rilevazione | Record | SHA-256 dei metadati |
| --- | ---: | --- |
| Prima | 2.279 | `a2c4525428c142df9e70f1d0742ea232088db5ebe02e2c3ecb4c0df55bd11e26` |
| Dopo, confermata da due letture | 2.279 | `91c905755feed2d353314e4a26c475ada1354b97f2f4c07398e81402d426b1e1` |

La discrepanza è stata rilevata alle 22:42 UTC. Il controllo e il comando
di verifica e rollback delle copie sono partiti in parallelo. L'ordine
rispetto all'inizio del rollback resta indeterminato. I deployment di
prova, i rollback e i percorsi `userdir.txt` puntavano a radici dedicate
temporanee. Le due letture successive contavano 2.262 file e 17 directory
senza `mtime` recenti secondo la soglia usata (22:12:34 UTC). Il `FileSystemWatcher`
copriva nomi, ultima scrittura e dimensioni durante singoli avvii. Restano
fuori dalla sua copertura i cambi di soli attributi, gli intervalli tra gli
avvii e l'identità del processo autore. L'impronta non comprendeva il
contenuto dei file. Il report entrò nel Project Hub alla revisione 14 del
13 novembre e nel registro a `332c7a30e`.

Nei successivi Task 10–16 del laboratorio, tutte le 20 coppie di inventari
host archiviate e comparabili sono identiche all'interno della propria
coppia. Nei due profili Loader del Task 15 sono state ricalcolate le
impronte dichiarate nelle ricevute dei 105 ambiti host di ciascun profilo.
`victoria-documents` contiene 2.262 file invariati per profilo. Questi
inventari di percorsi e contenuti appartengono a prove successive e usano
un metodo diverso da quello del Task 66.

Fonti locali nel log di esecuzione «Allinea Victoria II con Loader», turno
Task 66 (`01a1d1cc-a9de-7022-8f43-7007649a4c63`). Il comando `exec-4e935458`
definisce la misura, `exec-af0d69bb` registra la divergenza e i risultati
`exec-37d60076`, `exec-52ea3d6e` e `exec-5be4cfe8` riportano le impronte.
Per il Task 15, usare `host-before.json`, `host-after.json` e i rispettivi
riepiloghi in `sessions/t15-loader-core-01` e `sessions/t15-loader-1966-01`
dell'archivio del laboratorio.

Riesaminare se si recupera un inventario iniziale per singolo percorso con
la stessa radice e lo stesso metodo, oppure una traccia di scrittura
correlabile all'intervallo con percorso, operazione e processo. Una nuova
impronta della cartella personale non ricostruirebbe lo stato del Task 66.

## Manutenzione e chiusura

La ricognizione tecnica del 29 novembre 2026 confronta Alice 1.3.0 con `main` a `ed7941d246198687d44ac07d4770eedfd2daecdf`. Le schede distinguono correzioni integrate, interventi in corso, candidati al motore, problemi strutturali e divergenze intenzionali. Il confronto storico è evidenza statica da ricontrollare prima di una proposta o di una nuova adozione. [Revisione Alice](https://github.com/schombert/Project-Alice/commit/ed7941d246198687d44ac07d4770eedfd2daecdf) · [Policy](../AGENTS.md#project-alice-compatibility-policy)

1. Cercare la causa prima di assegnare un ID. Accorpare le occorrenze e i sintomi della stessa causa, mantenendo gli ID esistenti e i riferimenti agli eventuali gruppi storici. Conservare nei documenti tecnici la dimostrazione estesa, con un collegamento dal registro.
2. Registrare l’osservazione, la composizione, il motore, le fonti, il grado di evidenza e la condizione di riesame. Indicare il workstream e l’attività concreta impedita quando cambia il blocco. Rivedere la priorità nel workstream alla luce di impatto, evidenza, portata, compatibilità e rischio.
3. Una release stabile di Alice, una modifica del parser o del consumatore o il ritorno al workstream può avviare un riesame. Le versioni in sviluppo possono fornire evidenza. L'adozione di un nuovo checkpoint o la modifica dei target supportati richiede una decisione esplicita secondo [AGENTS.md](../AGENTS.md#project-alice-compatibility-policy).
4. Per ritirare o adattare un workaround, verificare la nuova implementazione, confrontarla con il comportamento protetto e rieseguire le regressioni sui runtime pertinenti. Conservare la mitigazione quando serve a un target del fork e riesaminare separatamente i requisiti di TGC upstream. Registrare la decisione e il commit dell’intervento controllato.
5. Chiudere una voce con la prova della risoluzione o la decisione motivata, il perimetro verificato e i riferimenti pertinenti. La mitigazione mantiene la voce aperta al riesame. Un candidato upstream conserva la propria evidenza nel fork e segue la politica di [AGENTS.md](../AGENTS.md).
