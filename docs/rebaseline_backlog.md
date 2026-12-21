# Registro della re-baseline

La re-baseline di contenuti, strumenti di verifica e bilanciamento 1836–1976 con prosecuzione libera è attiva. Le priorità sono relative al singolo ambito. Si interviene subito se il problema compromette la baseline, il lavoro in corso o una verifica indispensabile. Per rischi e verifiche si applicano le [istruzioni operative](../AGENTS.md). Le [differenze e candidature TGC](upstream_delta_register.md) e i [contributi al motore Alice](https://github.com/Dumcem/Project-Alice/blob/tgc/docs/tgc_fork_maintenance.md#upstream-contributions-and-follow-up) hanno registri propri.

## Priorità e condizioni di ripresa

| Priorità | Lavoro e condizione di ripresa |
| --- | --- |
| Ordini di battaglia · censimento concluso | [Esito sul candidato](#ordini-di-battaglia-e-storia). Riprendere per il deployment operativo o una regressione concreta sulle sorgenti, sulle composizioni o sul contratto del motore. |
| P2 · Diagnostica Timeline e altri avvisi Alice | Eliminate le 34 firme sul checkpoint adottato e sulla baseline TGC equivalente alla qualifica 02.12. Restano [deployment operativo e decisioni progettuali](#reconciliation-timeline-0211). |
| P2 · Contenuti e bilanciamento | Riprendere per meccanica, dagli ingressi storici ed eventi fino a edifici, economia, localizzazione e GUI/GFX. Per [BALANCE](#balance--bilanciamento-fino-al-1976-e-prosecuzione), selezionare una famiglia, stabilire ruoli e finestre misurabili, ricontrollare modello e consumatori prima della taratura. |
| P3 · Overlay e laboratorio Alice | [Country Aid](#options_aid--opzioni-di-country-aid-oltre-il-limite) e [Chunnel](#options_canal--opzioni-di-finanziamento-del-chunnel) hanno regressioni distinte. Accorpare [l'allineamento della ricetta](#runtime_lab_alice) al prossimo checkpoint di scenario pertinente. |
| P3 · Contributi | Seguire le PR e le [candidature residue](upstream_delta_register.md#contributi-presentati-e-candidature-residue) nel lavoro ordinario. Privilegiare correzioni minime con contratto condiviso. |
| Condizionali | [CRASH_1949](#crash_1949--arresto-di-campagna) richiede una fixture identificabile e un nuovo mandato esplicito. [SCENARIO_CHECKSUM](#scenario_checksum) richiede una decisione concreta di compatibilità o multiplayer. |

**Lettura delle schede.** P1 indica la prima occasione nell'ambito pertinente, P2 il ritorno ordinario nell'ambito, P3 una verifica opportunistica. Gravità alta indica perdita sostanziale di contenuto o condizioni importanti, media un effetto funzionale circoscritto, bassa un impatto limitato o diagnostico. Le schede prive di uno stato esplicito sono aperte per verifica. Il blocco è No salvo indicazione esplicita. «Sorgenti», «dati» e «runtime» distinguono analisi del motore, verifica statica delle composizioni e osservazione riproducibile del comportamento descritto. «Entrambe» indica Core e Core + Timeline. Per i file condivisi indica copertura dei dati. Le lettere A–F rinviano alle classi del catalogo storico e non assegnano una priorità autonoma.

## Provenienza della diagnostica Alice

Il triage di Alice ufficiale 1.3.0 riguarda la generazione e il caricamento iniziale del 1836 con Core + Timeline a [`8ccb9326d`](https://github.com/Dumcem/The-Grand-Combo/commit/8ccb9326db0bbeef603b17405a9bf84e6e2abe7b). Registra 197 errori non fatali e 314 avvisi in 31 gruppi. Le righe di log citate nelle schede sono fisiche, con intestazioni incluse, e riferite a `task36-checkpoint/new-scenario-errors.txt`, SHA-256 `be28104b020207a61e2749cb9038d7e7847020089a0bf1051ff9d6e7b4cc9a9d`. Il catalogo `task37-triage/occorrenze.csv`, SHA-256 `4c61810f8242100f00cd87a635b1f6730a97584d437ec514d0114d8e7c851be5`, conserva firma, argomento, file effettivo e riga. Confrontare per firma, file, ID o scope. Il numero di riga e il livello del messaggio possono cambiare anche a comportamento invariato.

Il [riferimento storico TGC](https://github.com/Dumcem/The-Grand-Combo/blob/b6184ce94ba5b6564ea498709eadf44d404773ee/docs/rebaseline_backlog.md) conserva catalogazione A–F, analisi estese dei casi, indirizzi del binario 3.04 e prove intermedie. La [matrice del laboratorio](deployment/runtime_lab_matrix.md) identifica le fixture e le qualifiche utilizzabili. Le schede distinguono la diagnostica storica dall'evidenza relativa ai target adottati.

## Ordini di battaglia e storia

### AACHEN_HISTORY — Provincia fuori mappa

**Divergenza dati confermata · Bassa · P3 · Core e Timeline.** Nel campione demografico 05.03 la storia tedesca contiene sia `576 - Aachen.txt` sia `3603 - Aachen.txt`. Con `max_provinces = 3531` in [default.map](../TGC/map/default.map) solo 576 è valido. Escluso 3603 dal calcolo. Il [profilo Extender](deployment/script_extender_profile.md) tratta separatamente riferimenti nelle partizioni. Riesaminare origine, consumatori ed eventuale diagnostica dei due motori alla revisione di storia e mappa. Nessun doppio conteggio dimostrato in gioco.

### Censimento degli ordini di battaglia

**Censimento concluso sul candidato.** Il Core verificato conserva tutte le
1.322 dichiarazioni nazionali, 75 in più del precedente checkpoint Dumcem `f126b642`.
Conserva anche le 36 associazioni ribelli e le 1.247 sorgenti ordinarie
originarie. Il dato SPU porta le assegnazioni ordinarie a 1.248. Le altre
74 sono eccezionali, di cui 61 sotto soglia e 13 oltre capacità, con 14
fallback territoriali. Le eccezioni interessano 46 paesi, 26 dei quali
erano privi di reparti nazionali nella baseline ordinaria. Nessuna
esclusione nazionale residua nel binario Core. [Verifica Core e identità del candidato](deployment/runtime_lab_matrix.md#candidato-ordini-di-battaglia)

**Runtime operativo e riesame.** L'installazione continua a usare
`f126b642`. Le correzioni del motore sono incluse nel checkpoint
`2937c716`, adottato localmente. Il deployment operativo richiede
un'autorizzazione separata. Gli autori definiscono
organici e bilanciamento iniziali. Il motore conserva reparti con una
sorgente nazionale valida e segnala i POP fragili o sovraccarichi.
Reclutamento, rinforzi e perdite continuano a seguire le regole ordinarie.
Il risultato riguarda i record serializzati, con caricamento verificato
fino alla finestra iniziale. Il censimento in memoria, le campagne e il
bilanciamento generale sono fuori dalla qualifica. Timeline è coperta
dall'equivalenza degli input pertinenti. Riesaminare in caso di regressioni
nelle associazioni POP, incompatibilità di profilo, cambiamenti del
contratto upstream o nuove fonti storiche sui singoli reparti.

Su Alice ufficiale 1.3.0 il triage al 1836 documenta 135 esclusioni
storiche, 57 OOB_NO_POP e 78 OOB_OWNER. Il precedente checkpoint Dumcem usa anche le
direttive OOB delle storie nazionali e cerca una sorgente nell'intero
paese dell'armata anche per un'origine estera. Richiede capacità ordinaria
e rimuove i reggimenti ancora privi di sorgente. Il candidato conserva
queste assegnazioni ordinarie e applica le eccezioni solo agli OOB
iniziali. [Fallback precedente](https://github.com/Dumcem/Project-Alice/blob/f126b642cff401e229765c1f29486eaa3ba0e616/src/parsing/parsers_declarations.cpp) · [Contratto del candidato](https://github.com/Dumcem/Project-Alice/blob/tgc/docs/tgc_fork_maintenance.md#historical-order-of-battle-preservation)

### OOB_NO_POP — Reggimenti privi di POP soldato

I 57 reparti esclusi in 1.3.0 restano assenti su `f126b642`.
Tutte le origini sono nazionali e contengono POP soldati. In 37 casi
nessun POP nazionale raggiunge il minimo individuale di 1.000, in otto
l'origine è sotto soglia e la capacità altrove è esaurita, in dodici
anche i posti dei POP sopra soglia sono già occupati. Il candidato
recupera tutti e 57 con sorgenti valide. La brigata SPU è un caso
separato di direttiva mancante, corretto nei dati TGC.
[Parametri TGC](../TGC/common/defines.lua#L138) · [Correzione SPU](upstream_delta_register.md#spu--sorgente-iniziale-della-1-brigada-de-infanteria)

In Victoria II 3.04, la Compagnie des Carabiniers di Monaco è presente
nelle quattro fixture del 3 gennaio con un POP soldato da 50 a 3251.
La traccia nativa documenta l'inserimento iniziale in armata senza
sorgente. Il momento della successiva associazione resta indeterminato.
Il caso è un riscontro circoscritto, senza dipendenza da parità completa
fra i motori. [Traccia e indirizzi della verifica 3.04](https://github.com/Dumcem/The-Grand-Combo/blob/5213a74a20f2f13f06c0810829d968fc3eca2cd8/docs/rebaseline_backlog.md#oob_no_pop--reggimenti-privi-di-pop-soldato) · [Fixture 3.04 e Loader](deployment/runtime_lab_matrix.md#victoria-ii-e-loader)

### OOB_OWNER — Provincia d’origine sotto altro proprietario

Dei 78 casi storici 1.3.0, nel confronto con `f126b642`
risultano recuperati 64. **61 derivano dal fallback del motore e tre
dalla correzione TGC dell'OOB condiviso di Baroda.** I 14 casi residui
sono CHH (2), GAZ (1), GRE (1), HDJ (1), KAG (1), KAL (6), KAZ (1) e LUA
(1). Separatamente, la competizione per i posti del fallback spiazza a
Kokand la 6th Brigade, la 7th Brigade e la 2nd Brigade della seconda
armata, già conservate in 1.3.0. Il Core candidato recupera i 14 residui
e i tre reparti di Kokand. Le origini storiche controverse restano
questioni di dati da riesaminare con fonti specifiche.
[Righe storiche e casi territoriali](https://github.com/Dumcem/The-Grand-Combo/blob/5213a74a20f2f13f06c0810829d968fc3eca2cd8/docs/rebaseline_backlog.md#oob_owner--provincia-dorigine-sotto-altro-proprietario) · [OOB Kokand](../TGC/history/units/KOK_oob.txt) · [Baroda](#oob_shared_baroda--eserciti-iniziali-ricavati-da-un-oob-condiviso)

### OOB_SHARED_BARODA — Eserciti iniziali ricavati da un OOB condiviso

**Chiusa staticamente · Dati · Sei profili.** I sei irregolari del vecchio OOB condiviso vengono assegnati per `home`: tre a BER (1295), due a MAI (1294), uno a RPP (1292). Le tre armate hanno la propria capitale e la propria direttiva OOB. SUR resta senza OOB iniziale. Il cambio vale all'inizializzazione. Le fixture 3.04 del 3 gennaio a `3c3be0d63` documentano il difetto precedente. Un nuovo avvio è utile solo se ricompare un disallineamento fra storia, OOB e composizione. [Regressione di deployment](../tools/deploy/tests/test_alice_profile.py) · [Origine upstream](https://github.com/The-Grand-Combination/The-Grand-Combo/commit/2e4009812cd6c6d5322ce2fb6766d1688c446da5)

### OOB_SEARCH — Ricerca in un’altra provincia

La ricerca alternativa è funzionale. In 1.3.0, 83 dei 140 tentativi
diagnosticati associano un POP in un'altra provincia. Gli altri 57
coincidono con OOB_NO_POP. Il checkpoint `f126b642` mantiene la ricerca
ordinaria. Il candidato la conserva e usa anche un fallback nazionale
per gli OOB eccezionali. In 3.04, la 2. Taxiarchia Pezikou con
`home = 836` usa il POP 11530 in 834 nelle quattro fixture del 3
gennaio. Riesaminare la ricerca solo per regressioni di eleggibilità,
integrità dei legami o precedenza delle sorgenti.
[Log e riscontro 3.04](https://github.com/Dumcem/The-Grand-Combo/blob/5213a74a20f2f13f06c0810829d968fc3eca2cd8/docs/rebaseline_backlog.md#oob_search--ricerca-in-unaltra-provincia) · [Diff Alice](https://github.com/schombert/Project-Alice/commit/9e662b23b8e17d016d7f0c3f48df436a8ddf5dca)

L'area di lavoro del progetto conserva il censimento di confronto
`OOB-01/censimento-oob-01.json` (SHA-256
`85328d4d979580a63e9c1c5c2facc54dd560287367ceda9001077c08d432330e`),
il modello `OOB-02/risultati-modello.json` (SHA-256
`e47601a57d68a4be0d41ed3994374ddc565f4059d30b3161934d9362ef31a9f7`)
e il confronto per reparto `OOB-06/censimento-serializzato.json`
(SHA-256 `4dad6e6a5ef4498bec7850688957eb1219bdde35189b75bfba892fce272244db`).
In `OOB-06/` sono conservati anche gli ingressi del replay, gli script
di riproduzione, la provenienza del pacchetto e i log di build e test.
[Archivio del binario e delle ricevute](deployment/runtime_lab_matrix.md#candidato-ordini-di-battaglia)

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

<a id="ghost_cleanup"></a>

### GHOST_CLEANUP — Ripetizione delle annessioni di JAN

**P3 · Limite di osservazione, nessun blocco per la sincronizzazione.** `6210` avvia una volta per JAN l'evento su chiamata `52`, che si riaccoda ogni 30 giorni. La [#443](https://github.com/The-Grand-Combination/The-Grand-Combo/pull/443) marca il paese inesistente mobilitato o con almeno una nave prima di tentare l'annessione. Il secondo iteratore cancella il flag solo per un paese tornato esistente. Finché il flag persiste, anche un tentativo inefficace impedisce ulteriori tentativi. Una riemersione interamente fra due passaggi può sfuggire al reset. L'autore riferisce un'annessione singola senza aver riprodotto le unità fantasma. Riprendere con una fixture che dimostri unità residue, perdita del flag o mancato riarmo dopo un passaggio da paese esistente.

- **3.04.** Sul [binario Steam identificato](event_orphan_review.md), `CAnyCountryEffect` (`0x008895C0`) valuta il limite sull'indice iterato prima di escludere il paese corrente, senza prefiltrare le province. `CExistsTrigger` (`0x008C3A80`) verifica la presenza di province. Mobilitazione e soglia navi sono in `0x00900020` e `0x008DF852` (`SETGE`). Lettura, impostazione e cancellazione usano lo stesso archivio nazionale a +0x1B0 (`0x008CCB90`, `0x008829E0`, `0x00882A40`). La persistenza attraverso l'annessione e l'eliminazione effettiva delle unità restano fuori dalla prova statica.
- **Alice adottato.** [`any_country` negli eventi](https://github.com/Dumcem/Project-Alice/blob/2937c7168f2fedbd24a434a9dd9f3b8ee0020e49/src/scripting/effects.cpp#L330-L363) richiede già un paese esistente diverso dal chiamante. Il ramo `exists = no` è quindi irraggiungibile. Il secondo passaggio può cancellare un flag presente. [`run_gc` e `cleanup_nation`](https://github.com/Dumcem/Project-Alice/blob/2937c7168f2fedbd24a434a9dd9f3b8ee0020e49/src/nations/nations.cpp#L1949-L2013) rimuovono eserciti e flotte dei paesi marcati, senza province e non di utilità. Valutare una correzione del motore solo se questa pulizia lascia unità residue. Ampliare l'iteratore generale cambierebbe anche eventi estranei.

La [regressione sulle sei composizioni](../tools/deploy/tests/test_alice_profile.py#L484) verifica avvio, richiamo, due letture e due scritture del flag e ordine degli effetti. I quattro profili comuni ereditano il Core, i due Loader usano il proprio carrier. La Timeline non sovrascrive il file. Per il prossimo deployment Alice rigenerare gli scenari dagli script aggiornati, che introducono un flag nazionale compilato. La qualifica 02.12 riguarda gli input precedenti.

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

**Traccia e verifiche.** 0 errori e 16 warning storici, log 257–272. A `6b33bfc48`, i quattro inventari contengono lo stesso `Military.txt` e lo stesso `USSFlavor.txt` core. La Timeline sovrascrive `00_Setup.txt` e conserva `utility_menu` identico. Loader sostituisce `JANFlavor.txt` e conserva l'ingresso di reclutamento. Sono stati verificati 35 archi verso i 21 ID e nessun ingresso nel circuito casuale. Superati gli 11 test Extender e il drift nei due sensi con `--fail-on-warn`, con 0 FAIL e 0 WARN per direzione. Le composizioni Loader sono per 3.04. La verifica Alice si riferisce al codice 1.3.0 e ai due profili condivisi. [Menu Loader](../TGCScriptExtender/events/JANFlavor.txt#L3392) · [Setup Timeline storico](https://github.com/Dumcem/The-Grand-Combo/blob/6b33bfc484eebe5f7fbc701efba1222e05cf7462/TGC_Timeline_1966/decisions/00_Setup.txt#L62) · [Contratti dei profili](deployment/script_extender_profile.md#contratti-dei-consumatori) · [Diagnostica Alice](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/parsing/nations_parsing.cpp#L1391-L1408)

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

Le schede NAV_ORG, BLOCKADE, NAV_ATTR e UNIT_* distinguono la qualifica Alice adottata, il contratto statico Steam 3.04 e l'intento delle definizioni Timeline. I riferimenti TD seguono l'ordine del log della qualifica adottata. Il disassemblato 3.04 riguarda il PE32 Steam con SHA-256 `62d48c204364dd706584777c2e2b3c7ab3c5f1dd0170872554943575d53d6648`.

### TECH_AI — Condizione AI nel contesto errato

**Corretta staticamente · Media · P2 · Timeline.** Spostato `is_greater_power = yes` dal livello principale di `ai_chance` al primo `modifier` di `experimental_radar`. Coincide con il blocco di `advanced_radar_applications`. La forma malposta produceva un errore in Alice 1.3.0 (riga 7). Alice usa il proprio selettore `ai_weight`, dunque l'accettazione sintattica non stabilisce il comportamento IA. Su 3.04 la forma corretta è attestata dai dati originali. Nella diagnostica di generazione Timeline 03.02 non ricorre `experimental_radar`. Questo riscontro riguarda il parser. [Tecnologia](../TGC_Timeline_1966/technologies/army_tech.txt#L4765) · [Grammatica storica](https://github.com/schombert/Project-Alice/blob/v1.3.0/src/parsing/parser_defs.txt#L652-L661)

### SCHOOL — Scuola culturale senza definizione

**Chiusa staticamente · Bassa · P3 · Timeline.** Le quattro invenzioni culturali usano `has_country_modifier = ts_culture` con `factor = 1` al posto della scuola rimossa. Il bonus di un punto percentuale e gli altri fattori seguono il precedente upstream. Il log 1.3.0 riportava quattro errori, righe 29–32. Riesaminare la firma nel prossimo scenario pertinente. [Script](../TGC_Timeline_1966/inventions/NEW_culture_inventions.txt#L137) · [Precedente upstream](https://github.com/The-Grand-Combination/The-Grand-Combo/commit/c80d3e98d1cc915f9d8171c1990f5913d070e593)

### TEXTILE — Merci industriali inesistenti

**Scorporata e verificata staticamente · Media · P2 · Timeline.** `perfected_power_loom` e `mechanized_tufting_machine` rinviavano a merci e impianti mai importati. Rimossi blocchi e chiavi senza consumatori. Il problema dei conteggi fissi nel test era un'attesa obsoleta dopo lo scorporo. La regressione di identità e posizione resta valida. La riapertura di salvataggi con le invenzioni rimosse resta non osservata. Riprendere la filiera solo con approvazione separata e un contratto per merci, fabbriche, input, artigiani e domanda POP. Le dipendenze originali sono nell'archivio pre-Git indicato nell'Hub. [Scorporo](https://github.com/Dumcem/The-Grand-Combo/commit/7796f9a7f909c05cec9ef3909f42080c2bbed89c) · [Test](../tools/tests/test_1966_analysis.py#L441)

### NAV_ORG — Organizzazione navale negli effetti unità

**Assegnazioni inerti rimosse in 02.03 · P2 per l'intento di gioco · Timeline.** TD01, TD03–TD04 (`+0.05` ciascuna) e TD06–TD11 (`+0.02` ciascuna) erano in `navy_base`. Alice adottato respinge la chiave in `unit_modifier_body`. In 3.04 Steam il ramo annidato va alla ricerca merce a `0x005BB2EE`. La forma nazionale è un moltiplicatore del massimo e ha un consumatore Alice. In 3.04 spostare la chiave al livello principale della tecnologia passa invece per il fallback produttivo a `0x0056F17A`. L'attivazione tramite modificatori nazionali condizionati dalla ricerca introdurrebbe un effetto nuovo e cumulativo. Le somme nominali erano `+0.18` prima del 1966 e `+0.27` includendo i tre ingressi del 1966. Rimossi sei contenitori `navy_base` composti dalla sola assegnazione inerte. Nel checkpoint Alice il record unità con delta azzerati contribuisce per somma, mentre 3.04 scarta la chiave e combina soltanto i delta effettivi. [Parser adottato](https://github.com/Dumcem/Project-Alice/blob/f126b642cff401e229765c1f29486eaa3ba0e616/src/parsing/parser_defs.txt#L913-L943) · [Consumatore Alice](https://github.com/Dumcem/Project-Alice/blob/f126b642cff401e229765c1f29486eaa3ba0e616/src/military/military.cpp#L7275-L7292) · [Baseline delle tecnologie](https://github.com/Dumcem/The-Grand-Combo/blob/a62b8c0dedc861d89cd05766b32198481d51e7af/TGC_Timeline_1966/technologies/navy_tech.txt#L3577)

### BLOCKADE — Efficienza del blocco navale ignorata

**Assegnazioni inerti rimosse in 02.03 · P2 per l'intento di gioco · Timeline.** TD02 e TD05 (`+0.05`) e TD23 (`+0.02`) erano in `navy_base`. TD32–TD34 (`+0.05` ciascuna) erano scalari a livello `effect`. In Alice le prime tre occorrenze escono dal parser unità, le altre dal fallback di `inv_effect`. In 3.04 il token `0x3B1` cade nelle ricerche di merce o produzione secondo lo scope. Nel checkpoint Alice lo stato di blocco del porto è binario, la frazione di porti bloccati entra nel warscore e il commercio legge il flag. Un'intensità variabile richiederebbe un contratto di motore per flotte, porti, commercio e warscore. Velocità e sopravvivenza potrebbero agevolare intercettazione o permanenza e cambierebbero anche altri impieghi. [Blocco Alice](https://github.com/Dumcem/Project-Alice/blob/f126b642cff401e229765c1f29486eaa3ba0e616/src/military/military.cpp#L929-L950) · [Invenzioni alla baseline](https://github.com/Dumcem/The-Grand-Combo/blob/a62b8c0dedc861d89cd05766b32198481d51e7af/TGC_Timeline_1966/inventions/NEW_navy_inventions.txt#L675)

### NAV_ATTR — Attrito navale annidato e nazionale

**Compensazione 02.11 implementata localmente · P2 per la qualifica.** `supertankers` richiede `sealift_doctrine` (1929) ed è esclusiva della Timeline. La descrizione richiama il trasporto petrolifero efficiente a lungo raggio. In 3.04 Steam il valore originario annidato scriveva nel campo ricognizione `+0x228` tramite `0x005BAD45` e veniva sommato alla definizione navale a `0x005BDA19–1F`. I lettori operativi identificati sono terrestri e i due percorsi d'attrito esaminati escludono il campo. Nel checkpoint Alice il parser scarta l'assegnazione. L'alias `reconnaissance` in Alice potrebbe invece alterare la gittata. Il nuovo `naval_attrition = -0.05` nazionale è una compensazione progettuale autorizzata. `navy_base/default_organisation = 2` e le condizioni di scoperta sono preservati. [Invenzione](../TGC_Timeline_1966/inventions/NEW_navy_inventions.txt#L119)

**Consumatore nazionale distinto dalle 34 firme originarie.** In 3.04 il totale a `+0x24` scala il danno geografico (`0x005D82D3–D9`) e il percorso di scarsa fornitura `0x005D7EC0` è distinto. Il checkpoint precedente accumula il modificatore senza usarlo nel danno. Il candidato 02.10 scala solo la componente geografica con `max(0, 1 + totale)`, lasciando raggio (`supply_range`) e danno da scarsa fornitura alle rispettive formule. La somma nominale diretta è −0,30 in Core, −0,40 in Timeline prima di `supertankers` e −0,45 con l'invenzione. Il fattore geografico nominale in candidato è quindi 0,70 / 0,60 / 0,55. [Checkpoint adottato](https://github.com/Dumcem/Project-Alice/blob/f126b642cff401e229765c1f29486eaa3ba0e616/src/military/military.cpp#L7135-L7208) · [PR #2362](https://github.com/schombert/Project-Alice/pull/2362)

### UNIT_BASKET — Paniere di rifornimento da invenzione

**Risolta sul checkpoint adottato localmente · TD12–TD15 preservate.** `partially_motorized_units` aggiunge `automobiles = 0.05` e `fuel = 0.10` al paniere di `infantry`, `guard`, `engineer` e `irregular` in 3.04. Parser `0x005BACD9–EC`, merge `0x005BD9B4 → 0x0047DC20`, fabbisogno per merce `0x005C8F10`, aggregazione nazionale `0x00538200`. Il fabbisogno è dimostrato, gli acquisti dipendono da scorte, bilancio e disponibilità. Il checkpoint precedente scarta i gruppi negli effetti e scala il paniere base con `supply_consumption`. Il moltiplicatore cambia il volume delle merci già presenti. Il candidato 02.07–02.08 applica lo stesso paniere per paese e tipo a fabbisogno, logistica e ricostruzione. Somma prima i delta attivi, comprese le merci introdotte dalla ricerca, e limita a zero il risultato per merce. La qualifica integrata è registrata nella [matrice 02.12](deployment/runtime_lab_matrix.md#candidato-timeline-0212). [Proiezione statica](../TGC/docs/1966_balance_audit.md#economy) [Invenzione](../TGC_Timeline_1966/inventions/NEW_army_inventions.txt#L212) · [Economia Alice](https://github.com/Dumcem/Project-Alice/blob/f126b642cff401e229765c1f29486eaa3ba0e616/src/economy/economy.cpp)

### UNIT_MORALE — Morale per unità ignorato

**Assegnazioni inerti rimosse in 02.03 · Media · P2 per l'intento di gioco · Timeline.** TD16, TD18, TD19 e TD21 erano `effect/army_base.morale = 0.5`. Alice scarta la chiave nel modificatore unità, 3.04 instrada `0x2FB` al fallback merce. La forma nazionale alimenta il recupero organizzativo, con effetto anche navale in Alice. Una compensazione di `default_organisation` per tipo ha scope rappresentabile su entrambi e cambia la tenuta massima. Per un recupero selettivo servirebbe un consumatore per tipo. [Invenzioni alla baseline](https://github.com/Dumcem/The-Grand-Combo/blob/a62b8c0dedc861d89cd05766b32198481d51e7af/TGC_Timeline_1966/inventions/NEW_army_inventions.txt#L1310)

### UNIT_REINF — Rinforzi per unità ignorati

**Assegnazioni inerti rimosse in 02.03 · Media · P2 per l'intento di gioco · Timeline.** TD17 e TD20 erano `effect/army_base.reinforce_rate = 0.02`. In `secure_battle_networks` le rimozioni TD19 e TD20 esauriscono il blocco `army_base`. Rimosso anche questo contenitore neutro, verificato sullo stesso contratto additivo delle invenzioni. Alice scarta la chiave nel modificatore unità, 3.04 instrada `0x66D` al fallback merce. Il modificatore nazionale funziona in entrambi. In Alice raggiunge anche la riparazione delle navi. Prima di considerarlo servono una decisione sulla platea e un confronto dei consumatori.

### UNIT_STRENGTH — Forza massima ignorata in Alice

**Risolta sul checkpoint adottato localmente · TD24, TD26, TD28 e TD30 preservate.** Gli incrementi alla portaerei sono `+7/+10/+8/+8`. In 3.04 il parser scrive `+0xB0` a `0x005BAA91` e il merge lo somma a `0x005BD94C–52`. Il massimo effettivo è letto da `0x005BFF80` e interviene nel limite del setter, forza relativa, recupero e perdite d'attrito. La forza corrente ha stato separato. L'effetto immediato sulle navi già schierate al momento della scoperta resta da caratterizzare. Il checkpoint precedente scarta gli incrementi e ignora la chiave base. Nel candidato 02.09 il massimo effettivo della portaerei passa da 123 a 156 con tutte le invenzioni attive. I punti correnti e la frazione di forza sono distinti. Il massimo, la resistenza da scafo e la potenza di fuoco hanno funzioni proprie. Il comportamento immediato in 3.04 alla scoperta resta aperto. [Contratto candidato](../TGC/docs/1966_balance_audit.md#candidate-maximum-strength)

### UNIT_WEIGHT — Peso tecnologico ignorato

**Assegnazioni inerti rimosse in 02.03 · P2 per l'intento di gioco · Timeline.** TD25, TD27, TD29 e TD31 erano `effect/aircraftcarrier.weighted_value = 7.0/10.0/8.0/7.0`. In 3.04 il parser scrive `+0xBC` a `0x005BB1B9` e il clone lo copia a `0x005692CE–D4`, ma il merge `0x005BD930–0x005BDBC1` lo salta. Il valore della definizione base viene copiato a `0x005BD373–79`. I valori base restano nei dati. Alice scarta gli effetti e ignora silenziosamente le 21 definizioni base Core e le 23 con Timeline. La sequenza suggerisce un peso relativo crescente per la classe. Il significato di gioco preciso e un eventuale consumatore IA restano da dimostrare. Il punteggio di rifornimento navale segue un contratto distinto. Nessuna sostituzione è raccomandata per il peso prima di identificarne il ruolo.

### Intento progettuale delle definizioni interessate dalla 02.03

Ricostruzione basata sui nomi, sui [testi delle tecnologie](../TGC_Timeline_1966/localisation/1966_SUP_technology.csv#L81), sui [testi delle invenzioni](../TGC_Timeline_1966/localisation/1966_other_tech.csv) e sulle progressioni in script. I tre file entrano nella storia della Timeline con [`c5ae7219a`](https://github.com/Dumcem/The-Grand-Combo/commit/c5ae7219aec87ba5c35388bc51bd9892fa4cb0dd). L'origine Git identifica l'importazione nel submod. Per i sei gradini con descrizioni generiche, titolo, scope e progressione sono la base dell'interpretazione. La tabella ricostruisce i benefici presenti al 02.03. La [scheda 02.06](#compensazioni-timeline-0206) registra i tre interventi successivi. L'applicazione è supportata salvo i limiti indicati. I valori sono quelli dichiarati nei dati, salvo le differenze esplicitate. Le 13 invenzioni coinvolte non costano punti ricerca direttamente. I costi riportati sono quelli nominali delle tecnologie, comprese le tecnologie che ne abilitano la scoperta. I vincoli sul gradino precedente in `ai_chance` sono pesi IA e vanno distinti dall'ordine della ricerca nell'area. Le nove tecnologie dichiarano `unciv_military = yes`, campo che il checkpoint Alice scarta. I fattori in `chance` modulano la scoperta e sono distinti dai requisiti in `limit`. La Timeline termina il 1º gennaio 1966, perciò l'acquisizione ordinaria delle tecnologie datate 1966 e l'uso delle invenzioni conseguenti non hanno una finestra utile prima del termine. Assegnazioni da storia o script vanno considerate a parte.

#### Tecnologie

| Definizione e progressione | Funzione ricostruita e beneficio effettivo prima e dopo | Ipotesi da autorizzare e conseguenze |
| --- | --- | --- |
| TD01–02 · `integrated_naval_command` · comando navale, 1956 / 60.000, dopo `globalized_fleet_command` (1939 / 43.600) | Comunicazioni e procedure comuni per flotte disperse. `navy_base.default_organisation +5` prosegue il livello precedente. Sblocca `integrated_task_forces` e `maritime_aerial_coordination`. Il blocco promesso dagli effetti resta senza equivalente. | Conservare il ruolo attuale. Valutare organizzazione per classe solo se emerge un bisogno di differenziare il comando. Un altro bonus generale si sommerebbe alla lunga serie di `+5`. |
| TD03 · `satellite_naval_coordination` · comando navale, 1964 / 70.000, dopo `integrated_naval_command` | Sorveglianza satellitare e coordinamento più rapido. Mantiene organizzazione `+5`, velocità `+0.5` e l'accesso a `real_time_fleet_tracking` e `coordinated_missile_screening`. Il beneficio di movimento distingue già il gradino. | Conservare il ruolo attuale. Altra velocità faciliterebbe anche inseguimento, fuga e trasporto. Un bonus di gittata cambierebbe il combattimento, con rischio di alias in Alice. |
| TD04–05 · `autonomous_fleet_doctrine` · comando navale, 1966 / 76.000, dopo `satellite_naval_coordination` | Automazione del comando, ritmo operativo e sopravvivenza. Mantiene organizzazione `+5` e accesso a `automated_convoy_routing` e `integrated_fleet_air_defense`. La ricompensa diretta ripete quella dei precedenti livelli di comando. | Valutare prima se il gradino è inteso come obiettivo finale o come strumento di gioco. Solo nel secondo caso ha senso valutare disponibilità e un beneficio distinto per classe. |
| TD06 · `fleet_replenishment_doctrine` · dottrina navale, 1950 / 56.000, dopo `global_fleet_doctrine` (1939 / 25.600) | Dal titolo si inferisce il sostegno prolungato delle flotte. La descrizione è generica. Nessun delta navale diretto. La ricerca abilita il suo `_program`, con `factory_output +0.01` nazionale e `chance.base = 2`. | Valutare `supply_range` nazionale come proxy di autonomia. Cambierebbe i confini della copertura per tutte le flotte e si sommerebbe alla serie tecnologica che già aumenta il raggio. 3.04 e Alice usano guardie e attrito diversi. |
| TD07 · `integrated_fleet_logistics` · dottrina navale, 1962 / 68.000, dopo `fleet_replenishment_doctrine` | Dal titolo si inferisce il coordinamento logistico. Nessun delta diretto e identico rendimento industriale condizionato del programma. | Consumi per cinque tipi approvati e applicati nel [02.06](#compensazioni-timeline-0206). |
| TD08 · `global_naval_readiness` · dottrina navale, 1966 / 76.000, dopo `integrated_fleet_logistics` | Dal titolo si inferisce la prontezza su più teatri. Nessun delta diretto e identico rendimento industriale condizionato del programma, oltre la finestra utile ordinaria. | Se si conferma un ruolo in partita, valutare organizzazione base per tipi dedicati. Migliora la tenuta in combattimento. Il recupero rapido e la disponibilità a fine campagna richiedono decisioni proprie. |
| TD09 · `modular_shipyard_layouts` · ingegneria navale, 1950 / 56.000, dopo `automated_naval_design` (1939 / 37.600) | L'interpretazione industriale viene dal nome. Il programma rende `factory_output +0.01` con `chance.base = 2`, come gli altri cinque. Nessun delta diretto su cantieri o flotte. | Valutare `build_time` per le classi pertinenti, sulla scia del gradino precedente. Ridurrebbe il tempo dei cantieri e cambierebbe il ritmo di spesa e sostituzione. Controllare accumulo e tempi minimi. |
| TD10 · `automated_damage_control` · ingegneria navale, 1962 / 68.000, dopo `modular_shipyard_layouts` | Il nome suggerisce contenimento del danno a bordo. Nessun delta diretto e stesso programma industriale. | Scafo per tre tipi approvato e applicato nel [02.06](#compensazioni-timeline-0206). |
| TD11 · `resilient_naval_systems` · ingegneria navale, 1966 / 76.000, dopo `automated_damage_control` | Il nome suggerisce ridondanza e continuità dei sistemi. Nessun delta diretto e stesso programma industriale, oltre la finestra utile ordinaria. | Se serve un ruolo giocabile, valutare organizzazione base per classi mirate. Rappresenterebbe la continuità operativa senza duplicare lo scafo, ma aumenterebbe comunque la tenuta. |

I sei gradini di dottrina e ingegneria erano già privi di un effetto navale diretto. I sei programmi sono ripetizioni funzionali per bonus e probabilità di base, con requisiti differenti. Le prime quattro tecnologie di questo gruppo hanno una finestra ordinaria potenziale per i programmi, le due del 1966 no. La ricompensa industriale è nazionale e differita. In Alice il modificatore scala il contributo dei lavoratori con istruzione superiore alla produzione e compare nelle stime economiche. Lo `0.01` dello script non equivale a un aumento uniforme dell’1% del prodotto effettivo in quel motore. L'intento navale resta aperto. È il punto prioritario della futura decisione. [Programmi navali](../TGC_Timeline_1966/inventions/NEW_navy_inventions.txt#L754) · [Produzione Alice](https://github.com/Dumcem/Project-Alice/blob/f126b642cff401e229765c1f29486eaa3ba0e616/src/economy/economy_production.cpp#L384-L404)

#### Invenzioni terrestri

| Definizione e legame | Funzione ricostruita e beneficio effettivo prima e dopo | Ipotesi da autorizzare e conseguenze |
| --- | --- | --- |
| TD16 · `helicopter_support` · `global_military_tactics` (1939 / 50.000), scoperta favorita da `military_aviation` e diffusione in guerra o da vicini | Supporto aereo alle forze terrestri. Rimangono `plane.support +0.5` e consumo `+0.1`, organizzazione terrestre `+2.5` e consumo `+0.05`. La ricompensa ha già un beneficio aereo e un costo logistico. | Conservare. Valutare supporto aereo mirato soltanto a fronte di una lacuna osservata, dato l'effetto sul danno dalla seconda linea e sulla domanda di rifornimento. |
| TD17 · `distributed_command_posts` · `decentralized_command_systems` (1956 / 60.000), guerra favorisce la scoperta | Continuità del comando sotto attacco. Rimane l'organizzazione terrestre `+2.5`. È un ruolo ancora leggibile. Il recupero di forza previsto non operava. | Conservare. Per un rinforzo selettivo servirebbe un contratto nuovo. La forma nazionale duplicata allargherebbe il beneficio, anche alla riparazione navale in Alice. |
| TD18 · `hardened_communications` · `electronic_warfare_systems` (1956 / 28.000), favorita da `battlefield_signal_jamming` | Comunicazioni protette sotto disturbo. Restano organizzazione terrestre `+2.5` e supporto `+0.5` ai carri, distinto dal disturbo elettronico. | Conservare. Altro supporto ai carri rafforzerebbe la seconda linea. Il morale nazionale si sommerebbe ai bonus dottrinali e raggiungerebbe anche le flotte in Alice. |
| TD19–20 · `secure_battle_networks` · `adaptive_battle_networks` (1964 / 70.000), favorita da `joint_operations_coordination` | Continuità del comando. Restano difesa `+1` a fanteria e guardia. È una ricompensa di protezione, con il maggior divario del gruppo rispetto ai due benefici logistici e di recupero dichiarati. | Organizzazione per fanteria e guardia approvata e applicata nel [02.06](#compensazioni-timeline-0206). |
| TD21 · `combined_theater_doctrine` · `integrated_battlefield_systems` (1966 / 76.000), guerra favorisce la scoperta | Coordinamento terra-aria e pressione prolungata. Restano organizzazione terrestre `+2.5`, consumo `-0.02` e supporto aereo `+0.5`. La combinazione copre già il ruolo entro i limiti della disponibilità. | Conservare gli effetti. La finestra di scoperta ha precedenza su una compensazione di recupero o su nuovi bonus di supporto. |

Il parser Alice del checkpoint tratta `default_organisation` come intero, con prefisso `2` per il token `2.5`. Questo limite preesistente vale per le quattro invenzioni della tabella che dichiarano `2.5`. Lasciare distinti il massimo organizzativo e la velocità di recupero è importante anche se si sceglie una compensazione condivisa.

#### Invenzioni navali

| Definizione e legame | Funzione ricostruita e beneficio effettivo prima e dopo | Ipotesi da autorizzare e conseguenze |
| --- | --- | --- |
| TD23 · `fleet_signal_standardization` · `global_fleet_doctrine` (1939 / 25.600), favorita da `global_fleet_coordination` e guerra | Segnalazione comune per coesione e blocco. Resta organizzazione navale `+1`, ripetuta in `layered_screening_doctrine`, la cui scoperta è favorita dalla standardizzazione. `global_fleet_coordination` offre invece fuoco navale. Il ruolo specifico di blocco resta aperto. | Conservare per ora. Valutare identità propria solo se la ripetizione pesa nella progressione. Velocità agevolerebbe lo schieramento con effetti su ogni movimento. |
| TD25 · `fleet_aircraft_carriers` · `mobile_capital_ships` (1929 / 40.000) e `converted_carriers` obbligatoria, abilitata a sua volta da `oil_driven_ships` e `military_aviation`. `sealift_doctrine` favorisce la scoperta | Passaggio dalle conversioni alle portaerei di flotta. Effetti sulla classe `gun_power/hull/supply_consumption/default_organisation = +3/+7/+0.1/+3`, più forza massima `+7` solo in 3.04. Il peso dichiarato `+7.0` era inerte. | Conservare la differenziazione dalla conversione. Se la divergenza di capacità diventa sostanziale, valutare il supporto fedele nel motore Alice. |
| TD27 · `supercarriers` · `supercarrier_ships` (1950 / 50.000), penalità di scoperta senza `fleet_aircraft_carriers` | Salto di dimensione e capacità. Statistiche comuni nello stesso ordine `+4/+10/+0.2/+4`, più forza massima `+10` solo in 3.04. Il peso dichiarato `+10.0` era inerte. La scoperta favorisce `maritime_aerial_coordination`. | Conservare il salto già espresso dallo scafo e dal costo logistico. Altro scafo per compensare Alice rafforzerebbe anche resistenza e scelta IA. |
| TD29 · `advanced_supercarriers` · stesso requisito tecnologico, penalità senza `supercarriers` | Crescita e complessità successive. Statistiche comuni `+3/+7/+0.2/+4`, più forza massima `+8` solo in 3.04. Il peso dichiarato `+8.0` era inerte. | Conservare l'incremento intermedio. Prima di introdurre un'altra statistica chiarire quale ruolo dovrebbe distinguerlo dalla generazione successiva e come si sommano le scoperte. |
| TD31 · `monstrous_supercarriers` · stesso requisito tecnologico, penalità senza `advanced_supercarriers` | Culmine dimensionale della classe. Statistiche comuni `+3/+6/+0.2/+3`, più forza massima `+8` solo in 3.04. Il peso dichiarato `+7.0` era inerte. È un altro incremento cumulativo della stessa classe. | Conservare. Qualsiasi ulteriore compensazione navale deve considerare la somma dei quattro gradini, le riparazioni e i costi della flotta. |
| TD32 · `maritime_aerial_coordination` · `integrated_naval_command` (1956 / 60.000), favorita da `supercarriers` e guerra | Condivisione di dati aereo-navali, descritta anche come vantaggio di blocco. Restano potenza di fuoco `+1` alla portaerei e scafo `+1` al raider. È complementare alle statistiche di altre classi in `integrated_task_forces`. | Conservare il ruolo di cooperazione e rinviare la componente di blocco. Ulteriore fuoco aumenterebbe il danno anche senza blocco. |
| TD33 · `real_time_fleet_tracking` · `satellite_naval_coordination` (1964 / 70.000), favorita da TD32 | Sorveglianza, instradamento e intercettazione. Restano velocità `+1` agli incrociatori e il token `reconnaissance +1` sulla portaerei. In Alice questo token incrementa la gittata. In 3.04 la ricognizione è un campo distinto e manca una prova del beneficio navale. | Conservare il movimento e riesaminare la divergenza del sensore prima di aggiungere potenza. Ulteriore velocità si somma sia alla ricerca sia a TD34. |
| TD34 · `automated_convoy_routing` · `autonomous_fleet_doctrine` (1966 / 76.000), favorita da TD33 | Efficienza delle rotte ed esposizione ridotta. Restano velocità `+1` agli incrociatori e `reconnaissance +1` ai sommergibili, con lo stesso limite di semantica navale di TD33. Il movimento ripete TD33 sugli incrociatori senza rappresentare la protezione dei convogli. | Se si conferma la rilevanza in campagna, valutare autonomia per la flotta o costo di mantenimento per tipi pertinenti. Questi strumenti agiscono su navigazione o consumi militari, con effetti oltre le rotte commerciali. |

Per le portaerei il peso potrebbe avere rappresentato una preferenza o un valore relativo della classe. Le descrizioni e gli incrementi di scafo e forza sostengono l'interpretazione di capacità crescente. Il destinatario del peso resta indeterminato. Anche con Alice le quattro invenzioni migliorano la classe attraverso effetti direttamente supportati, mentre il divario di capacità rimane esplicito. Le alternative sopra sono ipotesi e non assegnano valori da adottare. [Contratto del campo condiviso in Alice](https://github.com/Dumcem/Project-Alice/blob/f126b642cff401e229765c1f29486eaa3ba0e616/src/military/military.cpp#L8846-L8885)

### Compensazioni Timeline 02.06

**Implementate localmente · Verifica statica e deterministica · Solo Timeline.** Le dieci assegnazioni approvate aggiungono ricompense nuove. Le rimozioni del 02.03 sono preservate. La base Git è `a62b8c0de`. Le due tecnologie navali vengono dal completamento `9f1960aaa` del 5 aprile 2026. `secure_battle_networks` viene da `f926c9924` del 4 aprile. [Completamento dell'albero](https://github.com/Dumcem/The-Grand-Combo/commit/9f1960aaaadccf1e0390a4aa81ffe524fe33ebf6) · [Integrazione terrestre](https://github.com/Dumcem/The-Grand-Combo/commit/f926c9924f70cabbf18d1f681883d55fdcab43a6)

| Definizione | Modifica autorizzata | Riscontro |
| --- | --- | --- |
| `integrated_fleet_logistics` | `supply_consumption = -0.05` per `cruiser`, `battleship`, `dreadnought`, `aircraftcarrier` e `steam_transport`. | Gestione dei rifornimenti. Con la ricerca navale fino al 1962, prima delle invenzioni, il coefficiente per tipo passa da 3,35 a 3,30 per quattro tipi e da 3,90 a 3,85 per la portaerei. A paniere e forza costanti, nel caso Alice senza modificatore nazionale, il fabbisogno diminuisce rispettivamente dell'1,49% e dell'1,28%. Il delta è additivo e si confronta con il `+0.20` generale già presente in `global_fleet_doctrine`. |
| `automated_damage_control` | `hull = 2` per `cruiser`, `battleship` e `dreadnought`. | Contenimento del danno in combattimento. Nello stesso riferimento lo scafo passa da 50/70/80 a 52/72/82. A parità degli altri fattori, il termine inverso dello scafo nel danno Alice diminuisce di circa 3,85%/2,78%/2,44%. Forza massima, riparazione e progressione della portaerei mantengono i loro contratti. |
| `secure_battle_networks` | `default_organisation = 1` per `infantry` e `guard`, mantenendo `defence = 1`. | Coesione delle due formazioni. Con la ricerca terrestre fino al 1964, l'organizzazione per tipo è 124. Con l'invenzione diventa 125. Con `joint_operations_coordination` il confronto prima/dopo è 126,5 → 127,5 in 3.04 e 126 → 127 in Alice, prima dei moltiplicatori nazionali e del comandante. La seconda invenzione conserva il vantaggio generale e le funzioni di supporto. |

**Contratti dei motori.** Il merge 3.04 a `0x005BD930` somma i campi per tipo. Consumo `+0xC4` letto a `0x005C909D`, scafo `+0x244` letto in combattimento a `0x005979E6` e `0x00597CC2`, organizzazione `+0xB4` a `0x005BFFB4`. Il percorso Loader conserva gli stessi dati effettivi. Alice `f126b642` applica i delta e usa i campi nel fabbisogno, nel danno e nel massimo organizzativo. L'entità della spesa e l'esito di un combattimento dipendono anche dallo stato della simulazione. [Grammatica Alice](https://github.com/Dumcem/Project-Alice/blob/f126b642cff401e229765c1f29486eaa3ba0e616/src/parsing/parser_defs.txt#L913-L943) · [Dati e consumatori militari](https://github.com/Dumcem/Project-Alice/blob/f126b642cff401e229765c1f29486eaa3ba0e616/src/military/military.cpp)

**Selezione navale.** Il comparatore delle navi leggere usa velocità, fuoco e poi scafo. Quello delle navi pesanti usa fuoco, scafo e poi attacco siluri. Entrambi leggono le statistiche effettive per tipi con evasione positiva e altrimenti usano la definizione base. Il riferimento 1962 mantiene l'ordine in entrambe le categorie. L'incrociatore ottiene uno spareggio migliore a parità di velocità e fuoco, mentre corazzata e dreadnought hanno evasione zero nel riferimento. Il punteggio delle navi capitali in servizio usa comunque lo scafo effettivo e cresce a parità di fuoco. La scelta in campagna dipende anche dalle invenzioni e dalla costruibilità. [Comparatori Alice](https://github.com/Dumcem/Project-Alice/blob/f126b642cff401e229765c1f29486eaa3ba0e616/src/military/military.cpp#L278-L313) · [Punteggio navi capitali](https://github.com/Dumcem/Project-Alice/blob/f126b642cff401e229765c1f29486eaa3ba0e616/src/military/military.cpp#L1508-L1529)

**Audit e drift.** Il solo nuovo WARN dell'audit è il `-0.05` cumulativo del consumo del dreadnought contro la soglia storica non validata `-0.04`. Il drift inverso segnala sette aggiunte dall'aspetto generico. L'inventario le attribuisce esclusivamente a `integrated_fleet_logistics` e `automated_damage_control`, tecnologie assenti in Core. Trasferirle cambierebbe la progressione Core senza il loro requisito Timeline. Il controllo 02.11 classifica le righe per definizione e passa in entrambe le direzioni con `--fail-on-warn`. [Riconciliazione 02.11](#reconciliation-timeline-0211)

### Prerequisiti e orizzonte terminale della Timeline

**Continuità risolta · 03.02.** Le 25 aree Timeline hanno 12 livelli contigui. Il [contratto di ricerca](../TGC/docs/1966_balance_audit.md#timeline-research-continuity) distingue i controlli all’avvio dalle acquisizioni fuori sequenza e documenta gli effetti sulla civilizzazione. Il validator sorveglia i rientri. I premi per raggio e tempi di costruzione restano sospesi insieme ai premi di `global_naval_readiness` e `resilient_naval_systems`.

<a id="technology-research-ai"></a>

**Valutazione conclusa · 03.03–03.04 · Scelte IA.** Mantenere il [selettore autonomo del checkpoint adottato](https://github.com/Dumcem/Project-Alice/blob/2937c7168f2fedbd24a434a9dd9f3b8ee0020e49/src/ai/ai_campaign.cpp#L117-L256), senza ripristinare `ai_chance` o introdurre workaround TGC. La [manutenzione Alice](https://github.com/Dumcem/Project-Alice/blob/tgc/docs/tgc_fork_maintenance.md#technology-research-and-ai-selection) distingue la motivazione progettuale documentata dalle questioni di copertura dei trigger. In Victoria II 3.04 il percorso statico `0085994E → 0056BC50` applica i pesi autoriali e `00859C40–77` esclude i risultati non positivi. Alice conserva il campo ma decide autonomamente. La differenza da sola non dimostra un difetto.

**Evidenza.** 169.472 selezioni reali Alice, 810 asserzioni superate. Harness Debug con selettore identico all’adottato, classifica C++ e fixture Core 02.12 e Timeline 03.02. Le probabilità 3.04 derivano dal modello ricostruito dal binario a parità di candidati, con costi e trigger valutati tramite Alice, incluso il limite di `big_producer`. Nessuna estrazione nativa misurata.

- A pari benefici diretti, dimezzare il costo di un progetto lo rende l’unico completabile entro 30.000 RP. Alice lo sceglie nell’86,57% di 4.096 prove contro il 66,67% del modello. A pari costo decuplicare il bonus produttivo lascia entrambi vicini al 50%.
- Nelle coppie controllate senza porti né flotta, Alice sceglie un beneficio esclusivamente navale 111 volte su 2.048 per i velieri e 201 su 2.048 per le portaerei. Il veto autoriale risolve solo il primo caso. Gli script possono aggiungere informazioni su flotta, risorse, liquidità, geografia, identità nazionale e dipendenze fra rami. Nei campioni iniziali Core e Timeline rispettare tutti gli zeri avrebbe cambiato 5 scelte su 43.008.
- Nelle 21 nazioni iniziali Timeline l’esercito assorbe in media il 66,47% delle scelte Alice. Moltiplicare integralmente i punteggi per i pesi autoriali aumenta la quota media del singolo progetto favorito dal 55,81% al 69,21%. Si rischia di amplificare priorità già presenti.

La sensibilità al costo e la qualità variabile delle indicazioni autoriali motivano la decisione. Nessuna superiorità generale o migliore simulazione di campagna dimostrata. Restano da valutare, se la Direzione ne stabilirà la priorità nella revisione IA e di bilanciamento, l’utilità dei benefici per la singola nazione, in particolare di quelli esclusivamente navali, l’entità dei bonus, le invenzioni e gli sblocchi successivi ignorati dal selettore e l’eventuale eccesso di concentrazione militare. Nessun nuovo intervento autorizzato.

**Orizzonte della Timeline deliberato · Qualificazione aperta · P2.** Il mandato 04 adotta il traguardo del 1976, con prosecuzione libera entro le capacità del motore. Il 1966 resta l'ultima coorte tecnologica. Il vecchio termine al 1º gennaio 1966 lasciava 25 tecnologie terminali e complessivamente 55 definizioni senza finestra d'uso ordinaria nel modello storico. Le finestre del 1971 e del 1976 concedono rispettivamente cinque e dieci anni alla coorte terminale. Si è scelto il 1976 per lasciare più tempo alla ricerca selettiva e alle scoperte con prerequisiti, preservando la libertà di proseguire. Il precedente pre-Git terminava nel 1956 con tecnologie fino al 1945. Il termine 1966 risale a [d4c61f653](https://github.com/Dumcem/The-Grand-Combo/commit/d4c61f653c10ab35cc130f34797ff16c0002752b). Le 25 tecnologie del 1966 risalgono a `9f1960aaa` e sono passate alla Timeline in `c5ae7219a`. [Contratto](../TGC_Timeline_1966/docs/manifest_1966_timeline.md#campaign-recaps) · [Dati e modelli](../TGC/docs/1966_balance_audit.md#effective-campaign-horizon)

| Questione residua | Evidenza, impatto e riesame |
|---|---|
| Calendario Alice · P2 | Limite fisico confermato al 5 giugno 2015 con origine 1836. Su sviluppo, avanzamento e scadenze dei modificatori verificati in fixture. Eventi differiti, timeout ordinari, elezioni, sanzioni, tregue, trattati, disarmo, stato di bancarotta, movimenti e arrivi restano esposti vicino al limite secondo operazione e durata. Distinguere riproduzioni della somma e raggiungibilità effettiva di ogni percorso. Riesaminare prima di qualificare un orizzonte successivo che tocchi queste soglie. [Censimento Alice](https://github.com/Dumcem/Project-Alice/blob/tgc/docs/tgc_fork_maintenance.md#relative-calendar-and-timed-modifiers) |
| Conclusione Alice · P2 | Fixture native verificano data, nazione, rango, prestigio, industria, militare e totale. Il candidato 04.10 supera in inglese i due automatismi, l'annullamento, il richiamo del 1936 e la conclusione da Timeline. Il salvataggio ripristina il riepilogo senza la conferma. Resta aperto il trasporto di rete reale. |
| Riepiloghi x86 · verifica residua | [04.11.2](deployment/runtime_lab_matrix.md#04112--riepiloghi-manuali-x86) ritira gli automatismi x86 e i blocchi pendenti. La decisione apre direttamente un evento informativo. Richieste ripetute possono aprire più finestre. Loader 1976 supera richiamo e prosecuzione. Su 3.04 deployment e avvio riusciti, prova GUI 1936 da completare alla futura adozione. Gli automatismi Alice restano negli override dedicati. |
| Salvataggi · P2 | I layout Alice 195/47 sono conservati. Cache di scenario e salvataggi precedenti dipendono da tabelle evento, dati effettivi e checksum. Nessuna migrazione di evento 55, scadenze già avvolte o accrediti RP/LP pregressi. In 04.10 il valore militare del Regno Unito passa da 252 a 209 alla riapertura di pending.bin prima di riprendere la simulazione. Isolare la ricostruzione delle statistiche a parità di data, prima e dopo il primo tick, e confrontare con una fixture senza salto temporale prima di accettare la fedeltà dei risultati dopo un caricamento. |
| Interfaccia Alice · P2 | Nel guest it-IT è assente dal selettore anche se alice.csv è installato. Manca locale.txt. Valutare la registrazione e il fallback dei testi prima di qualificare la lingua. Verificare anche la sovrapposizione delle icone sul titolo e la visibilità dei flag con tooltip dettagliati. |
| Previsione della ricerca · P3 | Stima condizionale Alice su riserve, accrediti e costi per anno. Arrotondamenti progressivi, future variazioni e spese possono spostare la data. Il costo corretto si applica al prossimo controllo delle ricerche già in corso. |
| Lavoro progettuale rinviato · P2 | Riesaminare prezzi e coorti terminali, prerequisiti, finestre delle invenzioni, progressione ferroviaria e ruolo/accesso delle classi navali dopo la qualificazione tecnica, negli incarichi di bilanciamento dedicati. |

[Qualificazione del mandato 04](deployment/runtime_lab_matrix.md#qualificazione-finale-del-mandato-04)

<a id="technology-review"></a>

### Revisione tecnologica per famiglia

Triage statico 05.01–05.03 sulla [baseline e sulle composizioni censite](../TGC/docs/1966_balance_audit.md#conditional-research-paths). Le gravità indicano l'impatto potenziale sulla revisione. Seguire [05-D04](technology_design.md#05-d04--ordine-dei-lavori) e riesaminare le ipotesi prima di proporre correzioni.

| Stato e perimetro | Evidenza, impatto e condizione di ripresa |
|---|---|
| Divergenza tecnica alta · Timeline, edifici provinciali | [Contratto Alice e confronto Steam](https://github.com/Dumcem/Project-Alice/blob/tgc/docs/tgc_fork_maintenance.md#technology-capacity-and-provincial-building-levels). In 3.04 la costruzione controlla anche il tetto della definizione. L'accumulo nazionale oltre 8 resta da qualificare. Alice può esporre ferrovie 9–12 con conseguenze su produzione e mobilità da misurare. Prima della taratura verificare gli incrementi di tecnologie e invenzioni, penalità locali, ordine e completamento a cavallo di 8. |
| Lacune grafiche confermate staticamente · Media · Timeline | Le strisce estese arrivano a 8, senza fotogrammi ferroviari 9–12. Le fasce dei modelli Alice di forti e basi si fermano a 6. Resa effettiva non osservata. Controllare separatamente interfaccia e mappa ai livelli di confine, incluse basi con e senza flotta, quando si qualifica la progressione. |
| Rischio statico medio · Timeline, entrambi i motori | In [country_technology.gui](../TGC_Timeline_1966/interface/country_technology.gui#L421-L437) la riga di 20 px può sovrapporre pulsanti con grafica alta 30 px. Verificare visivamente e con hit test righe adiacenti, ultima riga e aree cliccabili prima di cambiare geometria o livelli. |
| Rischio statico alto · Timeline Alice | Dopo 06.06 restano 44 posizioni per invenzioni. Prima di ampliare il catalogo contare le definizioni effettive e controllare ID, riferimenti, scenario e compatibilità dei salvataggi secondo il contratto Alice sopra indicato. Nessuno sforamento attuale. |
| Ipotesi progettuale media · Timeline | Dopo la revisione dei dodici programmi culturali restano 40 invenzioni con suffisso `_program`, base 2 e `factory_output = 0.01` legate a tecnologie diverse. `integrated_theater_logistics` e `strategic_sensor_fusion` coincidono negli effetti diretti, come i finali di `tech_power` e `mechanization`. Verificare identità, sblocchi e cumulo prima di conservare o differenziare ciascuna progressione. Intento originario da documentare. |
| Lacuna confermata bassa · Timeline | Per le 21 tecnologie aggiunte anteriori al 1936 ancora prive di descrizione dopo 06.06, fra cui `experimental_radar` e `hydropower`, il censimento trova il nome ma nessuna chiave `_desc` nelle localizzazioni effettive esaminate. Verificare fallback e testo visualizzato per lingua alla revisione narrativa della famiglia. |
| Alta · Università | [06-U](culture_design.md#06-u). Nel runtime adottato mancano modificatore e unicità. Il candidato estende 6200 con 6204. Alla prossima verifica integrata distinguere il payload nativo dai marcatori, controllare le sedi preesistenti, i cantieri, il pagamento e le code Loader. Riesaminare i costi provvisori in armonizzazione. [Immagini tecnologiche](culture_design.md#06-g--immagini-tecnologiche) verificate staticamente in 06.11. Restano da riesaminare le icone. Industria riprenda merci, infrastrutture, catena quantistica e output. Commercio verifichi mercati, costi, amministrazione e sostenibilità. Esercito e Marina riesaminino esperienza, rinforzi e basi ereditate. Armonizzazione confronti prezzi tecnologici, capacità scientifica e rendimento universitario. |
| Evidenza parziale media · Cultura | [06-V](culture_design.md#06-v). Qualificare quantizzazione educativa e accessibilità, applicazione dei campi politici in 3.04, esperienza e rinforzi. Al checkpoint integrato verificare risoluzione e visualizzazione delle invenzioni dopo la disambiguazione, poi riesaminare i cumuli con le famiglie interessate. |
| Divergenza possibile media · Timeline | In `composite_armor_doctrine` e `hardened_armored_formations` il blocco `tank` scrive `defence = 1` poi `hull = 4`. Alice conserva 4. Qualificare precedenza e accumulo 3.04 prima di valutare il premio. [Semantica applicata](../TGC/docs/1966_balance_audit.md#raw-values-versus-engine-applied-values) |
| Discontinuità confermata, impatto aperto · Media · Timeline | In `economic_thought_and_critique` due livelli datano 1920 e il costo nominale scende da 70.000 per `development_economics` a 68.000 per `macro_stabilization_frameworks`. Confrontare vantaggio marginale, sconti e tempo residuo insieme alle coorti terminali prima di decidere la curva. |
| Accessibilità non qualificata · Alta · Timeline | Il percorso di `converted_carriers` dipende da ricerca navale e invenzione aeronautica. Verificare percorsi IA e giocatore fino a porto idoneo, materiali, coda e servizio entro il 1976. Estendere alle altre unità avanzate e infrastrutture. Riprendere con [NAVAL_TIMING](#naval_timing--costruzione-e-logistica-navale) e [NAVAL_AI](#naval_ai--selezione-refit-e-ruolo-delle-portaerei). |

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

**Target.** Victoria II 3.04 e Alice Dumcem [`2937c716`](https://github.com/Dumcem/Project-Alice/commit/2937c7168f2fedbd24a434a9dd9f3b8ee0020e49), tag `tgc-checkpoint-2026-12-10`, scenario 195 e save 47. Le prove su `f126b642` riguardano il checkpoint precedente (scenario 193). Alice ufficiale 1.3.0 resta una fonte storica. L'[identità e i contratti del checkpoint](https://github.com/Dumcem/Project-Alice/blob/tgc/docs/tgc_fork_maintenance.md#adopted-runtime-and-qualified-package) distinguono il codice adottato dal ramo motore consolidato e dai contributi autonomi. Lo [stato delle installazioni](deployment/local_deployment.md#operational-installations) è distinto dai contenuti di Git e dalle [qualifiche del laboratorio](deployment/runtime_lab_matrix.md#qualifiche-completate).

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

**Aperta · Media · P3 · Entrambe le composizioni Alice.** [LAB.01](deployment/runtime_lab_operations.md#lab01) allinea profili, cataloghi, pacchetto e maschere. [Riscontri e limiti](deployment/runtime_lab_matrix.md#lab01). Al prossimo checkpoint pertinente verificare nei due guest separati avvio del worker Python, ammissione, ricevute di deployment, generazione, export progressivo e caricamento distinto. Confrontare con la ricetta esplicita e verificare la ripresa dopo interruzione prima di promuovere il flusso. Il rischio residuo è attribuire un risultato al profilo errato o perdere il delta in transito.

<a name="questioni-rinviate"></a>

## Bilanciamento e compatibilità residua

### NAVAL_TIMING — Costruzione e logistica navale

**Rinviata · Media · P2 · Entrambe.** In Dumcem la #2324 rimuove il minimo legato alla data di accodamento. Il tempo nazionale moltiplicato per il fattore globale regola approvvigionamento e giorni di progresso richiesti. Avanza la testa della coda a porto controllato e il completamento richiede il paniere. La durata può cambiare durante i lavori. In 3.04 la durata è programmata all'accodamento, con contributi nazionali e provinciali. Restano aperti i nomi script dei due slot nativi, avanzamento della coda e capacità produttiva effettiva. Prima della taratura, preservare la positività e verificare progressione, carenze e velocità di coda nei due motori. [Curva provvisoria e consumatori](../TGC/docs/1966_balance_audit.md#provisional-transport-production-curve) · [PR #2324](https://github.com/schombert/Project-Alice/pull/2324)

<a name="alice-naval-ai-review-2367"></a>

### NAVAL_AI — Selezione, refit e ruolo delle portaerei

**Aperta per la simulazione · Alta nelle condizioni di ricerca documentate · P2 · Entrambe, portaerei in Timeline.** Il checkpoint adottato prova una classe costruibile per categoria e tiene conto di porto, coda e tetto per classe nel comando, mantenendo ranking per scafo. A parità di accesso la portaerei con scafo 65 perde contro le classi con 70 e 80. Il refit segue criteri diversi. Il tetto per classe, l'ammissibilità per budget e la penalità globale di rifornimento sono distinti. Attribuire varietà delle flotte, attrito, dismissione e sostenibilità richiede evidenza propria. Riprendere dopo aver definito il ruolo delle categorie, verificato i consumatori del checkpoint e confrontato Victoria II 3.04. Il checkpoint adottato `2937c716` comprende il fallback della [PR #2367](https://github.com/schombert/Project-Alice/pull/2367) a `c8e7acdb`. La cache delle preferenze nazionali per scafo base (`f428a07c`) è validata sul ramo consolidato `tgc` a `ba4e9472`. L’installazione operativa resta a `f126b642`. [Provenienza e interazioni nel motore](https://github.com/Dumcem/Project-Alice/blob/tgc/docs/tgc_fork_maintenance.md#naval-ai-selection) · [Limiti del modello di audit](../TGC/docs/1966_balance_audit.md#alice-naval-ai-selection-diagnostics)

### ALICE_REMAINING — Consumatori dei campi unità

**Aperta · Media · P2 · Entrambe.** Il checkpoint applica `limit_per_port` per classe, sui porti idonei, navi e ordini pendenti. L'audit 02.11 distingue il tetto per classe nel checkpoint adottato e nel candidato dal modello storico 1.3.0. Restano aperti `priority` (precedenza dello sprite almeno in 3.04), UNIT_WEIGHT e gli altri campi elencati in [Ricerca, economia e unità](#ricerca-economia-e-unità). [Valori effettivi nei motori](../TGC/docs/1966_balance_audit.md#raw-values-versus-engine-applied-values)

<a id="balance--bilanciamento-18361966"></a>

### BALANCE — Bilanciamento fino al 1976 e prosecuzione

**Aperta · Gravità da stimare · P2 · Entrambe.** Rivedere le soglie ereditate, i ruoli, le finestre di ricerca e le misure di progressione, infrastrutture, logistica e portaerei. Il modello attuale normalizza la disciplina terrestre e la precedenza delle definizioni adiacenti di Alice. Vedi la [revisione per famiglia](#technology-review). Le proiezioni per profilo e i valori numerici diagnostici hanno limiti propri. Stabilire obiettivi misurabili per una famiglia prima di cambiare i valori applicati. [Contratto e limiti dell'auditor](../TGC/docs/1966_balance_audit.md#legacy-normative-contract)

### CRASH_1949 — Arresto di campagna

**Rinviata · Alta · Blocco condizionale · P1.** Il rapporto storico colloca un arresto a fine aprile 1949. Non è stato identificato un salvataggio, un giorno preciso o un evento causale. Riprendere solo con decisione esplicita, motore, revisione, profilo e salvataggio o traccia a ridosso del guasto. [Vincoli per le prove di campagna](../AGENTS.md#runtime-verification-policy)

<a name="scenario_checksum"></a>

### SCENARIO_CHECKSUM — Digest, cache e caricamento

**Rinviata · Gravità da stimare · Alice · Entrambe.** Il digest a monte copre DataContainer. Campi handwritten non locali, fra cui la tabella degli ID canale e il limite navale serializzato, possono differire a digest uguale. I numeri di scenario/save invariati a cavallo della #2362 non garantiscono la conservazione dei valori dei campi cambiati. Versione scenario, checksum del save e compatibilità multiplayer sono controlli distinti. Usare gli stessi dati scenario in multiplayer e rigenerare le cache se cambia la semantica dei dati. Riaprire con una decisione che dipenda dalla compatibilità o dal multiplayer, una differenza riproducibile e ambito esplicito per digest multipiattaforma e campi non locali. [Schema, revisione #2363 e fixture](https://github.com/Dumcem/Project-Alice/blob/tgc/docs/tgc_fork_maintenance.md#scenario-and-save-compatibility)

## Verifiche runtime

La [matrice del laboratorio](deployment/runtime_lab_matrix.md) conserva qualifiche, sessioni e limiti. Le installazioni operative si verificano tramite ricevute e confronti in sola lettura. Prima di ogni prova in partita applicare il criterio vincolante di [AGENTS.md](../AGENTS.md#runtime-verification-policy) e del Project Hub.

### Diagnostica del checkpoint adottato

**TIMELINE_DIAGNOSTICS · Risolta sul checkpoint adottato e sulla baseline TGC 02.12.** La qualifica Dumcem a TGC `0bf8f38b0` e Alice `f126b642` ha registrato zero errori non fatali per Core e 34 per Timeline, con 320 avvisi per composizione. Le 25 rimozioni 02.03 partono da TGC `a62b8c0de`, con gli stessi tre sorgenti della qualifica. L'inventario indipendente conserva tutte le definizioni e le nove occorrenze residue. TD32, TD33 e TD34 corrispondono rispettivamente a `maritime_aerial_coordination`, `real_time_fleet_tracking` e `automated_convoy_routing`. Le righe di baseline 691, 708 e 739 nel file delle invenzioni navali e le firme di log confermano i tre identificatori.

### Riconciliazione implementativa 02.11

<a name="reconciliation-timeline-0211"></a>

| Firme | Esito implementativo |
| --- | --- |
| TD01, TD03–04, TD06–11 (9) | Rimossi gli effetti inerti di organizzazione navale. TD07 e TD10 hanno ricevuto le compensazioni 02.06. |
| TD02, TD05, TD23, TD32–34 (6) | Rimossi gli effetti inerti di blocco. TD32–34 erano a livello dell'effetto dell'invenzione e sfuggivano al conteggio per proprietà unità. |
| TD16, TD18–19, TD21 (4) e TD17, TD20 (2) | Rimossi morale e rinforzo annidati inerti. La compensazione 02.06 di `secure_battle_networks` copre l'intento di TD19–20. |
| TD25, TD27, TD29, TD31 (4) | Rimossi i delta di peso della portaerei privi di merge. |
| TD12–TD15 (4) | Panieri preservati. Funzionanti in 3.04 e implementati nel candidato 02.07–02.08. |
| TD24, TD26, TD28, TD30 (4) | Delta di forza preservati. Funzionanti in 3.04 e implementati nel candidato 02.09. |
| TD22 (1) | Adeguata la ricompensa di `supertankers` con attrito nazionale. In Alice serve la correzione candidata 02.10. |

**Qualifica 02.12 verificata e consolidata localmente.** I due scenari Alice 195 sono stati generati e caricati separatamente. La Timeline ha zero errori e tutte le 34 firme originarie risultano assenti. Nei due profili le 320 firme degli avvisi coincidono con la qualifica OOB, tenendo conto dei due percorsi con radice diversa. Le 22 conversioni di organizzazione del validator restano un insieme statico distinto. I rami locali `master` (TGC) e `tgc` (Alice) includono per fast-forward le revisioni qualificate e i relativi commit documentali. Il checkpoint `2937c7168f2fedbd24a434a9dd9f3b8ee0020e49` è adottato dal 10 dicembre 2026 con il tag `tgc-checkpoint-2026-12-10`. La revisione TGC `7276026ca9f25f612253df70adacccb4ed331749` e il checkpoint adottato hanno gli stessi Git tree delle revisioni qualificate 02.12. Il successivo deployment operativo richiede autorizzazione, piano e verifica. Le installazioni Alice continuano a usare `f126b642`. [Risultati statici e regressioni](../TGC/docs/1966_extension_validator.md#0211-reconciliation) · [Matrice e ricevute](deployment/runtime_lab_matrix.md#candidato-timeline-0212)

**Evidenze riutilizzate e nuove.** Le impronte dei due binari di test e dei quattro binari Alice 02.10 autorizzano il riuso dei 78 casi Catch2, 2.434 asserzioni e 78 CTest per configurazione. Il replay OOB del 02.12 ha superato 18.220 asserzioni a ripetizione in Debug e Release. La fixture integrativa di attrito ha superato due casi e 80 asserzioni, comprese rimozione e ricostruzione del fattore completo. La graduatoria informativa dell'audit riporta due WARN sulla velocità della portaerei anche con l'audit 02.06 riprodotto. Il conteggio sei del rendiconto era errato per quella graduatoria. Le sei sovrapposizioni degli intervalli restano INFO. La verifica di scenario e le fixture lasciano aperti campagna, parità completa 3.04 e bilanciamento.

**Candidature upstream.** UNIT_BASKET, UNIT_STRENGTH e attrito nazionale sono miglioramenti generici del motore. Valutare contributi separati dopo la qualifica e il confronto con lo sviluppo upstream. I panieri richiedono copertura dei consumatori, la forza richiede una decisione esplicita sul contratto prudenziale e l'attrito si presta a un contributo circoscritto al consumatore geografico. Le rimozioni e compensazioni TGC sono specifiche della Timeline del fork.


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
