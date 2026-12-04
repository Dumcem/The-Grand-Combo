# Registro della re-baseline

La re-baseline di contenuti, strumenti di verifica e bilanciamento 1836–1966 è attiva. Le priorità sono relative al singolo ambito. Si interviene subito se il problema compromette la baseline, il lavoro in corso o una verifica indispensabile. Per rischi e verifiche si applicano le [istruzioni operative](../AGENTS.md). Le [differenze e candidature TGC](upstream_delta_register.md) e i [contributi al motore Alice](https://github.com/Dumcem/Project-Alice/blob/tgc/docs/tgc_fork_maintenance.md#upstream-contributions-and-follow-up) hanno registri propri.

## Priorità e condizioni di ripresa

| Priorità | Lavoro e condizione di ripresa |
| --- | --- |
| P1 nell'ambito storia e ordini di battaglia | Riprodurre il censimento di [OOB_NO_POP](#oob_no_pop--reggimenti-privi-di-pop-soldato) e [OOB_OWNER](#oob_owner--provincia-dorigine-sotto-altro-proprietario) sul checkpoint adottato. Confrontare reparti, reclutamento e proprietà prima di cambiare POP, storia o capacità. |
| P2 · Diagnostica Timeline e altri avvisi Alice | Raggruppare le 34 firme Timeline di tecnologie e invenzioni e classificare gli avvisi per impatto. Partire dalle ricevute di [generazione e caricamento](deployment/runtime_lab_matrix.md#qualifiche-completate). Applicare le regressioni ordinarie e i controlli 1966 pertinenti quando si interviene sulle sorgenti, poi accorpare uno scenario se resta un rischio concreto. |
| P2 · Contenuti e bilanciamento | Riprendere per meccanica, dagli ingressi storici ed eventi fino a edifici, economia, localizzazione e GUI/GFX. Per [BALANCE](#balance--bilanciamento-18361966), selezionare una famiglia, stabilire ruoli e finestre misurabili, ricontrollare modello e consumatori prima della taratura. |
| P3 · Overlay e laboratorio Alice | [Country Aid](#options_aid--opzioni-di-country-aid-oltre-il-limite) e [Chunnel](#options_canal--opzioni-di-finanziamento-del-chunnel) hanno regressioni distinte. Accorpare [l'allineamento della ricetta](#runtime_lab_alice) al prossimo checkpoint di scenario pertinente. |
| P3 · Contributi | Seguire le PR e le [candidature residue](upstream_delta_register.md#contributi-presentati-e-candidature-residue) nel lavoro ordinario. Privilegiare correzioni minime con contratto condiviso. |
| Condizionali | [CRASH_1949](#crash_1949--arresto-di-campagna) richiede una fixture identificabile e un nuovo mandato esplicito. [SCENARIO_CHECKSUM](#scenario_checksum) richiede una decisione concreta di compatibilità o multiplayer. |

**Lettura delle schede.** P1 indica la prima occasione nell'ambito pertinente, P2 il ritorno ordinario nell'ambito, P3 una verifica opportunistica. Gravità alta indica perdita sostanziale di contenuto o condizioni importanti, media un effetto funzionale circoscritto, bassa un impatto limitato o diagnostico. Le schede prive di uno stato esplicito sono aperte per verifica. Il blocco è No salvo indicazione esplicita. «Sorgenti», «dati» e «runtime» distinguono analisi del motore, verifica statica delle composizioni e osservazione riproducibile del comportamento descritto. «Entrambe» indica Core e Core + Timeline. Per i file condivisi indica copertura dei dati. Le lettere A–F rinviano alle classi del catalogo storico e non assegnano una priorità autonoma.

## Provenienza della diagnostica Alice

Il triage di Alice ufficiale 1.3.0 riguarda la generazione e il caricamento iniziale del 1836 con Core + Timeline a [`8ccb9326d`](https://github.com/Dumcem/The-Grand-Combo/commit/8ccb9326db0bbeef603b17405a9bf84e6e2abe7b). Registra 197 errori non fatali e 314 avvisi in 31 gruppi. Le righe di log citate nelle schede sono fisiche, con intestazioni incluse, e riferite a `task36-checkpoint/new-scenario-errors.txt`, SHA-256 `be28104b020207a61e2749cb9038d7e7847020089a0bf1051ff9d6e7b4cc9a9d`. Il catalogo `task37-triage/occorrenze.csv`, SHA-256 `4c61810f8242100f00cd87a635b1f6730a97584d437ec514d0114d8e7c851be5`, conserva firma, argomento, file effettivo e riga. Confrontare per firma, file, ID o scope. Il numero di riga e il livello del messaggio possono cambiare anche a comportamento invariato.

Il [riferimento storico TGC](https://github.com/Dumcem/The-Grand-Combo/blob/b6184ce94ba5b6564ea498709eadf44d404773ee/docs/rebaseline_backlog.md) conserva catalogazione A–F, analisi estese dei casi, indirizzi del binario 3.04 e prove intermedie. La [matrice del laboratorio](deployment/runtime_lab_matrix.md) identifica le fixture e le qualifiche utilizzabili. Le schede distinguono la diagnostica storica dall'evidenza relativa ai target adottati.

## Ordini di battaglia e storia

Il checkpoint Dumcem carica gli OOB anche dalle direttive delle storie nazionali e cerca un POP alternativo nel paese dell'armata anche con `home` di altro proprietario. Rimuove prima della serializzazione i reggimenti ancora privi di sorgente. I 135 casi storici di Alice 1.3.0 sono 57 OOB_NO_POP e 78 OOB_OWNER. OOB_SEARCH include i 57 tentativi falliti di OOB_NO_POP. Il calo di severità da errore ad avviso nel checkpoint adottato va verificato sugli effettivi. [Fallback adottato](https://github.com/Dumcem/Project-Alice/blob/f126b642cff401e229765c1f29486eaa3ba0e616/src/parsing/parsers_declarations.cpp) · [Caricamento e rimozione](https://github.com/Dumcem/Project-Alice/blob/f126b642cff401e229765c1f29486eaa3ba0e616/src/gamestate/system_state.cpp)

### OOB_NO_POP — Reggimenti privi di POP soldato

**A · Alta · P1 · Sorgenti · Misto · Entrambe.** Su Alice 1.3.0 erano esclusi 57 reggimenti senza sorgente. Sul checkpoint adottato va confermato il totale effettivo, partendo dalle stesse firme e dai casi LAN, MNC e BIK. I 57 warning corrispondenti sono in OOB_SEARCH e rappresentano gli stessi reggimenti.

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

**Riuso delle evidenze.** Il catalogo in [Provenienza](#provenienza-della-diagnostica-alice) risolve ciascun caso per file OOB e riga di `home`. In `task45-checkpoint/new-scenario-errors.txt` a `cebfc8c9` coincidono le firme dei 57 errori OOB_NO_POP, dei 78 avvisi OOB_OWNER e dei 140 avvisi OOB_SEARCH.

**Traccia.** 57 errori e 0 warning. Log 145–201. [Ordini di battaglia](../TGC/history/units), 39 file · [AGC_oob.txt](../TGC/history/units/AGC_oob.txt#L7) · [Alice · parsers_declarations.cpp](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/parsing/parsers_declarations.cpp#L2484-L2513) · [Alice · system_state.cpp](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/gamestate/system_state.cpp#L3510-L3517)

### OOB_OWNER — Provincia d’origine sotto altro proprietario

**A · Alta · P1 · Sorgenti · Misto · Entrambe.** Su Alice 1.3.0 erano esclusi 78 reggimenti distinti da OOB_NO_POP. Il fallback è adottato. Resta aperto il censimento di recuperi e spiazzamenti.

Ordini di battaglia e confini. Riesaminare quando si possono verificare proprietà, data e intenti dello schieramento. Il ripristino richiede di preservare il ruolo storico.

**Alice dopo 1.3.0.** Il commit `9e662b23b8e17d016d7f0c3f48df436a8ddf5dca`, integrato con #2241, aggiunge la ricerca nelle province possedute dal paese dell’armata quando il proprietario di `home` è diverso, anche se la provincia è senza proprietario. Il warning di proprietà rimane. Lo stesso ramo è presente nel `main` esaminato a `42adaf79c0115e261a87fa5f08e2dff28ad24bc4`. La scheda resta aperta per i casi residui. [Release 1.3.0](https://github.com/schombert/Project-Alice/releases/tag/v1.3.0) · [Commit Alice](https://github.com/schombert/Project-Alice/commit/9e662b23b8e17d016d7f0c3f48df436a8ddf5dca) · [PR #2241](https://github.com/schombert/Project-Alice/pull/2241/files) · [Ramo in main](https://github.com/schombert/Project-Alice/blob/42adaf79c0115e261a87fa5f08e2dff28ad24bc4/src/parsing/parsers_declarations.cpp#L2581-L2639)

**Simulazione statica al 1° gennaio 1836.** Dei 78 casi storici, **64 recuperati e 14 ancora esclusi**. Gaza e Kazakhstan rappresentano i due casi senza capacità nazionale idonea. Negli altri dodici casi i posti sono già occupati. Nessuno dei sette OOB_NO_POP storici nei paesi sovrapposti viene recuperato. Tre reparti già conservati perdono la sorgente a Kokand, per un **guadagno netto di +61** e **284 → 345** reggimenti conservati nei 38 paesi esaminati. Il totale riguarda la simulazione del fallback nel campione. Il censimento dei reparti conservati e della sorgente associata nel checkpoint adottato resta da fare. [Archivio dei Task 36, 37 e 45](#oob_no_pop--reggimenti-privi-di-pop-soldato) · [POP del 1836](../TGC/history/pops/1836.1.1) · [Storie provinciali](../TGC/history/provinces) · [Ricerca OOB](https://github.com/schombert/Project-Alice/blob/42adaf79c0115e261a87fa5f08e2dff28ad24bc4/src/military/military_templates.hpp#L302-L316) · [Capacità per POP](https://github.com/schombert/Project-Alice/blob/42adaf79c0115e261a87fa5f08e2dff28ad24bc4/src/military/military.cpp#L1373-L1384)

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

**Chiusa staticamente · Dati · Sei profili.** I sei irregolari del vecchio OOB condiviso vengono assegnati per `home`: tre a BER (1295), due a MAI (1294), uno a RPP (1292). Le tre armate hanno la propria capitale e la propria direttiva OOB. SUR resta senza OOB iniziale. Il cambio vale all'inizializzazione. Le fixture 3.04 del 3 gennaio a `3c3be0d63` documentano il difetto precedente. Un nuovo avvio è utile solo se ricompare un disallineamento fra storia, OOB e composizione. [Regressione di deployment](../tools/deploy/tests/test_alice_profile.py) · [Origine upstream](https://github.com/The-Grand-Combination/The-Grand-Combo/commit/2e4009812cd6c6d5322ce2fb6766d1688c446da5)

### OOB_SEARCH — Ricerca in un’altra provincia

**D · Media · P2 · Sorgenti · Motore · Entrambe.** Nella diagnostica 1.3.0, 140 avvisi precedono la ricerca. In 83 casi Alice associa un POP altrove e in 57 ricade in OOB_NO_POP. Il cambio di sorgente può incidere sui rinforzi.

**Confronto dei log e dei salvataggi.** I 57 fallimenti dei 140 tentativi storici sono già rappresentati in OOB_NO_POP. Dopo la 1.3.0, `9e662b2` emette OOB_SEARCH soltanto dopo un’assegnazione alternativa riuscita nel ramo con `home` posseduta. In 3.04, `2. Taxiarchia Pezikou` (log 362, `home = 836`) compare nei quattro salvataggi sintetici del 3 gennaio con il POP soldato 11530, di dimensione 2.100, nella provincia greca 834. La ricerca di una provincia alternativa è quindi osservabile anche in 3.04. Le priorità dei due motori e gli altri casi restano distinti. [Diff Alice](https://github.com/schombert/Project-Alice/commit/9e662b23b8e17d016d7f0c3f48df436a8ddf5dca) · [Provenienza delle fixture](#oob_no_pop--reggimenti-privi-di-pop-soldato)

**Traccia.** 0 errori e 140 warning. Log 297–299, 302, 304–305, 307–311, 316–322, 325–328, 330–333, 342–356, 358–366, 368–369, 373–374, 377, 388–393, 399–403, 405, 412, 415–418, 420–429, 432, 437–438, 447–458, 462–463, 467–476, 478, 480–486, 488–508, 510–511. [Ordini di battaglia](../TGC/history/units), 70 file · [AFG_oob.txt](../TGC/history/units/AFG_oob.txt#L74) · [Alice · parsers_declarations.cpp](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/parsing/parsers_declarations.cpp#L2495-L2513) · [Alice · military_templates.hpp](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/military/military_templates.hpp#L58-L74)

### KENESARY_TITLE — Titolo di Kenesary nell’OOB del 1836

**Chiusa staticamente · Bassa · P3 · Dati · Entrambe.** L'OOB del 1836 usa `Kenesary Kasymov`, grafia già presente nella localizzazione. Kenesary fu eletto khan nel 1841. Il cambiamento è nominale e interessa i nuovi scenari o campagne. Nomi già salvati possono persistere. Disponibilità, tratti e schieramento richiedono riscontri storici propri; origine e proprietà sono in [OOB_OWNER](#oob_owner--provincia-dorigine-sotto-altro-proprietario). [OOB Kazakhstan](../TGC/history/units/KAZ_oob.txt#L10) · [Istituto di storia kazako](https://iie.kz/?p=26190) · [Candidatura](upstream_delta_register.md#contributi-presentati-e-candidature-residue)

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

- **992–995 e residuo 969–1015.** L’allineamento ha toccato il quinto campo descrittivo e i commenti, con RGB, coordinate, geometria e chiavi visibili conservati. La sequenza di etichette sfalsate richiede un inventario per ID con particolare attenzione a confini e nomi cambiati.
- **1185 e 1197.** Il confronto cartografico colloca Shu nella regione di 1185 e Yasi a ovest. Le maschere dei due ID sono rimaste uguali nell’aggiornamento delle etichette. Prima di rinominare il file 1185 verificare la precedenza fra la storia vanilla allo stesso percorso e una storia TGC a percorso diverso con `replace_path = "history"` in 3.04. L’eventuale confronto A/B verifica proprietà, controllo, core e life rating. Turkestan e Shymkent restano un caso distinto.
- **1203 e PROV3633.** La geometria riunificata e la storia di Osh giustificano il nome iniziale ripristinato. La chiave Osh di 3633 rimane orfana oltre il limite 3531. Riesaminare in caso di ritorno alla mappa divisa o censimento delle chiavi orfane.
- **2049.** Occorre una carta georeferenziata della baia che collochi foce dell’Incomáti, centro storico e contorni TGC. Se 2049 resta boera ma 2050 ha altro proprietario idoneo, 49516 può sovrascrivere la rinomina Ahoutburg di 6001. Prima di cambiare l’ordine, decidere se deve prevalere la proprietà di 2049.
- **2058.** Mossurize e le dinastie Mwoyo sono compatibili con la regione. Serve un riscontro che colleghi l’etichetta Moyo al poligono o chiarisca l’intento HPM/NEM.
- **2606.** Il poligono e la storia non risolvono il referente di Zhambyl. 32536 rinomina per RUS/SOV senza limite cronologico. Identificare città o regione e stabilire se contano le date sovietiche (1938/1939) o l’insediamento alternativo. Una soglia sull’evento sposterebbe anche i suoi altri effetti.

[Cartografia, riferimenti storici e riscontro sul loader](https://github.com/Dumcem/The-Grand-Combo/blob/b6184ce94ba5b6564ea498709eadf44d404773ee/docs/rebaseline_backlog.md#province_names--denominazioni-provinciali-divergenti-per-lo-stesso-id)

### DEAD_OOB — Ordini di battaglia di tag inattivi

**Chiusa staticamente · Bassa · P3 · Misto · Entrambe.** SRG, SWA e ZOU avevano direttive OOB verso segnaposto senza unità. Rimuovere insieme i riferimenti e i file evita di ricreare l'anomalia, senza alterare la comparsa di ZOU via 6022. Il log 1.3.0 riportava tre avvisi `dead tag`, righe 477, 479, 512. Riesaminare il caricamento solo se cambia il setup o ricompare la firma. [Evento 6022](../TGC/events/SAFFlavor.txt#L1261) · [Candidatura e bookmark](upstream_delta_register.md#contributi-presentati-e-candidature-residue)

### INVALID_HISTORY — Storia paese senza tag definito

**Chiusa staticamente · Bassa · P3 · Dati · Entrambe.** I sei file senza tag per la composizione corrente sono stati rimossi. Dissociare il caso del ramo upstream 1815, che usa quattro dei tag e le loro storie. [Condizione di sincronizzazione](upstream_delta_register.md#invalid_history-e-scenario-1815) · [Storie recuperabili](https://github.com/Dumcem/The-Grand-Combo/tree/e7ef8ca2b3cc91c2c2bfa36af44b82765ebf74c2/TGC/history/countries)

## Eventi, decisioni e mappa

Le due schede sulle opzioni condividono la causa nel parser. Restano distinte perché riguardano catene ed effetti diversi.

### OPTIONS_AID — Opzioni di Country Aid oltre il limite

**Mitigata · Media · P3 · Alice · Entrambe.** L'overlay pagina i cinque menu di importo da dieci opzioni con `100014–100018`. Alice 1.3.0 accettava otto opzioni. Il checkpoint adottato ne gestisce dodici nel parser, nella GUI e nell'IA. Candidata rimozione del carrier dopo un confronto con il file comune nelle due composizioni, verificando importi, ordine, destinatario/`FROM`, pesi, rifiuto, scadenze e opzioni già aperte. Le chiavi delle seconde pagine si rimuovono quando perdono l'ultimo lettore. Verificare a livello scenario se resta un rischio di capienza, localizzazione o caricamento. [CountryAid](../TGC/events/CountryAid.txt#L197) · [Manifest](../tools/deploy/alice_overlay.json) · [PR #2251](https://github.com/schombert/Project-Alice/pull/2251)

### OPTIONS_CANAL — Opzioni di finanziamento del Chunnel

**Mitigata · Media · P3 · Alice · Entrambe.** Le undici scelte comuni di `36996` rientrano nel limite del checkpoint. L'overlay mantiene la seconda pagina `37001` per il precedente limite di otto. Candidata rimozione dopo Country Aid, con regressione propria su tutte le coppie di contributi, costi e pesi, ultima opzione, scelta automatica e code per ciascuna durata. Conservare il finanziamento sulle due sponde, il flag di trattativa, l'autorità di chiusura e il timer `37002`. Rimuovere la chiave di pagina a lettori esauriti, e il CSV comune quando anche Country Aid avrà ritirato la propria chiave. [Script](../TGC/events/Canals%20Construction.txt) · [Contratto del canale](#canal_control--controllo-marittimo-degli-attraversamenti)

### CANAL_CONTROL — Controllo marittimo degli attraversamenti

**Chiusa · Equivalenza funzionale statica · Entrambi i motori.** Gli archi 12–14 collegano province terrestri non contigue. Il Chunnel (12) si apre attraverso lo script. I due Alaska Bridge restano chiusi alla partenza e sono privi di inaugurazione attiva. In 3.04 `canal` conserva `Through` e, dopo l'apertura, consulta il controllore della provincia di controllo. Le province marine interessate hanno controllore nullo nelle fixture. Alice scarta la provincia marina da `Through` del canale e conserva apertura e accesso terrestre. Le flotte ostili da sole non chiudono il Chunnel. Gli stretti ordinari seguono il blocco da flotte. Cambiare il tipo dell'arco cambierebbe anche transito o penalità di combattimento. La relazione `blocking_prov` a partire da #2362 non costituisce di per sé un'autorità equivalente. [Adiacenze](../TGC/map/adjacencies.csv#L486) · [Parser della base adottata](https://github.com/schombert/Project-Alice/blob/a3006d9e8d229dc52877a5dd76a6cfab230a745d/src/parsing/provinces_parsing.cpp#L111-L166) · [Traccia dei due motori e osservazioni logistiche](https://github.com/Dumcem/The-Grand-Combo/blob/b6184ce94ba5b6564ea498709eadf44d404773ee/docs/rebaseline_backlog.md#canal_control--controllo-marittimo-degli-attraversamenti)

**CHUNNEL_NEGOTIATED_COMPLETION · Implementata · Evidenza statica e deterministica.** La trattativa salva i ruoli, pulisce il flag in caso di rifiuto o assenza di controparte e attiva i lavori prima di cancellarlo a finanziamento riuscito. Solo i cinque esiti di durata pertinenti a entrambe le sponde restano nel ramo da un milione di `36999`. Ogni contributo accoda `37002` a Dover (2724). Il timer provinciale funziona anche senza proprietario e sopravvive nei salvataggi compatibili. Alla scadenza, con lavori in corso e arco ancora chiuso, il tunnel si apre e le sponde ricevono `precious_goods`, indipendentemente da chi le possiede. Il prestigio e la notizia spettano al proponente ancora proprietario di una sponda, altrimenti alla controparte idonea. La notizia nazionale consuma un flag, evitando la dipendenza dal contesto differito 3.04. Un cantiere finanziato prima dell'introduzione del timer richiede la revisione precedente per continuare. I popup già aperti possono ancora finanziare una trattativa aperta, ma i ruoli storici possono mancare. La matrice dei costi, delle scadenze e dei proprietari è verificata staticamente. Il transito e l'inaugurazione in campagna restano non osservati. Riesaminare con un guasto riproducibile o una nuova decisione di progetto. [Decisioni](../TGC/decisions/2_Canals.txt#L595) · [Eventi](../TGC/events/Canals%20Construction.txt) · [Regressioni](../tools/deploy/tests/test_alice_profile.py)

### REBEL_PARTY_SUPPORT — Militanza dopo la vittoria teocratica

**Corretto nei dati · Core e Timeline.** Il commit upstream `091a3fc13` introdusse sei effetti post-vittoria con la stessa riduzione di militanza di quattro punti e il filtro `agree_with_ruling_party = yes`. La prima famiglia teocratica del fork in `a2f6cedc9`, i ribelli di Legacy/Test e la famiglia teocratica di CWE consultata non contengono quel filtro. `978d0ed7e` lo introduce nei venti blocchi confessionali con la stessa forma in `demands_enforced_effect → any_pop → limit` delle sei vittorie esistenti. Upstream corregge quelle sei istruzioni a `0.5` in `81f56b379`, soglia già ripristinata nel fork da `e84191e7a`. La collocazione, l'effetto identico e l'assenza di una soglia teocratica distinta motivano l'applicazione della stessa correzione ai venti casi, con tutti gli altri effetti preservati. La base upstream `85f173164` ha solo le sei istruzioni numeriche. [Introduzione upstream](https://github.com/The-Grand-Combination/The-Grand-Combo/commit/091a3fc13) · [Generalizzazione](https://github.com/Dumcem/The-Grand-Combo/commit/978d0ed7e) · [Correzione upstream](https://github.com/The-Grand-Combination/The-Grand-Combo/commit/81f56b379)

**Victoria II Steam 3.04.** Il file originale `poptypes/aristocrats.txt` usa soglie da 0,10 a 1. Nel binario con l'[impronta dei Task 05](event_orphan_review.md#contratto-di-fine-battaglia-in-304), la vtable di `CAgreeWithRulingPartyTrigger` identifica il caricatore `0x008E5AE0` e la valutazione `0x008FF0F0`. La lettura in virgola fissa `0x0098FDD0` passa il testo a una conversione intera in base dieci e, in presenza del punto, legge la frazione. Il percorso di conversione senza cifre per `yes` produce zero. Il confronto a `0x008FF154–0x008FF160` include l'uguaglianza. Questi sono riscontri statici del binario originale. [Mappa pubblica della vtable](https://github.com/maxioten/Victoria2-Reverse-Engineering/blob/main/Engine/data/trigger-vtables.txt)

**Alice Dumcem.** Il parser richiede un float in scope POP e compila il semplice `=` numerico come `>=`. Il valutatore divide il supporto demografico all'ideologia del partito di governo per la dimensione del POP. Gli effetti teocratici impostano l'ideologia di governo reazionaria prima del filtro. Un POP al 50% o sopra riceve `militancy = -4`, uno sotto soglia è escluso. Il vecchio `yes` generava un errore per blocco e lasciava la soglia zero. La 1.3.0 storica ripiegava silenziosamente su zero. [Parser](https://github.com/Dumcem/Project-Alice/blob/f126b642cff401e229765c1f29486eaa3ba0e616/src/parsing/trigger_parsing.hpp#L97-L108) · [Valutatore](https://github.com/Dumcem/Project-Alice/blob/f126b642cff401e229765c1f29486eaa3ba0e616/src/scripting/triggers.cpp#L3743-L3757) · [Diagnostica storica](#alice-task-09)

<a name="task-11--verifica-delle-vittorie-teocratiche-e-della-cattura-di-santa-anna"></a>

### BATTLE_EVENT — Catena della cattura di Santa Anna

**Chiusa · Entrambi i target e entrambe le composizioni.** Il checkpoint adottato ripristina il dispatch del gancio. La guardia TGC rende unica la cattura. Il contesto disponibile e gli esiti delle opzioni pendenti sono approvati. Lo scenario Dumcem e le regressioni verificano registrazione e guardia, fino alla finestra iniziale. Riaprire con una nuova motivazione per restringere il gancio o far scadere le opzioni, oppure con una regressione riproducibile. [Contratto Santa Anna](event_orphan_review.md#santa-anna--contratto-tgc) · [Routing del motore e limiti](https://github.com/Dumcem/Project-Alice/blob/tgc/docs/tgc_fork_maintenance.md#battle-outcome-events)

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

**Chiusa staticamente · Entrambe.** Il fork ripristina la notifica upstream `72739` per ciascuno dei sette destinatari esistenti, con ritardo zero e MEX come mittente. Penalità e altri effetti restano del fork. L'esito del vecchio `if` su 3.04 resta indeterminato e interessa eventuali altri casi analoghi. [Decisione](../TGC/decisions/MEX.txt#L153) · [Regressione](../tools/tests/test_upstream_task49.py)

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

**Aperta per ID · Gravità variabile · P2 · Entrambe.** L'inventario specialistico delle 48 firme conserva ingressi, evidenza e condizioni di riesame per ID, incluso `8501` (QQQ, invocazione e portata del reset), Indus (pesi IA, concorrenza, pagamenti, premi intermedi), Yinxu (ramo B, fixture parziale) e le catene prive di un contratto di ingresso. Le esclusioni intenzionali BRZ `8502/8503` restano nel registro upstream. [Inventario e condizioni](event_orphan_review.md#inventario) · [Eccezioni upstream](upstream_delta_register.md#eccezioni-di-contenuto-e-condizioni-di-riesame)

### EVENT_DEBUG — Eventi di debug fuori dal flusso ordinario

**Registrata · E · Bassa · P3 · Dati · Entrambe.** 14 eventi di test sono a invocazione esplicita. Impatto sul gioco ordinario assente per il perimetro esaminato. Disponibilità da console aperta.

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

**Verifica e upstream.** La regressione deterministica copre le 16 opzioni, gli estremi delle fasce, la proprietà, la soglia di cassa, il cooldown e due scelte pendenti valutate in sequenza. I sei inventari condividono lo stesso file pagante, incluse le composizioni Loader e quelle Alice dedicate. [Candidatura upstream](upstream_delta_register.md#contributi-presentati-e-candidature-residue). [Regressione](../tools/tests/test_military_hire_payment.py)

### PICTURE — Immagine di form_soviet_union assente

**Chiusa staticamente · Bassa · P3 · Entrambe.** Il DDS `form_soviet_union` risolve nei sei profili. Riesaminare in caso di nuova firma o immagine illeggibile dopo deployment verificato. Formato, provenienza e redistribuzione condizionano la candidatura upstream. [Risorsa](../TGC/gfx/pictures/decisions/form_soviet_union.dds) · [Provenienza e candidatura](upstream_delta_register.md#picture--provenienza-e-redistribuzione)

### EMPTY_ALLOW — Condizione allow vuota in Russia

**E · Bassa · P3 · Sorgenti · Motore · Entrambe.** La chiave nulla dà la stessa eleggibilità dell’assenza del blocco in Alice. Il warning del Task 32 è slittato alla riga 1991.

Decisioni. Riesaminare se cambia il consumatore di allow. Stato Registrata.

**Traccia.** 0 errori e 1 warning. Log 210. [RUS.txt](../TGC/decisions/RUS.txt#L1991) · [Alice · parsers_declarations.cpp](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/parsing/parsers_declarations.cpp#L2314-L2319) · [Alice · commands.cpp](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/gamestate/commands.cpp#L2118-L2130)

### FACTORY_STATE — Presenza di fabbriche nello stato

**Mitigata · Media · P2 · Entrambe.** Le rivolte `10150` e `200049` usano l’helper Alice per i 35 tipi negli otto controlli dei due carrier. Conta fabbriche completate anche chiuse, filtrando le province del titolare. Esclude il primo cantiere e le fabbriche altrui nella stessa regione. Il generico ripristinato dal checkpoint conta anche i cantieri. Conservare carrier e trigger finché un predicato equivalente è verificato oppure cambia la decisione sui cantieri. [Trigger](<../tools/deploy/alice_overlay/scripted triggers/tgc_state_has_completed_factory.txt>) · [Regressioni](../tools/deploy/tests/test_alice_profile.py)

I quattro profili Victoria II 3.04 conservano `has_factories = yes`. Il valutatore Steam 3.04 a `0x009013e0` confronta il conteggio della lista dello stato con il booleano. Il cantiere della prima fabbrica entra nella lista prima del completamento. Il distinto `has_building = factory` a `0x008ce600` richiede, nello scope statale, un livello positivo, meno di 11 giorni senza input e assenza di chiusura manuale. In scope solo provinciale legge le strutture provinciali. La differenza sul primo cantiere fra i profili TGC è approvata. Le evidenze TGC restano statiche. [Catalogo dei valutatori 3.04](https://github.com/maxioten/Victoria2-Reverse-Engineering/blob/main/Engine/data/trigger-vtables.txt) · [Struttura delle fabbriche](https://github.com/maxioten/Victoria2-Reverse-Engineering/blob/main/Economy/object-storage.md)

Le prestazioni nel ciclo POP TGC restano da misurare (54 occorrenze, di cui nove nei pesi di destinazione). Restano aperti JIT in campagna e motivazioni storiche ulteriori rispetto alle prestazioni. Riprendere con un costo attribuibile o una nuova evidenza sul consumatore. [Contratto e benchmark del motore](https://github.com/Dumcem/Project-Alice/blob/tgc/docs/tgc_fork_maintenance.md#factory-presence)

### CARRINGTON_SCHEDULING — Annuncio storico del settembre 1859

**Riattivata con verifica statica · entrambi i motori · core e Timeline.** Il progetto ha approvato una sola tempesta intorno al 1º settembre 1859. La vecchia decisione spettava a UTI, priva di province e quindi saltata dalla valutazione IA ordinaria. La ricorrenza giornaliera `53`, avviata da Jan Mayen, esegue il ramo alla prima ricorrenza utile di settembre 1859. Alice numera i mesi da 1, quindi il filtro usa 9 e nega 10. Il binario Steam 3.04 numera da 0, quindi usa 8 e nega 9. Il confronto inclusivo `corrente >= soglia` è verificato per anno e mese in entrambi i motori. Una campagna con la ricorrenza attiva raggiunge la finestra il 1º settembre. Un vecchio salvataggio senza flag ripreso durante settembre può eseguire il ramo al primo aggiornamento utile. Da ottobre la finestra è chiusa. La guardia si imposta anche se non esistono paesi idonei o grandi potenze, evitando recuperi tardivi dopo nuove invenzioni.

**Salvataggi compatibili.** Il flag storico `carrington_event_fired` impedisce di riattivare la tempesta. L'ID `21501` conserva notizia e scelta. Un'istanza vecchia in coda o già aperta può ancora mostrare l'annuncio, ma la sua opzione non riapplica il modificatore. Se la versione storica aveva registrato il flag prima di applicare il modificatore, quel salvataggio conserva l'annuncio senza recupero degli effetti. I modificatori già applicati restano nello stato salvato. Un vecchio salvataggio privo sia del flag sia di una traccia interrogabile di un popup pre-guardia può ancora mostrare una notizia storica aggiuntiva, senza ripetere gli effetti.

**Evidenza.** In 3.04 i confronti `CMonthTrigger` (`0x008BA9DA–0x008BA9DE`) e `CYearTrigger` (`0x008BA425–0x008BA428`) confrontano il valore corrente con il letterale e usano `SETGE`. L'audit delle sei composizioni controlla il carrier Loader, la stessa ricorrenza e le condizioni di calendario. Non sono stati generati scenari né avviati i motori. [Aggiornamento core](../TGC/events/JANFlavor.txt#L2491) · [Aggiornamento Loader](../TGCScriptExtender/events/JANFlavor.txt#L2441) · [Trigger Alice](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/parsing/trigger_parsing.hpp) · [Calendario Alice](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/common_types/date_interface.cpp)

### CARRINGTON_RECIPIENTS — Effetti separati dall'annuncio

**Corretta staticamente · entrambi i motori · core e Timeline.** L'aggiornamento seleziona una provincia del paese che lo esegue. Da quello scope visita i paesi esistenti, applicando `magnetic_interference` per 60 giorni a chi possiede `early_railroad` e `telegraph_coordination`. Solo dopo, una grande potenza esistente estratta a caso riceve la notizia. Può essere priva dei requisiti tecnici. Se non esistono grandi potenze, gli effetti sugli altri paesi si applicano ugualmente. Se nessun paese soddisfa i requisiti, si può ricevere la notizia senza modificatori. In 3.04 `CRandomOwnedEffect` azzera lo scope nazionale del figlio (`0x0088B435–0x0088B457`) e i selettori nazionali escludono solo il paese nello scope in ingresso. Alice usa la variante provinciale dei due selettori. Il proprietario della provincia passa quindi dagli stessi filtri di tutti gli altri. [Selettori Alice](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/parsing/effect_parsing.cpp#L137) · [Notizia](../TGC/events/NaturalDisasters.txt#L42)

### GREAT_WAR_ALLIANCE — Rimosso il filtro obsoleto del 96025

**Chiusa staticamente · Core, Timeline e carrier Loader.** Il filtro di lettura non aveva un produttore e fu rimosso da `96025` preservando gli altri ingressi. Upstream ha una correzione equivalente. La gestione di inviti pendenti o duplicati resta indipendente. Riesaminare con un caso riproducibile o una fixture storica pertinente. [Correzione upstream](https://github.com/The-Grand-Combination/The-Grand-Combo/commit/b96f4838c901c106c525c23aa123100a4b40d9b1)

### LTU_CORE_CLEANUP — Ordine della pulizia SIC e PAP

**Corretta staticamente · core e Timeline · Victoria II 3.04 e Alice 1.3.0.** Nell'opzione C di `10417`, upstream visitava i core SIC di un tag estinto e rimuoveva invece PAP. La correzione ortografica del fork (`0500fc93e`) rimuoveva il core corretto prima di poterlo convertire in un core LTU. Lo stesso ordine affliggeva PAP. Ora ciascun ramo per un tag estinto converte prima i suoi core sulle province possedute dal decisore e rimuove poi i core residui. Le conversioni successive per i tag esistenti conservano posizione e condizioni. Proprietà, diplomazia e core estranei restano fuori dagli effetti.

**Verifica.** Il modello indipendente su 16.384 combinazioni copre due tag, quattro province, proprietà LTU o terza, core sovrapposti e un core estraneo. La correzione cambia 6.861 esiti di proprietà dei core rispetto al fork precedente e conserva lista e ordine dei candidati di ogni estrazione. La conversione deterministica opera nel ramo casuale che già esisteva. Nel binario 3.04 il contesto letterale accetta il tag registrato anche senza territorio (`0x00876265–0x00876293`), mentre `exists` controlla il territorio posseduto. `CAllCoreEffect` salva il successore prima degli effetti (`0x0088A67A`) e la rimozione elimina il nodo corrente (`0x004B644F–0x004B64B5`). Alice raccoglie le province prima di modificarle. Le sei composizioni usano lo script del core. Nessuna prova in gioco. [Evento](../TGC/events/FRAFlavourExtra.txt#L875) · [Iterazione Alice](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/scripting/effects.cpp#L970-L1015) · [Regressione](../tools/tests/test_upstream_task49.py)

### PETROGRAD_LEGACY — Premi già riscossi nei salvataggi storici

**Aperta · Bassa · P3 · Dati · Entrambe.** Prima di `837a451a0`, il ripristino cancellava `peters_city_renamed` e non lasciava un flag sul sovrano. Un salvataggio dopo quel ciclo può avere gli stessi flag di uno senza premi pregressi. Se tornano i requisiti, ciascun paese può riscuotere ancora una volta prima che scatti la propria nuova guardia. Il solo flag storico blocca ancora la rinomina russa finché è presente. Riaprire la migrazione solo con un indicatore persistente affidabile per paese e per singolo premio, verificato su salvataggi compatibili. [Matrice del riesame](upstream_delta_register.md#petrograd--decisioni-e-rinomine-della-provincia-994)

### PETROGRAD_NAME_STATE — Nome visibile e flag nazionale divergenti

**Registrata · Bassa · P3 · Dati · Entrambe · Politica conservata.** L’opzione di rinomina dell’evento 16 può applicare il ramo del vassallo di un germanico dopo il ramo Petrograd pur lasciando acceso `peters_city_renamed`. Il sovrano idoneo vede quindi una decisione di ripristino quando la mappa mostra già St. Petersburg. Un trasferimento di 994 può perdere il collegamento con il flag del cedente; se il nuovo proprietario non ha un ramo applicabile, il passaggio periodico lascia il nome precedente. L’evento non assegna i premi. Riaprire se viene richiesto che nome e idoneità coincidano o che lo stato della rinomina segua la provincia attraverso le cessioni. Verificare anche la regione divisa, poiché Alice modifica la definizione regionale condivisa. [Evento 16](../TGC/events/Renaming.txt#L1743) · [Decisione germanica](../TGC/decisions/RUS.txt#L5368)

### GOLD_RUSH_SCOPE — Proprietà divisa e trasferimenti durante la corsa all'oro

**Aperta · Media · P2 · Dati e motore · Entrambe.** Il percorso globale già presente nel fork può abilitare un proprietario di San Francisco estraneo alla refutazione, anche esterno a MEX/CAL/DES/TEX/USA. La refutazione di TEX o DES non richiede la proprietà di San Francisco. La proprietà della 104 determina il destinatario, mentre i cinque effetti provinciali possono raggiungere altri sovrani e i POP si limitano ai possedimenti del destinatario. Si conserva l'idoneità territoriale dimostrata e il pacchetto per ID. Riesaminare il filtro soltanto con una regola di progetto per paesi terzi e regione divisa che preservi le cessioni attese. In Alice 1.3.0 il cambio di proprietario svuota i modificatori della provincia ceduta, quindi può troncare i 365 giorni anche se `cali_gold_rush` resta vero. La durata del bonus dopo il trasferimento in 3.04 resta incerta e distinta dagli effetti permanenti e dall'esecuzione unica. [Matrice](upstream_delta_register.md#gold-rush--california-e-flag-persistenti) · [Cessione Alice](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/provinces/province.cpp#L1063-L1081)

### GOLD_RUSH_TEXT — Refuso nel numero di migranti

**Testo corretto · Bassa · P3 · Entrambe.** `EVTDESC99903` conserva la data storica 1848 e corregge la seconda occorrenza di 300.000 migranti. Alice usa la data del dispatch per `$YEAR$`. L'esito del token su 3.04 resta indeterminato, anche per popup aperti a cavallo d'anno. Riesaminare se rilevante per altre descrizioni. [Testo](../TGC/localisation/00_events_0090000.csv#L2107) · [Popup Alice](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/gui/gui_event.cpp#L157-L161) · [Candidatura](upstream_delta_register.md#contributi-presentati-e-candidature-residue)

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

**Residui · Media · P2 · Entrambe.** Restano la precedenza delle cessioni con province di terzi o occupate, GRE umana, vassalla o senza terra, la riassegnazione della capitale russa 3.04 con 860 capitale o con l’ultima provincia ceduta, e l’opzione D se TUR è riemersa. Usare prima sorgenti e fixture deterministiche. La matrice storica conserva i casi minimi per B/C e i controlli A/D. [Varianti riproducibili](https://github.com/Dumcem/The-Grand-Combo/blob/b6184ce94ba5b6564ea498709eadf44d404773ee/docs/rebaseline_backlog.md#anatolia--perimetro-di-500291-e-verifiche-runtime)

## Ricerca, economia e unità

Le schede sui modificatori condividono il controllo dello scope del parser Alice. Conservano firme distinte per consentire verifiche mirate sul consumatore di ciascun campo.

Per le voci NAV_ORG, BLOCKADE, NAV_ATTR e UNIT_* i numeri e gli scarti provengono dal triage 1.3.0. Riesaminare compilazione e consumatori sul checkpoint adottato, tenendo distinti campo nazionale e campo per unità.

### TECH_AI — Condizione AI nel contesto errato

**Corretta staticamente · Media · P2 · Timeline.** Spostato `is_greater_power = yes` dal livello principale di `ai_chance` al primo `modifier` di `experimental_radar`. Coincide con il blocco di `advanced_radar_applications`. La forma malposta produceva un errore in Alice 1.3.0 (riga 7). Alice usa il proprio selettore `ai_weight`, dunque l'accettazione sintattica non stabilisce il comportamento IA. Su 3.04 la forma corretta è attestata dai dati originali. Nel prossimo scenario Timeline pertinente verificare la firma indipendentemente dal validator strutturale. [Tecnologia](../TGC_Timeline_1966/technologies/army_tech.txt#L4657) · [Grammatica storica](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/parsing/parser_defs.txt#L652-L661)

### SCHOOL — Scuola culturale senza definizione

**Chiusa staticamente · Bassa · P3 · Timeline.** Le quattro invenzioni culturali usano `has_country_modifier = ts_culture` con `factor = 1` al posto della scuola rimossa. Il bonus di un punto percentuale e gli altri fattori seguono il precedente upstream. Il log 1.3.0 riportava quattro errori, righe 29–32. Riesaminare la firma nel prossimo scenario pertinente. [Script](../TGC_Timeline_1966/inventions/NEW_culture_inventions.txt#L137) · [Precedente upstream](https://github.com/The-Grand-Combination/The-Grand-Combo/commit/c80d3e98d1cc915f9d8171c1990f5913d070e593)

### TEXTILE — Merci industriali inesistenti

**Scorporata e verificata staticamente · Media · P2 · Timeline.** `perfected_power_loom` e `mechanized_tufting_machine` rinviavano a merci e impianti mai importati. Rimossi blocchi e chiavi senza consumatori. Il problema dei conteggi fissi nel test era un'attesa obsoleta dopo lo scorporo. La regressione di identità e posizione resta valida. La riapertura di salvataggi con le invenzioni rimosse resta non osservata. Riprendere la filiera solo con approvazione separata e un contratto per merci, fabbriche, input, artigiani e domanda POP. Le dipendenze originali sono nell'archivio pre-Git indicato nell'Hub. [Scorporo](https://github.com/Dumcem/The-Grand-Combo/commit/7796f9a7f909c05cec9ef3909f42080c2bbed89c) · [Test](../tools/tests/test_1966_analysis.py#L441)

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

**Traccia.** 1 errore e 0 warning. Log 37. [NEW_navy_inventions.txt](../TGC_Timeline_1966/inventions/NEW_navy_inventions.txt#L127) · [Alice · parser_defs.txt](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/parsing/parser_defs.txt#L869-L890)

**Base Alice adottata.** La #2362 è integrata nella base `a3006d9e` e cambia attrito e danno navale. La correzione non prova un consumatore di `naval_attrition` nazionale. Il percorso verificato usa `supply_range`. Un eventuale contributo sul modificatore nazionale ha portata più circoscritta dell'analogo effetto per unità. Richiede il contratto 3.04 o degli autori e fixture con valori positivi e negativi. [Consumatore](https://github.com/schombert/Project-Alice/blob/a3006d9e8d229dc52877a5dd76a6cfab230a745d/src/military/military.cpp) · [PR #2362](https://github.com/schombert/Project-Alice/pull/2362)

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

**Chiusa staticamente · Bassa · P3 · Timeline.** Le definizioni di portaerei e sottomarino omettono la direttiva `steam = yes`, estranea allo schema unità Alice e responsabile di due errori storici. Il token è registrato in 3.04, ma il lettore delle 21 definizioni vanilla funziona senza la chiave, incluso `steam_transport`. La chiave degli edifici ha contratto separato. Confermare le firme al prossimo scenario pertinente. [Schema unità 1.3.0](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/parsing/parser_defs.txt#L512-L558) · [Portaerei](../TGC_Timeline_1966/units/aircraftcarrier.txt) · [Sottomarino](../TGC_Timeline_1966/units/submarine.txt)

### ARTILLERY — Riconoscimento dell’artiglieria per nome

**E · Bassa · P3 · Sorgenti · Motore · Entrambe.** Il fallback assegna l’ID artillery e unit_type support resta valido. Nessuna perdita funzionale accertata dal fallback.

Unità terrestri. Riesaminare solo se cambia il criterio di selezione o il consumatore. Stato Registrata.

**Traccia.** 0 errori e 1 warning. Log 208. [artillery.txt](../TGC/units/artillery.txt) · [Alice · military_parsing.cpp](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/parsing/military_parsing.cpp#L90-L121) · [Alice · system_state.cpp](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/gamestate/system_state.cpp#L2846-L2853)

<a name="workaround-navali"></a>
<a name="sub-unit-task-10c"></a>
<a name="task-10c--contratto-beiyang-e-chiusura-delle-concessioni-navali"></a>
<a name="task-10b--ripristino-su-victoria-ii-304-e-alice-dumcem"></a>
<a name="sub_unit_naval--verifica-indipendente-task-04b"></a>

## Concessioni navali

**SUB_UNIT_NAVAL · Ripristinata · Sei profili.** I nove percorsi usano gli stessi script core, con 166 effetti `sub_unit = { ... province = current }` in otto file. Il checkpoint adottato ripristina la consegna al controllore. Le guardie storiche rimangono una [candidatura indipendente per TGC upstream](upstream_delta_register.md#sub_unit--concessioni-navali). Il flag `project_alice` identifica la famiglia di motore. La scelta approvata esclude indicatori di capacità aggiuntivi. Flag dei salvataggi, game rule e overlay slegati dal binario al lancio non provano che la consegna sia implementata. [Contratti TGC, Beiyang e verifica](../TGC/docs/1966_balance_audit.md#additional-scripted-naval-paths) · [Contratto del motore](https://github.com/Dumcem/Project-Alice/blob/tgc/docs/tgc_fork_maintenance.md#scripted-naval-grants)

**Residui · Media · P2 nell'ambito navale.** Restano senza evidenza in 3.04 l'esito di `current` senza controllore, l'istante di aggiornamento del tetto dopo una concessione e la navigazione da una provincia interna. La variante terrestre ha un contratto separato. Nei dati, SUB_AI_GP può iniziare il cooldown prima di trovare un porto idoneo. SUB_AI_SP conserva i cooldown originali di ciascun ramo, incluso il commerce raider privo di cooldown proprio. In SUB_FRA la mancanza di porto salta trasporti e riduzione d'infamia dopo il flag e gli eventi coloniali. Riesaminare solo per un effetto dimostrato o una nuova decisione di gameplay. La consegna in campagna delle catene e l'esito di salvataggi storici restano distinti dalle regressioni deterministiche e dal caricamento degli scenari.

## Riallineamento alla compatibilità adottata

<a name="alice-task-09"></a>
<a name="alice-task-08-checkpoint"></a>

**Target.** Victoria II 3.04 e Alice Dumcem [`f126b642`](https://github.com/Dumcem/Project-Alice/commit/f126b642cff401e229765c1f29486eaa3ba0e616), tag `tgc-checkpoint-2026-12-02`, scenario 193 e save 47. Alice ufficiale 1.3.0 resta una fonte storica. L'[identità e i contratti del checkpoint](https://github.com/Dumcem/Project-Alice/blob/tgc/docs/tgc_fork_maintenance.md#adopted-runtime-and-qualified-package) distinguono il codice adottato dal ramo motore consolidato e dai contributi autonomi. Lo [stato delle installazioni](deployment/local_deployment.md#operational-installations) è distinto dai contenuti di Git e dalle [qualifiche del laboratorio](deployment/runtime_lab_matrix.md#qualifiche-completate).

### Overlay Alice effettivo

I due [cataloghi](../tools/deploy/components_alice.json) usano le stesse quattro sostituzioni con impronta e due aggiunte del [manifest](../tools/deploy/alice_overlay.json). La Timeline non sovrascrive queste sei voci. Il deployer risolve inoltre `map/default.map` nel profilo assemblato.

| Voci | Condizione di manutenzione |
| --- | --- |
| `CountryAid.txt`, `Canals Construction.txt`, `tgc_alice_event_options.csv` | Ritiro della sola paginazione candidato. Regressioni separate in [OPTIONS_AID](#options_aid--opzioni-di-country-aid-oltre-il-limite) e [OPTIONS_CANAL](#options_canal--opzioni-di-finanziamento-del-chunnel). |
| `GERFlavor.txt`, `LiberalRevolutions.txt`, `tgc_state_has_completed_factory.txt` | Conservare per [FACTORY_STATE](#factory_state--presenza-di-fabbriche-nello-stato). |

### Mitigazioni negli script condivisi

- **AI_BUILDINGS · Necessaria · Entrambe.** Il motore adottato costruisce banche e università con precondizioni di tipo, policy e provincia. Conservare le esclusioni `project_alice` degli eventi `6200/6201` per evitare il doppio percorso IA. Nei profili Loader valgono gli ingressi di `buildings_ai`. Riesaminare con una variazione del consumatore o del requisito. [Costruzione Alice](https://github.com/Dumcem/Project-Alice/blob/f126b642cff401e229765c1f29486eaa3ba0e616/src/ai/ai_economy.cpp#L565-L590) · [Contratti Loader](deployment/script_extender_profile.md#contratti-dei-consumatori)
- **CARRINGTON_SCHEDULING.** Conservare il ramo di calendario in core e Loader. Il [contratto della ricorrenza](#carrington_scheduling--annuncio-storico-del-settembre-1859) documenta la diversa base dei mesi.
- **Adattamenti Alice ereditati.** L'avviso `54` è informativo. `playing_alice` modifica militanza e coscienza in core e Loader. `zalice_tweaks.lua` viene letto con i define in `common`. Riesaminare le basi quantitative nel bilanciamento e i ripieghi storici (incluso `db631a1b2`) per singolo consumatore. Le sei letture testate di `project_alice` nella composizione condivisa sono due per edilizia, due per Carrington, una per l'avviso e una per `playing_alice`. I carrier Loader conservano le ultime quattro letture. [Lettura dei define](https://github.com/Dumcem/Project-Alice/blob/f126b642cff401e229765c1f29486eaa3ba0e616/src/gamestate/system_state.cpp#L2375-L2388)

<a name="runtime_lab_alice"></a>

### RUNTIME_LAB_ALICE — Ricetta del laboratorio versionato

**Aperta · Media · P3 · Entrambe le composizioni Alice.** Il wrapper locale ha ancora profili e maschere del percorso storico 1.3.0. Il deployer supporta i due profili ad hoc. Usare [la procedura per Dumcem](deployment/runtime_lab_operations.md#alice-dumcem) con il pacchetto completo e ricevute separate per deployment, generazione e caricamento. Riallineare il wrapper al prossimo checkpoint di scenario con fixture di isolamento, verifica delle maschere e dei cataloghi e confronto delle ricevute.

<a name="questioni-rinviate"></a>

## Bilanciamento e compatibilità residua

### NAVAL_TIMING — Costruzione e logistica navale

**Rinviata · Media · P2 · Entrambe.** In Dumcem la #2324 rimuove il minimo legato alla data di accodamento. Il tempo nazionale moltiplicato per il fattore globale regola approvvigionamento e giorni di progresso richiesti. Avanza la testa della coda a porto controllato e il completamento richiede il paniere. La durata può cambiare durante i lavori. In 3.04 la durata è programmata all'accodamento, con contributi nazionali e provinciali. Restano aperti i nomi script dei due slot nativi, avanzamento della coda e capacità produttiva effettiva. Prima della taratura, preservare la positività e verificare progressione, carenze e velocità di coda nei due motori. [Curva provvisoria e consumatori](../TGC/docs/1966_balance_audit.md#provisional-transport-production-curve) · [PR #2324](https://github.com/schombert/Project-Alice/pull/2324)

<a name="alice-naval-ai-review-2367"></a>

### NAVAL_AI — Selezione, refit e ruolo delle portaerei

**Aperta per la simulazione · Alta nelle condizioni di ricerca documentate · P2 · Entrambe, portaerei in Timeline.** Il checkpoint adottato prova una classe costruibile per categoria e tiene conto di porto, coda e tetto per classe nel comando, mantenendo ranking per scafo. A parità di accesso la portaerei con scafo 65 perde contro le classi con 70 e 80. Il refit segue criteri diversi. Il tetto per classe, l'ammissibilità per budget e la penalità globale di rifornimento sono distinti. Attribuire varietà delle flotte, attrito, dismissione e sostenibilità richiede evidenza propria. Riprendere dopo aver definito il ruolo delle categorie, verificato i consumatori del checkpoint e confrontato Victoria II 3.04. La [revisione della PR #2367](https://github.com/schombert/Project-Alice/pull/2367), a `c8e7acdb` nella verifica, e la sua integrazione in `0deda14` sul ramo consolidato hanno regressioni deterministiche proprie. Il runtime adottato resta `f126b642`. [Provenienza e interazioni nel motore](https://github.com/Dumcem/Project-Alice/blob/tgc/docs/tgc_fork_maintenance.md#naval-ai-selection) · [Limiti del modello di audit](../TGC/docs/1966_balance_audit.md#alice-naval-ai-selection-diagnostics)

### ALICE_REMAINING — Consumatori dei campi unità

**Aperta · Media · P2 · Entrambe.** Il checkpoint applica `limit_per_port` per classe, sui porti idonei, navi e ordini pendenti. Il modello storico 1.3.0 non include il consumatore ripristinato. Restano `priority` (precedenza dello sprite almeno in 3.04), UNIT_STRENGTH, UNIT_WEIGHT e gli altri campi elencati in [Ricerca, economia e unità](#ricerca-economia-e-unità). Rivedere le proiezioni dell'audit solo dopo aver dimostrato i consumatori e l'equivalenza di scope. [Valori effettivi nei motori](../TGC/docs/1966_balance_audit.md#raw-values-versus-engine-applied-values)

### BALANCE — Bilanciamento 1836–1966

**Aperta · Gravità da stimare · P2 · Entrambe.** Rivedere le soglie ereditate, i ruoli, le finestre di ricerca e le misure di progressione, infrastrutture, logistica e portaerei. Il modello attuale normalizza la disciplina terrestre e la precedenza delle definizioni adiacenti di Alice: `social_psychology` determina per `scholarships` il limite di ricerca 1910 nella datazione applicata. Le proiezioni basate su 1.3.0 e i valori numerici diagnostici hanno limiti propri. Stabilire obiettivi misurabili per una famiglia prima di cambiare i valori applicati. [Contratto e limiti dell'auditor](../TGC/docs/1966_balance_audit.md#legacy-normative-contract)

### CRASH_1949 — Arresto di campagna

**Rinviata · Alta · Blocco condizionale · P1.** Il rapporto storico colloca un arresto a fine aprile 1949. Non è stato identificato un salvataggio, un giorno preciso o un evento causale. Riprendere solo con decisione esplicita, motore, revisione, profilo e salvataggio o traccia a ridosso del guasto. [Vincoli per le prove di campagna](../AGENTS.md#runtime-verification-policy)

<a name="scenario_checksum"></a>

### SCENARIO_CHECKSUM — Digest, cache e caricamento

**Rinviata · Gravità da stimare · Alice · Entrambe.** Il digest a monte copre DataContainer. Campi handwritten non locali, fra cui la tabella degli ID canale e il limite navale serializzato, possono differire a digest uguale. I numeri di scenario/save invariati a cavallo della #2362 non garantiscono la conservazione dei valori dei campi cambiati. Versione scenario, checksum del save e compatibilità multiplayer sono controlli distinti. Usare gli stessi dati scenario in multiplayer e rigenerare le cache se cambia la semantica dei dati. Riaprire con una decisione che dipenda dalla compatibilità o dal multiplayer, una differenza riproducibile e ambito esplicito per digest multipiattaforma e campi non locali. [Schema, revisione #2363 e fixture](https://github.com/Dumcem/Project-Alice/blob/tgc/docs/tgc_fork_maintenance.md#scenario-and-save-compatibility)

## Verifiche runtime

La [matrice del laboratorio](deployment/runtime_lab_matrix.md) conserva qualifiche, sessioni e limiti. Le installazioni operative si verificano tramite ricevute e confronti in sola lettura. Prima di ogni prova in partita applicare il criterio vincolante di [AGENTS.md](../AGENTS.md#runtime-verification-policy) e del Project Hub.

### Diagnostica del checkpoint adottato

**TIMELINE_DIAGNOSTICS · Aperta · P2 · Alice Timeline.** La qualifica Dumcem a TGC `0bf8f38b0` ha registrato zero errori non fatali per Core e 34 per Timeline, con 320 avvisi per composizione. Le 34 firme aggiuntive sono di tecnologie e invenzioni. Confrontarle per causa con [le schede tecniche](#ricerca-economia-e-unità), il log della revisione e le composizioni effettive prima di intervenire. Il caricamento fino alla finestra iniziale è distinto dagli effetti in gioco. [Matrice e ricevute](deployment/runtime_lab_matrix.md#qualifiche-completate)

**ALICE_WARNINGS · Aperta · P2 · Entrambe.** Riprendere le firme OOB e gli altri avvisi della stessa qualifica per impatto. Fra i riscontri da disambiguare: otto avvisi sul collegamento GFX dei terreni e la relazione `-400` in `PRG_oob.txt`, limitata dal motore a −200…200. Il calo del numero di errori OOB rispetto a 1.3.0 richiede controllo degli effettivi prima di attribuirlo a una correzione dei dati.

### Isolamento, prestazioni e riproducibilità

| ID | Stato e condizione di ripresa |
| --- | --- |
| SANDBOX_CONSOLE_DISCONNECT | **Aperta · Bassa · P3.** Gli undici inventari di chiusura storici contengono array vuoti e gli audit host sono positivi. Esiste una perdita di console con guest ancora attivo. Un dialogo di riconnessione va correlato a ora UTC, ID guest, esito di `stop`, lista e log client/guest della stessa sessione. Una risposta senza array è inconcludente. [Verifica della chiusura](deployment/runtime_lab_operations.md#verifica-della-chiusura-da-cli) |
| Bitdefender (Task 15) | **Mitigata · attribuzione aperta · Bassa · P3 · Loader.** Il rifiuto di `CreateProcess` è seguito da un avvio riuscito con comando distinto. Il generatore corrente scrive `userdir.txt` in ASCII senza terminatore, evitando il `CFileException` associato al CRLF. Per attribuire il rifiuto o escludere un falso positivo occorrono evento del prodotto e correlazione con il processo. [Diagnosi](deployment/runtime_lab_operations.md#diagnosi-e-avviso-bitdefender) |
| DEPLOY_ALICE / JIT Alice | **Rinviata · Media · P2 · Entrambe.** Il primo ingresso nella vecchia fixture Timeline 1.3.0 si bloccò e il secondo riuscì. Il guasto intermittente Windows `ADDR32NB` riguarda COFF/LLVM 18.1.8 ed è indipendente dalla Timeline. La base ufficiale esaminata usa il collegamento ORC predefinito. Il cambio LLVM nella CI Ubuntu non qualifica Windows. Riprendere con firma ripetuta, simbolo, oggetto, sezioni, indirizzi e impronte del binario e di LLVM. La decisione sull'ingresso in campagna va motivata separatamente. [Traccia JIT](https://github.com/Dumcem/The-Grand-Combo/commit/ed3e2ad179e7c844e28d279a732c7b01cee6ae29) · [Controllo COFF](https://github.com/llvm/llvm-project/blob/llvmorg-18.1.8/llvm/lib/ExecutionEngine/RuntimeDyld/Targets/RuntimeDyldCOFFX86_64.h#L174-L191) |
| DEPLOY_LOADER / PERFORMANCE | **Condizionale · Bassa · P3 · Loader.** Le fixture qualificano l'inizializzazione del Performance Patch e il percorso in finestra. Riesaminare il crash in modalità schermo intero se ricorre in finestra o se la modalità diventa un requisito. Misurare le prestazioni con una domanda concreta e fixture comparabili. [Risultati Loader](deployment/runtime_lab_operations.md#risultati-loader) |
| USER_DATA | **Aperta · Gravità da stimare · P3 · Isolamento host.** Divergenza nei soli metadati aggregati di `paradox_user`, con 2.279 record invariati nel numero. Il metodo storico, basato su `lstat`, non includeva contenuti e non identificava il singolo percorso o il processo. Le successive 20 coppie di inventari host comparabili coincidono con un metodo diverso. Riprendere con un inventario iniziale per percorso e metodo omogeneo o una traccia con operazione, percorso, ora e processo nel periodo del guasto. [Impronte e limiti dell'evidenza](https://github.com/Dumcem/The-Grand-Combo/blob/b6184ce94ba5b6564ea498709eadf44d404773ee/docs/rebaseline_backlog.md#user_data--divergenza-dimpronta-paradox) |

<a name="user_data--divergenza-dimpronta-paradox"></a>

### Limiti funzionali e salvataggi

| ID | Condizione di ripresa |
| --- | --- |
| DEPLOY_BILLING | **Aperta · Media · P2 · Entrambe.** 3.04: confrontare costo descritto e gettito per ricorrenza. Il modello usa 0, −0,2 o −0,4 per i modificatori attivi e, per Direct Immigration, −0,02 per provincia con selettore e −0,01 con immigratore. Un addebito può avvenire con movimento zero se mancano destinazioni o POP idonei. [Vincoli di migrazione](upstream_delta_register.md#eccezioni-di-contenuto-e-condizioni-di-riesame) |
| LOADER_TREATY, LOADER_PEACE, LOADER_ECONOMY | **Aperte · Media · P2 · Loader.** Per `SE_TREATY_TERM_INVALID` servono clausola ottomana e stato alla rivalidazione, oltre al costo finale di `acquire_province`. La chiusura di `96094` dopo la firma richiede un segnale Loader e copertura delle scelte pendenti. Per il bilancio occorrono pagamenti effettivi abbinati agli addebiti di `53`. [Contratti e dipendenze Loader](deployment/script_extender_profile.md#contratti-dei-consumatori) |
| TEMPERANCE, SONDERBUND, PR #429 e #433 | **Condizionali · Bassa · P3 · Entrambe.** Preservare gli ID 180–191, i flag registrati degli inviti Sonderbund, la guardia finlandese in SWE → SCA e la grafia del flag messicano. Usare fixture compatibili se emerge un requisito concreto su code anteriori o salvataggi storici. Accettata la possibile ricomparsa di un popup Sonderbund anteriore alle guardie. [Evidenza della riconciliazione](upstream_reconciliation.md#riconciliazione-selettiva-428442) |
