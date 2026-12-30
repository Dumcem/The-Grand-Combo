# Matrice delle verifiche runtime

[Confine e ammissione](runtime_lab.md) · [Operazioni e archivio](runtime_lab_operations.md) · [Questioni aperte](../rebaseline_backlog.md#verifiche-runtime)

La matrice identifica le verifiche riutilizzabili, il loro perimetro e le
ricevute. I target supportati sono Victoria II 3.04 e il checkpoint adottato
di Dumcem [c11e519f](#0715b), adottato in 07.15c con tag
`tgc-checkpoint-2026-12-30`. Le indicazioni di adozione nelle prove precedenti
si riferiscono alla data della prova. Le qualifiche valgono per motore, composizione e revisione
indicati. Lo stato delle copie in uso è nel
[registro del deployment operativo](local_deployment.md#operational-installations).

## Fixture condivise

| Fixture | Preparazione e riuso |
| --- | --- |
| Nuova partita | Inizio 1836 in pausa. Una base per motore e profilo, con scenario Alice ottenuto dal deployment verificato. |
| Salvataggi sintetici esistenti | Le fixture identificate nelle qualifiche includono ricetta, data, revisione, manifest e impronte. Lavorare su una copia. |
| Eventi pendenti | Derivazioni con un evento effettivamente accodato o un popup aperto. Conservare una copia prima dell'accodamento, una in attesa e una dopo la risposta. La console può aiutare a diagnosticare gli effetti di una scelta. Per verificare il dispatch usare il percorso effettivo. |
| Territorio e diplomazia | Proprietà divisa, soggetti e sfere controllabili, con mappa e tag annotati. Per Yinxu, Petrograd, Gold Rush e Anatolia preservare le precondizioni del caso. |
| Guerra e pace | Due guerre con belligeranti, leader, province e pace bilaterale o generale registrati. Derivare copie distinte per TEX/MEX, USS e Loader, con flag iniziali idonei. |
| Economia | Checkpoint gemelli a parità di POP, cassa, data, prezzi, velocità e servizi attivi. Per ingaggio e Loader fissare le condizioni di addebito e registrare i valori osservati. |

Le copie diagnostiche di salvataggi storici sono facoltative e richiedono
provenienza e, per Alice, scenario compatibile. Applicare i
[controlli di identità e riuso](runtime_lab_operations.md#riuso-delle-fixture-e-cache-storica-alice-130).

## Criterio di necessità delle prove live

Seguire la [politica di verifica](../../AGENTS.md#runtime-verification-policy)
e il vincolo sulle campagne nel Project Hub. Prima di ogni prova live,
registrare la domanda tecnica, le verifiche statiche e deterministiche
già esaurite, perché occorre il motore, la decisione che dipende dall'esito
e la prova minima per profili e interazioni. Se manca un presupposto,
lasciare la prova sospesa e registrare il limite dell'evidenza.

## Qualifiche completate

### Victoria II e Loader

Le quattro qualifiche usano i file TGC da `3c3be0d63138e3c9ddaef5ca3d2d04a40d3e98c3`,
Victoria II 3.04 x86 e guest distinti con WARP, vGPU disattivata e rete
offline. Hanno verificato il deployment, l'avvio in finestra, l'avanzamento
dell'Impero russo al 3 gennaio 1836, il salvataggio e la riapertura in un
nuovo processo. I due profili Loader includono il bundle 3.0.0, l'avvio
di entrambi i plugin e la generazione di CB e cache nei percorsi privati.
I controlli hanno trovato invariati i 105 ambiti host osservati per sessione.

| Profilo | Checksum in avvio | Fixture | Ricevuta in `sessions/<id>/runtime-summary.json` |
| --- | --- | --- | --- |
| `core` | `GBPA` | `fixtures/v2-304-warp-core-t14` | `t14-v2-warp-core` |
| `core+1966` | `GFVE` | `fixtures/v2-304-warp-1966-t14` | `t14-v2-warp-1966` |
| `core+extender` | `AKGB` | `fixtures/t15-loader-core-01` | `t15-loader-core-01` |
| `core+extender+1966` | `FNKX` | `fixtures/t15-loader-1966-01` | `t15-loader-1966-01` |

I manifest delle fixture fissano le impronte dei salvataggi. I quattro
file sono stati riusati per il [riesame del reggimento monegasco](../rebaseline_backlog.md#oob_no_pop--reggimenti-privi-di-pop-soldato).

Per riprodurre le condizioni storiche, gli input nativi usano il bundle
in `baselines/alice-130-t12` con i supplementi
`baselines/victoria2-304-x86` e `baselines/victoria2-304-x86-frontend`,
ciascuno con manifest. Per Loader usare anche
`baselines/victoria2-loader-300-t15/manifest.json` e lo ZIP verificato in
`sessions/task15/`. Le ricette e gli indici sono in
`sessions/task14/recipe`, `sessions/task14/summary.json`,
`sessions/task15/ricetta.md` e `sessions/task15/summary.json`.
Le prove native iniziali `t14-v2-core` e `t14-v2-1966` avevano la GPU
host esposta. I relativi log e fixture sono evidenza separata.
[Identità degli input e riscontri 3.04](https://github.com/Dumcem/The-Grand-Combo/blob/b6184ce94ba5b6564ea498709eadf44d404773ee/docs/deployment/runtime_lab_operations.md#task-14--victoria-ii-304-x86) ·
[Riscontri Loader](https://github.com/Dumcem/The-Grand-Combo/blob/b6184ce94ba5b6564ea498709eadf44d404773ee/docs/deployment/runtime_lab_operations.md#task-15--qualifica-dei-profili-grand-loader)

#### Avvio Loader

Un avvio storico ha prodotto `CFileException` quando `userdir.txt`
terminava con CRLF. L'avvio è riuscito dopo la rimozione dei due byte.
Il [generatore corrente](../../tools/deploy/runtime_lab.py) prepara il
file senza terminatore. Il log host attesta anche un rifiuto
`CreateProcess` con errore 5, seguito dal recupero in un tentativo
distinto. L'attribuzione alla notifica Bitdefender e l'eventuale falso
positivo richiedono il record del prodotto, con ora, modulo, azione e
processo. Conservare log e ricevuta in caso di ricorrenza. La qualifica
in finestra lascia aperto il crash storico a schermo intero qualora si
ripresenti in finestra o lo schermo intero diventi un requisito.
[Riscontro del rifiuto e diagnosi](https://github.com/Dumcem/The-Grand-Combo/blob/b6184ce94ba5b6564ea498709eadf44d404773ee/docs/deployment/runtime_lab_operations.md#diagnosi-e-avviso-bitdefender)

### Alice Dumcem

Checkpoint precedente `f126b642cff401e229765c1f29486eaa3ba0e616`, pacchetto completo
Windows Release SSE, scenario 193 e save 47. Identità e controlli del
pacchetto sono nella
[documentazione del motore](https://github.com/Dumcem/Project-Alice/blob/tgc/docs/tgc_fork_maintenance.md#windows-runtime-packages).
La qualifica TGC di riferimento è `0bf8f38b0bcca7507979974436d2decd11251dff`.
Per entrambi i profili l'export conserva ricevute distinte per il deploy,
per lo scenario generato e per il caricamento fino alla finestra iniziale
responsiva, con uscita 0. Le prove si sono fermate prima dell'ingresso in
campagna. Il formato save 47 è coperto dalle fixture sintetiche del
motore. La qualifica ha usato il confine offline con vGPU ammesso.

| Profilo | Generazione / caricamento | Errori non fatali / avvisi | Sessione e SHA-256 dello scenario |
| --- | --- | ---: | --- |
| `core+alice` | Riuscita / riuscito | 0 / 320 | `task11-dumcem-core` · `452ce531e9af0b89a888df565ee0d1acc3e20f5f967f5cdc2b3d61e61540a123` |
| `core+alice+1966` | Riuscita / riuscito | 34 / 320 | `task11-dumcem-1966` · `7ce6cfa327c5d9cbec379dbc583ad10e1875b05df2b515aa6a3797bcaffd608f` |

In `transfer/<id>/outbox/<id>/`, `deployment.json` riporta il manifest
del deploy. I digest sono
`00a21ba365bb69d19dc3fe90656cde0ec28d4d2470d0f4837d63c2b394f50cd0`
per Core e
`4a8779f1dacde27e7337c50d6e00a9dc7441fbf6259f7f8750c50ccef2049f1c`
per Timeline. Le ricevute `dumcem-scenario.json` e `dumcem-load.json`
distinguono le fasi. I controlli host e la configurazione sono in
`sessions/<id>/`. Nelle due outbox i 13 file rimasti per profilo
corrispondono alle rispettive impronte di export. Lo scenario binario
indicato da ciascun export è assente da tali outbox. I due export
conservano evidenza di generazione e caricamento, con riuso del
binario subordinato al recupero di una copia che corrisponda
all'impronta. Se serve un nuovo scenario, generarlo da un
deployment verificato e qualificare a parte il caricamento richiesto.
La riproduzione storica usa
`baselines/alice-dumcem-t09-packed` con `payload-identity.json` e,
in `transfer/<id>/request/`, la ricetta locale, il bundle delta
e la sua impronta. La ricetta convalida sia l'archivio di input sia
l'albero estratto. Il confronto con `task10c-dumcem-core` e
`task10c-dumcem-1966` rimuove esattamente i venti errori dei filtri
teocratici per profilo, a parità delle altre firme. Restano 34 errori
di tecnologie e invenzioni Timeline. [Diagnostica aperta](../rebaseline_backlog.md#riallineamento-alla-compatibilità-adottata)

La qualifica iniziale a TGC `ee133e0d` ha registrato il confronto con
1.3.0 a parità di payload verificato in
`sessions/task09-dumcem-core-retry2/raw` e
`sessions/task09-dumcem-1966/raw`. Per recuperare i confronti e gli
hash intermedi, usare le evidenze immutabili della
[qualifica del pacchetto](https://github.com/Dumcem/The-Grand-Combo/blob/b6184ce94ba5b6564ea498709eadf44d404773ee/docs/rebaseline_backlog.md#alice-task-09)
e delle [iterazioni sulle concessioni navali](https://github.com/Dumcem/The-Grand-Combo/blob/b6184ce94ba5b6564ea498709eadf44d404773ee/docs/rebaseline_backlog.md#workaround-navali).
Nelle iterazioni a `0b74f8668` e `9ece62837`, i prefissi di sessione
sono rispettivamente `task10b-dumcem-` e `task10c-dumcem-`.

#### Candidato ordini di battaglia

La sessione isolata `oob06-dumcem-core` ha verificato il solo profilo
`core+alice` con il motore [`452ce45c7eded34af972192c5fc56a497e9e0da9`](https://github.com/Dumcem/Project-Alice/commit/452ce45c7eded34af972192c5fc56a497e9e0da9)
e i dati [`a3ee8e6a9df8317c189bd6f9c4e31ae3f2fe113a`](https://github.com/Dumcem/The-Grand-Combo/commit/a3ee8e6a9df8317c189bd6f9c4e31ae3f2fe113a).
Il pacchetto Windows Release SSE è identificato dal manifest SHA-256
`2c38986c12564c25604f331cf7ab8b33de9ab092083a9e848c9030f9daeb3a47`.
Il checkpoint operativo resta `f126b642`. [Provenienza e inventario del candidato](https://github.com/Dumcem/Project-Alice/blob/tgc/docs/tgc_fork_maintenance.md#verified-historical-oob-candidate)

| Fase | Esito |
| --- | --- |
| Deployment | `plan`, `apply` e `verify` riusciti, 16.429 file. Digest della ricevuta `5c5be47a036c4a7600eb9c6cb3e8a4e2b9f78836a3f6d880e28a51490890f8cd`. |
| Generazione | Descrittore Core `TGCAlice`, scenario **193**, formato save del motore **47**. Zero errori e 320 avvisi. Le 74 diagnostiche di esclusione della qualifica adottata sono sostituite da 74 diagnostiche OOB attese. Le altre firme coincidono con `task11-dumcem-core`. |
| Record serializzati | 1.322 reggimenti nazionali, 36 associazioni ribelli e 1.247 sorgenti ordinarie originarie preservate. Nessuna esclusione nazionale residua o sorgente difforme. |
| Caricamento | Lo stesso binario ha raggiunto la finestra iniziale con due risposte consecutive. Non è stato eseguito un censimento diretto dello stato in memoria dopo il caricamento. |
| Chiusura e host | Guest chiuso, lista Sandbox vuota. Nessuna variazione nei 105 ambiti protetti, inclusi gli ingressi in sola lettura. |

Lo scenario `dumcem-scenario.bin` ha SHA-256
`7270e0713b7f854580afa80fff9355ef40c3ededca2de1935c14de96ec9a8844`
e checksum interno
`f53c8403530b39ce4d839e4b8a90b4333c3fc5f35fd5dba19014c6229f7151c7`.
Nell'archivio locale del laboratorio, `sessions/oob06-dumcem-core/raw/`
conserva il binario, `plan.json`, `apply.json`, `verify.json`,
`scenario-parameters.json`, `dumcem-scenario_errors.txt`,
`dumcem-scenario.json`, `dumcem-load.json` e `export-sha256.json`.
Il digest dell'archivio verificato di 19 file è
`66a436285379b166f836afa66e2450078d2ebd3bbbfccb3bd18daebffb3824bd`.
La directory della sessione conserva configurazione, avvio, chiusura e
controlli host. La ricetta, il bundle dati e il pacchetto verificato sono
in `transfer/oob06-dumcem-core/request/`.

L'equivalenza degli input OOB pertinenti e delle assegnazioni nelle fixture
precedenti sostiene l'applicabilità a Timeline. Con il candidato è stato
generato solo Core. La verifica si ferma alla finestra iniziale e non
qualifica campagne o bilanciamento. [Censimento e condizioni di riesame](../rebaseline_backlog.md#ordini-di-battaglia-e-storia)

#### Candidato Timeline 02.12

Checkpoint adottato il 10 dicembre 2026 come `tgc-checkpoint-2026-12-10`.
Il tag identifica Alice `2937c7168f2fedbd24a434a9dd9f3b8ee0020e49`. Il riferimento TGC equivalente è
`7276026ca9f25f612253df70adacccb4ed331749`. Entrambi conservano i Git tree delle revisioni 02.12
riportate sotto. Manifest, binari e ricevute mantengono gli SHA originali.
Il deployment operativo resta separato.

I due profili sono stati verificati con TGC `34641595232275acaaf3c0d7a8a47a61ebcfae4d`
e Alice `8c207d3fb611f2feab76f079c339b78b63d86ced`, su riferimenti Git locali di qualifica.
Pacchetto Release SSE x64, 713 file, 141 binding Lua, manifest SHA-256
`edcd6fe525bca6c6e622669fe2b92fb7df8171ef8469b50dad1fcd6448a1f811`. Formato scenario osservato 195.
Il contratto save 47 è verificato dalle fixture del motore.

| Profilo | Sessione | Errori / avvisi | Generazione / caricamento |
| --- | --- | ---: | --- |
| `core+alice` | `tgc0212-core` | 0 / 320 | riuscita / riuscito |
| `core+alice+1966` | `tgc0212-timeline` | 0 / 320 | riuscita / riuscito |

- `tgc0212-core`. Digest deploy `5c5be47a036c4a7600eb9c6cb3e8a4e2b9f78836a3f6d880e28a51490890f8cd`.
  SHA-256 scenario `2958b20efd1bbd8ee2c3e566451a3aa516777f437d13cefb020631fad95840dc`.
  Checksum scenario `719a304dcbb68442b50a62dcc57a4c3b75630a49b467216f9ff7a12a908c4a45`.
  Digest archivio `0e2273fc6932b1553abb1a542d6920dbde311b49c6561b29e5047ad743f053cb`.
- `tgc0212-timeline`. Digest deploy `c1ec5b9d142b1ff32958b3ce3d39191ab1fb4863acb4f214d4e2287da0b295e7`.
  SHA-256 scenario `fbff8ef7ffef8c0bcc52f0487e2fb16623264a8f2f1f5e51d0b946022cf935e5`.
  Checksum scenario `183fb64a308df253d78aba5d6e98b27091a8ac55e43616756aa860e94ee3688a`.
  Digest archivio `26c089618f6fc18c63b904cfc8a64c0fea224f1d2059f8363aff48847008b3d4`.

Le ricevute `plan.json`, `apply.json` e `verify.json`,
`dumcem-scenario.json` e `dumcem-load.json` sono archiviate, con log
grezzi, scenario, parametri, manifest e `deployed-functional-inputs.json`,
sotto `sessions/<sessione>/raw` nel laboratorio. Per ciascun caricamento
il binario e il checksum coincidono con la generazione. La finestra
iniziale ha risposto due volte e il motore è uscito con codice 0.
Il confine offline con Protected Client e vGPU è stato verificato in
due guest distinti. Dopo ogni chiusura i 105 ambiti protetti
coincidono con il controllo iniziale, inclusi i due mount in sola lettura.

In Timeline sono scomparse tutte le 34 firme originarie. Gli avvisi dei
due profili coincidono individualmente con `oob06-dumcem-core` una volta
uniformata la radice del profilo nei due messaggi che riportano un percorso.
Rispetto alle qualifiche adottate, 74 diagnostici storici di esclusione
sono sostituiti dai 74 diagnostici attesi per le sorgenti OOB.
I controlli si fermano alla finestra iniziale.

I dati distribuiti confermano le dieci assegnazioni 02.06, TD22, i panieri
con automobili e carburante e la progressione della portaerei da 123 a
156. Le fixture sul motore candidato coprono applicazione, rimozione,
forza corrente, danno, recupero, mantenimento e ricostruzione dai dati
attivi. La fixture integrativa di attrito riproduce 0,70 in Core e 0,55 in
Timeline e verifica il contributo indipendente della scarsa fornitura.
Risultati e provenienza sono in `02.12` nell'area di lavoro del progetto.
[Stato di consolidamento](../rebaseline_backlog.md#reconciliation-timeline-0211)

#### Continuità Timeline 03.02

Sessione `tgc0302-timeline` con lo stesso pacchetto adottato di 02.12.
La revisione tecnica `5e9dad3abf4ea3562f0bb2bef85ba7a72eb8b02a`
nel solo clone di laboratorio aggiunge a `0a856b15c` il riordino dei
cinque rami Timeline. Le impronte LF in `raw/deployment.json` identificano
gli input verificati. Il [commit TGC consolidato](https://github.com/Dumcem/The-Grand-Combo/commit/dd7bcb5aa4b6be03a37fea507e4521c3bbe3abfd)
e il clone hanno lo stesso albero `TGC_Timeline_1966/technologies`
(`61eb87bab9eda346ef6e4a8ab04dabd27db5ea30`). La rinumerazione richiede
un [nuovo scenario Timeline](../../TGC_Timeline_1966/docs/manifest_1966_timeline.md#research-and-save-compatibility).
Core riusa 02.12 per i soli input tecnologici invariati.

| Controllo | Ricevuta ed esito |
|---|---|
| Deployment guest | `plan.json`, `apply.json`, `verify.json` riusciti per `core+alice+1966`. Digest `6904bfe1d1ef805e619f23e0047514c477e47e1081e3b3248be6ea94ac87b40c`. |
| Generazione | `dumcem-scenario.json`, formato 195, zero errori e gli stessi 320 avvisi della Timeline 02.12, con identica molteplicità. SHA-256 `c44654b4ab259c80e7fa28d58a96616568e1c31f1e418d8681728cf8e9b14e41`. |
| Caricamento | `dumcem-load.json`, stesso SHA-256 e checksum `fd6f517cf80a0c72e7afeb905a8932946357b0e6144b4bbb9fced6091efe6694`. Due risposte della finestra iniziale, uscita 0. Nessuna campagna. |
| Chiusura | Guest chiuso, 105 ambiti host invariati. Archivio verificato `9d2aad9b9cc99bf2607bdbbe0740c9f32605f257bd8ac9829c78088b9533fa90`. |

### Alice 1.3.0 storica

La qualifica storica a TGC `3c3be0d63` usava i descrittori condivisi
`core` e `core+1966`, il motore 1.3.0 AVX2 e lo scenario 183.
Le fixture `fixtures/alice-130-core-t13` e
`fixtures/alice-130-1966-t13` contengono identità e manifest.
`sessions/t12-alice-core` documenta la generazione, il primo salvataggio
e il supplemento Visual C++ x64 `alice-130-t12-vc-runtime`. Il launcher
richiede il supplemento nei guest dove `LLVM-C.dll` trova dipendenze
mancanti (uscita `0xC0000135`).

`sessions/t13-alice-core` attesta il riuso dello scenario e la riapertura
dei salvataggi russi del 1º e 6 gennaio 1836. `sessions/t13-alice-1966`
attesta la generazione e la riapertura del salvataggio dell'8 gennaio.
Nella Timeline il primo ingresso si è bloccato e il secondo, con lo
stesso scenario, è riuscito. La causa del blocco resta indeterminata.
L'archivio include `raw/first-entry-stall.json` e le schermate.
Le osservazioni in campagna si riferiscono a 1.3.0.
[Identità, chiavi cache e ricette](https://github.com/Dumcem/The-Grand-Combo/blob/b6184ce94ba5b6564ea498709eadf44d404773ee/docs/deployment/runtime_lab_operations.md#riscontro-del-task-13) ·
[Confronto EVENT_ORPHAN](../event_orphan_review.md#confronto-diagnostico-alice-130)

## Isolamento qualificato

Le prove sintetiche con `admission-t12-v1`, in
`sessions/t12-ammissione-01` e `sessions/t12-ammissione-02`, attestano
rifiuto delle scritture sugli ingressi, ricostruzione delle sentinelle,
console osservata, 103 ambiti host invariati ed export verificati.
`admission-summary.json` della seconda sessione concilia cinque esiti
grezzi `false` per sessione con gli errori effettivi di accesso negato
e le impronte immutate. Per l'impostazione grafica conta l'adattatore
effettivamente esposto, perché le configurazioni iniziali usavano il
tag `VGpu` con casing errato. La prova infrastrutturale precedente
`sessions/task10` conserva la transazione sintetica e il rollback
verificato. `sessions/t11-orchestration` documenta il ciclo da bundle
su una copia sacrificabile. [Riscontri immutabili dell'ammissione](https://github.com/Dumcem/The-Grand-Combo/blob/b6184ce94ba5b6564ea498709eadf44d404773ee/docs/deployment/runtime_lab_operations.md#riscontro-del-task-12) ·
[Ricevute della qualifica iniziale](https://github.com/Dumcem/The-Grand-Combo/blob/b6184ce94ba5b6564ea498709eadf44d404773ee/docs/deployment/runtime_lab.md#riscontro-del-task-10)

## Casi per cui basta il lavoro statico o deterministico

I contratti e le condizioni di riesame per
[Yinxu](../event_orphan_review.md#yinxu--esito-del-task-16),
[Petrograd](../upstream_delta_register.md#petrograd--decisioni-e-rinomine-della-provincia-994),
[spartizione USS](../rebaseline_backlog.md#uss_victory_scope--spartizione-dopo-la-vittoria-uss),
[Carrington](../rebaseline_backlog.md#carrington_scheduling--annuncio-storico-del-settembre-1859),
[fabbriche](../rebaseline_backlog.md#factory_state--presenza-di-fabbriche-nello-stato)
e [ingaggio militare](../rebaseline_backlog.md#military_hire_payment--addebito-e-idoneità-nel-reclutamento-attivo)
sono nelle rispettive schede. Per Temperance e Sonderbund, il riuso
di fixture con eventi pendenti dipende da un requisito concreto sui
salvataggi storici. Il riesame parte da ID, coda, destinatario e guardie.
[Questioni runtime e condizioni](../rebaseline_backlog.md#verifiche-runtime)

## Incertezze potenzialmente dipendenti dal motore

Il cambio di proprietario nel [Gold Rush](../upstream_delta_register.md#gold-rush--california-e-flag-persistenti),
la capitale russa in [Anatolia](../rebaseline_backlog.md#anatolia--perimetro-di-500291-e-verifiche-runtime),
i [consumatori Loader](script_extender_profile.md#contratti-dei-consumatori)
e le [incertezze Windows/JIT](../rebaseline_backlog.md#verifiche-runtime)
conservano domande aperte. Usare prima sorgenti, tracce, regressioni
e fixture disponibili. La decisione su una nuova prova segue il
criterio di necessità.

## Qualificazione finale del mandato 04

Stato di sviluppo. Le fixture Debug del mandato 04 coprono calendario,
costi e stime RP/LP, sezioni di salvataggio, predicati host/client e
transizione alla scena finale con risultati intatti. Il consolidamento
parte da TGC 05ff84a0 e Alice 8058dc80. La verifica usa un repository
TGC temporaneo con HEAD alla baseline e un proprio indice contenente
aggiunte, rimozioni e modifiche del candidato. Le fixture annidate
usano ciascuna il proprio indice Git.

| Verifica | Risultato |
|---|---|
| Discovery completa di tools/tests | 221 superati |
| Discovery completa di tools/deploy/tests | 136 superati, 6 salti per privilegi Windows su symlink, hardlink e junction |
| Validator e audit 1966 | Validator superato. Audit 0 FAIL, 1.708 WARN, 2.987 INFO |
| Drift in entrambe le direzioni | 0 FAIL, 0 WARN con indice normalizzato come il repository canonico |
| Regressioni native Alice Debug | 27 casi e 1.076 asserzioni |

### Candidato isolato 04.10

Le copie tecniche restano separate dai repository operativi. Nell'area
locale di progetto `Q0410`, i file TGC.json e Alice.json associano base,
albero, commit tecnico e SHA-256 dell'inventario dei byte di lavoro.
I bundle incrementali richiedono le rispettive basi. Il bundle completo
checkout.bundle conserva TGC per il guest. Usare il checkout Git con
autocrlf disattivato nel guest. Le ricevute dei deployment identificano
i byte distribuiti dopo la normalizzazione Git. Le annotazioni della
qualifica sono successive al congelamento.

| Repository | Commit tecnico isolato | Albero Git |
|---|---|---|
| TGC | `543dcbefa21addb70b707d04a4872ce30ec9f533` | `12e094d41b8c78a38bbb535b00c00ac5d19a662f` |
| Alice | `3c0f90c2d1594ef60454863f76219aba7cc5c5df` | `c23d68d9c2dab84e5f9d23018aa84a4ebb7f1af3` |

Checkpoint adottato invariato `2937c7168f2fedbd24a434a9dd9f3b8ee0020e49`.
Il pacchetto sperimentale `Q0410/candidate` ha 713 voci nel manifesto
SHA256SUMS.txt, la cui impronta è
`8c9a432a7a8d5bb54a544e30649ffe0aae85a1855e0e74dbaa50050b321fff1b`.
Debug e Release SSE hanno superato ciascuno 87 casi Catch2 con 2.809
asserzioni e gli stessi 87 casi CTest. I formati restano 195/47.
La selezione delle sei composizioni e le transazioni simulate sono
coperte dal consolidamento 04.09. I test su dati condivisi non
dimostrano la selezione nella finestra di un launcher.

### Quesiti delle prove mirate

- Alice Timeline. La GUI reale rende leggibile e cliccabile la conferma
  nelle localizzazioni disponibili? L'annullamento, la prosecuzione e
  il richiamo consentono di arrivare alla classifica con nazione, data e
  punteggi invariati? Il caricamento ordinario conserva i riconoscimenti
  e la finestra pendente senza ripristinare la conferma? Le fixture
  esercitano transizione e sezioni serializzate ma non il rendering,
  l'input e la riapertura di un file completo. Usare lo scenario
  verificato e lo spostamento della data in console su una partita
  sintetica. Osservare il 1936 comune e il 1976 esclusivo.
- Victoria II 3.04 con Timeline. Il riepilogo è utilizzabile, si può
  continuare e il menu consente di vedere risultati fedeli? Il sorgente
  proprietario e i controlli statici non risolvono questi punti. Limitare
  la prova a una posizione sintetica, al riepilogo e all'uscita.
- Loader Timeline. Il descrittore unico, i plugin e la radice privata
  permettono di usare gli stessi comandi e il menu? Controllare soltanto
  il percorso specifico, riusando l'evidenza comune di 3.04.
- La decisione riguarda l'idoneità del candidato all'adozione. Nessuna
  simulazione lunga o conclusione sul bilanciamento. Il trasporto
  host/client richiede un ambiente isolato autorizzato con rete. Windows
  Sandbox resta offline. Per 3.04 e Loader resta accettato il rischio di
  un riepilogo informativo indesiderato in multiplayer.

### Scenari Alice 04.10

Windows Sandbox offline con Protected Client e vGPU, baseline
`alice-dumcem-t09-packed` verificata prima e dopo l'estrazione.
Ogni sessione ha usato un guest nuovo e il deployer del candidato.
I nomi Core e Timeline nelle richieste storiche di sandbox-config
identificano la configurazione dei mount. Fanno fede piano, manifest,
descrittore, parametri del launcher e intestazione del file prodotto.

| Profilo effettivo | Unica radice mod | Plan / apply / verify | Generazione | Caricamento |
|---|---|---|---|---|
| core+alice | TGCAlice | 0 / 0 / 0 | 195, 0 errori, 320 avvisi | due risposte, uscita 0 |
| core+alice+1966 | TGCAlice1966 | 0 / 0 / 0 | 195, 0 errori, 320 avvisi | due risposte, uscita 0 |

- `tgc0410-core` con `core+alice`. Manifest `2be26efe8b908b6567a268a751d28fec9dbf6d69800db7e621f58d3e967eee04`.
  Checksum scenario `973c457f4277d2f44d3fdba8e323803616de2fdd89c45177e1dc6c4d3437549e`.
  SHA-256 `a049160fabc2e5523e802f64f5d97ee379ac60cb2e2e3caccf3e6142e92fe77a`.
  Diagnostica identica byte per byte a `tgc0212-core`.
- `tgc0410-timeline` con `core+alice+1966`. Manifest `b23a335e403e9f34bea1bcfb12375caa57f1d85738229ecd99cec027b2b20ac8`.
  Checksum scenario `8621a4d53de5af002f1f20f7eb1101ed16569d9508918d89d395fe3a089ad345`.
  SHA-256 `38e85bc7ee68ba63396bb379b545d500635c78fbc511059b90555381be5dc71e`.
  Diagnostica identica byte per byte a `tgc0302-timeline`.

Sotto `sessions/<id>/raw`, conservare `scenario-parameters.json`,
`dumcem-scenario.json`, `dumcem-scenario_errors.txt`, il binario,
`dumcem-load.json`, le ricevute delle tre fasi e le impronte del
pacchetto. Il caricamento ha usato direttamente Alice.exe con lo stesso
file generato. Nessun bookmark prodotto. Per entrambe le sessioni
l'elenco finale dei guest è vuoto. I 105 ambiti host e gli inventari
aggiuntivi di Alice e delle radici mod sono invariati, con export
verificato. Queste prove non misurano il comportamento in campagna.

### Interazione Alice in Timeline

La sessione `tgc0410-timeline-gui` ha ripetuto il deployment con lo stesso
digest e riusato il file scenario verificato. Il launcher mostrava una
sola mod selezionata, **TGC - Timeline Extension (Project Alice)**.
`interactive.log` registra il processo figlio Alice.exe (PID 1180,
padre 8612), impronta e nome scenario. Non è stato lanciato un peer
multiplayer. L'assenza di Alice512.exe e l'identità di AliceSSE.exe con
Alice.exe sono verificate in `variants.json`.

Regno Unito in pausa al 1º gennaio 1836, console `36524 add-days` e
brevi avanzamenti fino al 3 febbraio 1936. Il riepilogo automatico
datato 16 gennaio è visibile in `event-1797079552825866200-3.png`.
Prima opzione, prosecuzione, richiamo da Decisioni, apertura della
conferma, annullamento e nuova prosecuzione sono riusciti. Il salto
`14577 add-days` dal 3 febbraio porta al 1º gennaio 1976. Il secondo
riepilogo compare con data 30 gennaio. Entrambi i salti lasciano
numerosi eventi arretrati sovrapposti. La prova verifica il flusso
dell'interfaccia, senza attribuire rappresentatività storica allo stato.

Il 31 gennaio 1976, con conferma aperta, il menu ha salvato
`saves/TGCAlice1966/pending.bin` in formato 47, SHA-256
`468661d706b05cf5dfeb5f1b2ab7bfe664965ae60813b37f5e588b20f021b22c`.
`gui-1797079731227526300.png` e `gui-1797079748266859300.png`
mostrano prima e dopo. Regno Unito, rango 1, prestigio 153, industria
421, militare 252 e totale 826 coincidono. La schermata mostra il 1976,
senza giorno e mese. La data completa è coperta dalla fixture nativa.
Un tentativo di ripresa con spazio ha lasciato identica l'immagine
finale (`gui-1797079772937018500.png`). Exit ha chiuso il gioco con
codice 0. La griglia delle grandi potenze segue `great_nations` in
`gui_end_window.hpp`, senza ordinamento per punteggio. Il riquadro del
giocatore mostra il rango esplicito.

La conferma inglese è leggibile e cliccabile. Il tooltip può coprire
parte della riga sottostante finché il puntatore rimane sull'opzione
precedente. In `event-1797079712787109500-4.png` il corpo del riepilogo
mostra anche i flag tecnici dell'effetto immediato. Alice aggiunge la
descrizione in `gui_event.cpp` e mostra i flag in `gui_effect_tooltips.cpp`
quando `spoilers` è attivo (default). La stessa logica copre il tooltip
della rimozione del flag. Comportamento preesistente del motore.

### Riapertura Alice e limite del calendario

`tgc0410-timeline-reopen` usa il medesimo pacchetto, digest del
deployment e scenario in un guest nuovo. Selezione di pending dal
menu ordinario e Play. `gui-1797080200582242200.png` mostra la finestra
del 30 gennaio, la nazione e la data di gioco del 31 gennaio 1976.
La riga transitoria di conferma è scomparsa. Dopo la prosecuzione, il
6 marzo non si osserva una nuova offerta in primo piano. È trascorso
un ciclo di scansione di 32 giorni, con altri eventi sovrapposti.
L'esclusione deterministica dei duplicati resta coperta dalle fixture.

**Divergenza al caricamento.** Prima di riprendere la simulazione,
prestigio 153 e industria 421 sono invariati, il valore militare è 209
invece di 252. Il 6 marzo si legge di nuovo 252, con industria 416.
Questo confronto non individua il primo tick di recupero. Il caricamento
ricostruisce le statistiche in `system_state.cpp` tramite
`military::restore_unsaved_values` e `nations::update_military_scores`.
La fixture sintetica con salti di data non basta per attribuire il delta
al candidato, al dato iniziale o a un percorso preesistente. È distinto
dalla transizione finale, che ha mantenuto i valori osservati.

**Localizzazione.** `gui-1797080234590644600.png` documenta le lingue
selezionabili. Il launcher è italiano, il gioco è inglese. La directory
it-IT contiene alice.csv ma manca locale.txt, necessario alla registrazione
in `system_state.cpp`. Le nuove stringhe italiane hanno evidenza statica.
Dopo il clic su Extra detailed tooltips la finestra già aperta
mostra ancora i flag (`event-1797080269424436600-1.png`). Non è
dimostrato il ricalcolo del testo al cambio dell’opzione.

**Arresto fisico.** Dal 6 marzo 1976, `14334 add-days` porta alla
vigilia del limite. Al tick successivo appare Calendar limit e un
tentativo di ripresa non lo rimuove. Il menu permette di salvare.
`saves/TGCAlice1966/limit.bin` ha SHA-256
`58912ecb3ada84eb3e0e022b9a6e579b43ebb7a75332f8d369c19c17a53f412c`.
Le intestazioni dei due file riportano versione 47 e checksum dello
scenario Timeline. Il campo data a offset 56 vale 51165 e 65535
rispettivamente (31 gennaio 1976 e 5 giugno 2015). Il nome interno
conferma le due date. I salti non qualificano le altre scadenze. Nel
guest compare anche un avviso elettorale con anno 1836, compatibile
con una scadenza avvolta o un residuo dello stato sintetico. Per
distinguerli occorre ricostruire separatamente la scadenza elettorale.

### Prove discriminanti dopo il primo passaggio

- Il menu di Alice ricarica limit.bin e mantiene l'arresto anche dopo
  Play e un comando di avanzamento? La lettura dell'intestazione e la
  fixture di calendario non verificano il passaggio attraverso il menu.
  Riaprire soltanto questo file sullo stesso scenario Timeline.
- In Loader al 1976 la console segnala un ramo OR falso e le finestre
  forzate sono inutilizzabili. Il 1936 di 3.04 senza plugin riproduce
  lo stesso errore? Il primo tentativo 3.04 è scaduto senza export
  certificato. Ripetere solo il salvataggio sintetico, la verifica
  delle condizioni, l'interfaccia e l'uscita per separare i percorsi.

### Loader Timeline, 1976

In `tgc0410-loader` la baseline x86 `tgc0410-v2` con i supplementi
nativi e frontend in sola lettura ha usato il rendering software.
Plan, apply e verify sono usciti con 0 per `core+extender+1966`,
manifest `c4549435862ed3b6e985bdea203bef951312176c12ad8ed2aea258999993e1f7`.
Avvio diretto con `-mod=mod/TGCScriptExtender1966.mod`, nome pubblico
**TGC - Timeline Extension (Script Extender)**. Il log Loader conferma
due plugin caricati, script_extender e performance_patch. Il log setup
conta tre decisioni e due eventi per ciascuno dei due file evento.
Il conteggio non prova che i blocchi siano interpretati correttamente.

Partita russa creata e salvata dal menu al 1º gennaio 1836. In
`check1976.v2` cambia solo l'anno della data iniziale. Caricamento
ordinario e avanzamento breve con arretrati. Nessun riepilogo osservato
in primo piano, nessun flag di riconoscimento o pendenza nel salvataggio
del 2 febbraio. Nessuna voce di richiamo individuata scorrendo Decisioni.
Compaiono anche etichette spurie come AND_title ed effect_title, di
provenienza da isolare.

Il 7 marzo, `event 990404` nella console del guest mostra veri i test
iniziali di giocatore e anno ma falso l'OR di selezione del runtime
(`gui-1797099587381433700.png`). La spiegazione si ferma a Is Russian
Empire, senza le guardie successive attese. Il comando forza comunque
l'evento. La finestra non offre pulsanti visibili
(`gui-1797099601024048400.png`). Il salvataggio del 7 marzo non
contiene i flag attesi neppure dopo l'apertura forzata.

Con `event 990402` e `event 990401` si vedono due pulsanti ma mostrano
titolo e descrizione dello sblocco. Il testo narrativo occupa il titolo
sopra la figura, la chiave del testo esteso rimane letterale nel corpo
(`gui-1797099617567766700.png`, `gui-1797099632764386000.png`).
I clic chiudono le rispettive finestre manuali. Quella automatica
forzata rimane aperta. In `loc-check.txt` entrambi i CSV coincidono con
la sorgente e hanno solo LF. Lo scarto osservato di due righe suggerisce
di confrontare terminatori e struttura CSV con un controllo CRLF.
La causa precisa richiede una prova differenziale.

Resign resta accessibile. Russia, rango 2, prestigio 169, industria 0,
militare 502, totale finale 671 al 7 marzo
(`gui-1797099735774748200.png`, `gui-1797099784689834500.png`).
Uscita 0, guest chiuso, inventari invariati, archivio verificato.

### Victoria II 3.04, evidenza parziale

In `tgc0410-v2` il log della outbox registra 0/0/0 per `core+1966`,
manifest `74eb6126aaa8d3fbf02ef2e7703091750eba70d832f8fe594b85bd325f73a5fd`
e avvio con TGC.mod seguito da TGC_Timeline_1966.mod. Nella posizione
russa sintetica non è stato osservato l'automatismo entro il 15 febbraio
1936. Resign ha mostrato il secondo posto con 674 punti (168 + 0 + 506).
La sessione ha raggiunto il timeout prima dell'export. Le schermate in
outbox sono osservazioni parziali senza ricevuta di archivio. Chiusura e
105 ambiti host verificati, confronto aggiuntivo differito invariato.
Nessuna attribuzione del difetto Loader a 3.04 sulla sola base comune.

Per proporzionalità la richiesta `tgc0410-v2-resume` è stata fermata in
coda con DEFERRED-0410.txt nella outbox prima dell'avvio. Il controllo
di outbox vuota impedisce di usarla. Dopo la correzione usare una nuova
sessione e nuovi input per verificare 1936 senza plugin e 1976 con
Loader, inclusi richiamo, ripristino pendente e opzioni. Nessuna prova
della selezione grafica nei launcher x86.

### Riapertura ordinaria al limite Alice

In `tgc0410-timeline-limit` il deployment 0/0/0, il pacchetto, lo
scenario e limit.bin sono stati confrontati con le identità Timeline.
La lista mostra 5 giugno 2015. Dopo Play e dopo spazio il Regno Unito
resta in Calendar limit con valori 153, 416 e 209
(`gui-1797100229597581100.png`, `gui-1797100248221625400.png`).
Exit restituisce 0. La prova copre l'arresto attraverso il caricamento
ordinario. Non estende la validità alle altre scadenze.

**Esito integrato sospeso.** Il difetto osservato in Loader impedisce
l'accettazione. Riesaminare il candidato corretto con nuove identità.
Conservare il checkpoint adottato e i pacchetti operativi.

### 04.11 · Confronto sui terminatori dei CSV

La prova mirata `tgc0411-loader` usa il salvataggio russo della 04.10
del 1º gennaio 1976. Quesito: il lettore x86 associa titolo, corpo
e opzioni alle chiavi corrette quando cambiano soltanto i terminatori
dei CSV? Il conteggio delle colonne e la lettura con parser generici
non verificano l'associazione fatta dal gioco. Usare l'evento manuale
forzato 990402 per isolare la localizzazione dai trigger e dalla
decisione. Non serve attraversare il traguardo o rifare Resign.

Variante sperimentale TGC `26c0b4778df80909745407a979bb53b19af4d112`,
albero `e25691e01738c49e82795c7478961cb5a5970d5e`. Parte dal candidato
04.10, conserva le righe CP1252 e blocca la normalizzazione Git per
i due CSV. Script, immagini, ID e pacchetto Alice invariati.

Plan, apply e verify sono usciti con 0. Manifest del deployment
`e5433302d2cd1e891cdf3229b5c4af08432d2f05a82fe5119baec31fc6ceecf8`.
`loc-check-verified.txt` conferma impronte, 8 righe CRLF nel CSV Core
e 4 nel CSV Timeline. In `gui-1797103603258112400.png`, l'evento
manuale 990402 conserva esattamente il difetto. Il corpo occupa il
titolo e i pulsanti usano le due stringhe di recupero. CRLF da solo
non corregge il problema. La stessa anomalia si verifica senza il
trigger automatico. Restano da isolare lookup delle chiavi e forma
del file con un controllo positivo che usi la convenzione di EVTNAME55.

La console per 990404 mostra ancora la condizione OR falsa e si ferma
prima delle guardie che seguono il blocco che usa any_country
(`gui-1797103624427119900.png`). Le fonti distinguono any_country
come effetto in Victoria II e il suo supporto come trigger in Alice.
La diagnosi è coerente con la perdita delle opzioni e le voci spurie.
La prova 04.11 ha forzato gli eventi e non ha misurato l'attesa
dell'automatismo. [Riscontro sulla sintassi Victoria II](https://www.reddit.com/r/victoria2/comments/hczmz6)

La configurazione iniziale in 00_Setup.txt usa iterazione negli effetti
per riconoscere il secondo paese umano e aggiornare multi_player_game.
Usare solo il flag amplierebbe il rischio alle partite prive di quella
impostazione o con partecipanti cambiati dopo la configurazione.
Per mantenere la copertura approvata occorre un percorso x86 che
effettui tale verifica al traguardo e gestisca i riepiloghi pendenti.
Serve una decisione sul disegno prima di cambiare il contratto.

Il candidato sperimentale resta in Q0411. Nessuna correzione funzionale
è stata consolidata. Per 3.04 resta la sola evidenza parziale 04.10.
Ripetere 1936 su 3.04 e 1976 su Loader dopo una correzione plausibile.
Riusare Alice 04.10 finché i dati effettivi Alice coincidono.
Il gioco è uscito con codice 0. Guest chiuso, 105 ambiti host e
inventari aggiuntivi invariati, archivio verificato con 47 file.

### 04.11.1 · Verifica dei riepiloghi x86

Il candidato isolato `905bc5b339e0f4a13b12f294f8d3387f07520bd7`
usa any_known_country nelle condizioni e any_country negli effetti.
Il binario 3.04 registra entrambi i token. Alice li traduce nello stesso
scope nelle condizioni. Due righe senza delimitatori in 00_war-rebels.csv
precedevano i testi sfalsati di due posizioni. Il candidato rimuove
solo quelle righe e mantiene entrambi i CSV dei riepiloghi della 04.10.

Quesito per il guest Loader del 1976 e, se positivo, 3.04 del 1936.
Il parser x86 esegue le condizioni e presenta titolo, corpo e opzioni
corretti anche al richiamo dopo la prosecuzione? I test deterministici
non verificano il lettore proprietario o il rendering. Usare il
salvataggio iniziale russo della 04.10 variando soltanto l'anno.

**Risultato Loader.** In `tgc04111-loader`, profilo core+extender+1966,
plan/apply/verify 0/0/0, manifest
`481f254da7a01f4ee6503b57f95a0a1280624337cdbebbfbad167f43d55737f8`.
La riga vuota e il commento senza delimitatori alle righe 79–80 di
00_war-rebels.csv (origine 978d0ed7e) spiegano lo scarto di due
posizioni nei file successivi. La sola modifica ai dati localizzati
è la rimozione di quelle righe. Le stringhe CP1252, le 15 colonne,
le sequenze di a capo e le chiavi dei riepiloghi coincidono con 04.10.
La regressione sui sei profili controlla i record privi di delimitatore.
Correzione generica candidata upstream se quelle righe sono ancora
presenti. Valutare una PR separata dopo conferma su 3.04 originale.

Nessun automatismo osservato fino al 10 febbraio 1976. Anche con
any_known_country, la console mostra OR falso e la spiegazione si
interrompe a Is Russian Empire (`gui-1797265049088028900.png`).
990404 forzato ha titolo, corpo e immagine corretti ma nessun pulsante
(`gui-1797265061357628900.png`). 990402 da console mostra anche le
due opzioni e la prima chiude la sua finestra
(`gui-1797265079791712700.png`, `gui-1797265097466413100.png`).
Restano voci spurie in Decisioni. Il richiamo da quel menu e la
prosecuzione ordinaria non sono qualificati. Il conteggio nel setup
e la presenza del token nel binario non provano supporto funzionale.
Prove interrotte dopo il fallimento, senza nuova sessione 3.04.

**Variante conservata.** `Q04111/loc-only.bundle`, commit tecnico
`908079ef6b63e7bb892324462d1c26ac7865783b`. Il confronto con 04.10
mostra come unico delta di gioco la pulizia del CSV. Ripristinati gli
script 04.10 e le loro verifiche dopo il tentativo fallito. Il risultato
visivo si riferisce ai medesimi dati di localizzazione nella variante
provata, non a una sessione aggiuntiva. Nessun testo di gioco rimosso.
Le prove Alice 04.10 restano evidenza del comportamento degli script.
Il nuovo albero ha un CSV diverso e richiede una nuova identità di
scenario alla prossima generazione.

### 04.11.2 · Riepiloghi manuali x86

Candidato isolato `386fc598dde3681ba112642a04d92b076f71a4ef`,
albero `feb06463a056fb02fd6cd3c5b6a282e53ab61ccb`.
Una sessione per motore deve verificare se il menu Decisioni reale
espone il richiamo, apre il testo con entrambe le opzioni e consente
di riprendere il tempo. I test statici non verificano il parser x86
né il clic. Usare la Russia sintetica 04.10, 1976 con Loader e
1936 con Victoria II 3.04. Nessuna prova dei risultati dopo Resign.

Drift rispetto a 908079ef6. In avanti un avviso su cinque righe di
struttura della decisione di recupero rimossa. Le stesse righe sono
richieste dalla seconda decisione del 1976, presente solo in Timeline.
Il controllo strutturale completo dei due file conferma la rimozione
del recupero e il richiamo diretto. Nessun trasferimento in Core.
In senso inverso zero avvisi. Nessun FAIL nei due sensi.

**Loader 1976 superato.** `tgc04112-loader`, core+extender+1966,
manifest `e92652c6e691bf892ea3da856a65bf54ae6626b841570d00303684b73c7c8d96`.
Plan, apply e verify 0/0/0. Setup registra due decisioni e un evento
per file. Il 1º gennaio la voce The end of the extended campaign
apre direttamente la finestra con titolo, testo e opzioni leggibili.
La prima opzione consente di avanzare al 2 gennaio con la Russia.
Schermate in raw: `gui-1797268553827632600.png`,
`gui-1797268565057723400.png` e `gui-1797268577457568600.png`.
Altre voci spurie già presenti restano visibili. Uscita 0, archivio
verificato con 43 file.

**3.04 parziale.** `tgc04112-v2`, core+1966, manifest
`ddb974e33e3960f99815821eb3349ce19f1a85f82e7e224e461d233bf32de550`.
La outbox registra 0/0/0 e avvio di v2game.exe con TGC.mod seguito
da TGC_Timeline_1966.mod. Quota esaurita alla revisione automatica
del primo comando GUI. Timeout prima del caricamento della fixture,
senza export certificato. Verificare nel prossimo ciclo di adozione
il richiamo dell'evento 990401 e la prosecuzione nel 1936.
Entrambi i guest chiusi, 105 ambiti host e inventari supplementari
invariati. Confronto supplementare 3.04 completato in differita.

**Alice.** Nove test mirati superati, inclusi i sei profili, il
deployment simulato con rollback e le condizioni dei riepiloghi.
I quattro script selezionati dai profili Alice coincidono byte per
byte con i rispettivi blob di 543dcbefa. Si riusano le prove 04.10.
Alla futura adozione rigenerare gli scenari per includere il CSV
corretto. Nessuna nuova build o prova di campagna Alice in 04.11.2.

### 04.12 · Revisioni consolidate

| Ramo | Candidato isolato | Revisione canonica |
| --- | --- | --- |
| TGC master | `386fc598dde3681ba112642a04d92b076f71a4ef` | [591f3d37e](https://github.com/Dumcem/The-Grand-Combo/commit/591f3d37e0a6d61ba015867fbf8956f7e2f07084) |
| Alice tgc | `3c0f90c2d1594ef60454863f76219aba7cc5c5df` | [aabd8a3f](https://github.com/Dumcem/Project-Alice/commit/aabd8a3f0bf08cc59cb198897f0498194f505a98) |

Il confronto degli alberi Git rileva differenze solo nella matrice,
nel backlog e nel registro upstream TGC e nel documento di manutenzione
Alice. Il commit successivo in master registra questa corrispondenza.
Il checkpoint adottato resta `2937c7168f2fedbd24a434a9dd9f3b8ee0020e49`.
Alla futura adozione verificare identità del pacchetto e selezione del
launcher rispetto alla revisione scelta, rigenerare e caricare gli
scenari Core e Timeline con la localizzazione corretta e completare
la prova GUI 3.04 del 1936 descritta nella 04.11.2.

## 06.09 · Checkpoint culturale candidato

TGC b91b1ccb8, Alice 2955e596 Release SSE, manifest 5b5075858f4a973333683b7fb288c374d220d267769f9611063e01f82cb65dcc. In 07.09 questo motore sostituisce 2937c716 per entrambi i profili. Rigenerare gli scenari e iniziare nuove campagne. Nessuna migrazione dei dati agricoli. Prove circoscritte su checkout puliti, senza deployment operativo.

| Composizione | Esito e limite |
|---|---|
| core, core+extender | Cataloghi e regressioni pass. Guest dedicati non eseguiti dopo riduzione del perimetro. |
| core+1966 | tgc0609-v2, piano, applicazione, verifica, avvio e salvataggio pass. Ordine 5→6 in pausa con coda 800 giorni, saldo 300 000 → 56 557,60132 e merci 3 442,39868. In questa fixture il costo nominale non predice l'esborso. La console non ha provato la consegna né il pagamento provinciale di 6200. |
| core+extender+1966 | tgc0609-loader, deployment e avvio pass. Due plugin caricati, buildings_ai attivo. Ordini tipo 39 in 227, 254 e 550. Nessun upgrade universitario 6→7 a Cracovia entro il 28 gennaio. Nessuna conclusione negativa sul selettore casuale. |
| core+alice | tgc0609-alice-core, deployment, generazione 196 e caricamento pass. SHA-256 71859344ed784295fe283723c6f61bab047dcab416fccc48594200c236e48d21. Sonda separata interrotta dopo lettura 175/623, sei sblocchi e limite statale. Mancava la ricostruzione dei dati derivati. Non usare la sonda per certificare ordini. |
| core+alice+1966 | tgc0609-alice-timeline196, deployment, generazione 196 e caricamento pass. SHA-256 b2604a9384c52649410b3147f02fe6cf8d1fe42007223fac7b59ec475f12eb0f. Usare il nome corrente TGC - Timeline Extension (Project Alice). La maschera storica ha bloccato il primo tentativo prima della generazione. |

Entrambi i diagnostici Alice riportano 0 errori e 320 avvisi e coincidono byte per byte con le rispettive prove 02.12. Nessuna nuova prova di bilanciamento. Il caricamento non qualifica tooltip, celle 7/8 nelle due viste, azioni native senza marcatori o consegna e pagamento Loader. Vedere [06-U](../culture_design.md#06-u). Conservare la distinzione tra formato scenario 196 e save 47.


## LAB.01

Verifica infrastrutturale del 21 dicembre 2026 su base TGC
`7a38cd2de`. [Procedura corrente](runtime_lab_operations.md#procedura-ordinaria).
Nessun cambio di checkpoint. L'indice locale delle baseline elenca ancora
le due cache Alice 1.3.0. Il ramo Dumcem tgc osservato a `ee8d938c` e
il candidato 196 delle prove 06 non sostituiscono il pacchetto 02.12.
Per il launcher vale la ricerca di sottostringa nel
[sorgente adottato](https://github.com/Dumcem/Project-Alice/blob/2937c7168f2fedbd24a434a9dd9f3b8ee0020e49/src/launcher/launcher_main_win.cpp).
La verifica locale del pacchetto in transfer/tgc0212-core/request/candidate
ha letto 713 file, 197.070.242 byte in 2,40 s, con manifest coincidente
con 02.12. I due dumcem-scenario.bin di 02.12 hanno confermato formato
195, radici esatte, SHA-256 e checksum delle ricevute. Confronto della
struttura apply/verify su tgc0703-v1c, tgc0609-loader,
tgc0609-alice-timeline196, tgc0609-alice-core, t16-alice-core-vgpu e
t15-loader-core-01. È un riscontro sul formato dei sei profili di deploy,
senza nuova esecuzione dei motori.

### Interruzioni

| Prova | Riscontro e limite |
| --- | --- |
| Guest reale lab01-1797839176053 | Solo admission-v1, Protected Client, offline, vGPU disattivata. Il guest è rimasto elencato dopo l'uscita della shell di start. ExistingLogin prima di connect ha restituito 0x80070520. Dopo connect, stop durante 12 scritture distanziate di 4 s ha interrotto exec con 0x80370107. Restano 5 timestamp in outbox/pulse.txt. |
| Guest reale lab01-1797839176053b | Stesso confine. Da ExistingLogin, PowerShell Start-Process nascosto con figlio finito. Il supervisore ha terminato alle 08:50:28 +01. Tutti gli 8 timestamp sono successivi, dalle 08:50:30 alle 08:50:51. Un nuovo exec sullo stesso ID ha scritto reconnected.txt. |
| Chiusura | In entrambe le sessioni stop per ID, elenco vuoto e host-check positivo su 105 ambiti, inclusi i due ingressi. Prova circoscritta al catalogo. Non esclude scritture transitorie o fuori inventario. |
| Processo Windows locale | Supervisore sintetico terminato con os._exit(17) dopo started.json. Figlio Python con CREATE_NO_WINDOW, stdin chiuso e log su file. All'uscita del padre stato unfinished e zero checkpoint. Tre secondi dopo, exported e tre file sintetici verificati da inspect_checkpoints. Cartella temporanea rimossa. Non prova la sopravvivenza alla terminazione di un intero job Windows. |
| Simulazione locale | unittest in tools/deploy/tests/test_runtime_lab.py con filesystem temporaneo, CLI e motori simulati. Richieste indipendenti, blocco su guest occupato o configurazione mutata, doppio invio, interruzione in preparazione e apply, crash durante scenario, export parziale, archivio ripetibile, corruzione e cambio di identità. Un deployment recuperato su due fasi, nessun credito per lo scenario incompleto. |
| Limiti | Nessuna terminazione reale di Codex, logout, riavvio host o disconnessione RDP. La CLI locale non offre disconnect. Un processo figlio della shell Codex non ha garanzia di sopravvivenza. La prova PowerShell giustifica il worker guest, da verificare ancora con Python, rename su outbox mappata, perdita del supervisore durante deploy effettivo e ciascun motore. Non inferire isolamento di altre configurazioni grafiche. |

### Costi e scelte

Nel caso tgc04112-v2 progress.log registra 33 min 5 s tra avvio e fine
deploy e solo il log è rimasto nell'outbox. Il nuovo primo checkpoint
conserva le ricevute prima del lavoro successivo. Non ripristina la
copia guest né la memoria del motore.

- Una volta per ambiente qualificare confine e grafica. A ogni nuova
  build verificare pacchetto, formati e dipendenze. Per sessione mantenere
  baseline, ammissione, manifest, verifica della copia e doppia impronta
  host. Per ogni prova confrontare i parametri e la composizione.
- Misura singola sul disco host con Python 3.12.14. Per games/Shared
  di tgc04112-v2, estrarre file e directory da host-before, voce
  lab-input, ha richiesto 0,002 s contro 28,614 s per snapshot diretto.
  Dizionari identici, 9.047 file e 853.524.709 byte di letture evitabili
  per deploy. Non è un tempo totale guest. Non si elimina la prima
  scansione né si risparmia il trasferimento della copia di gioco.
- Microprova locale con scenario sintetico di 8 MiB e tre ricevute
  minime con confronto apply/verify. Pubblicazione dei due delta in
  33 e 46 ms, lettura dopo la prima fase in 24 ms, due riletture
  complete in 41 e 40 ms.
  Esclusi motore, mount, CLI e archivio. Il costo cresce con i byte.
  Evitare polling dei payload, osservare worker.log durante le prove.
- Per input invariati riusare build e bundle contenente il commit.
  A modifica circoscritta TGC conservare il pacchetto, rifare deploy
  e invalidare la cache se cambia l'identità. Cambio del binario
  simulato respinto prima dell'avvio. Non misurati tempi di build,
  RAM, CPU, quota Codex o miglioramento totale. Dopo ammissione un
  dispatch sostituisce deploy, eventuale build e export manuali.
  Evitare deploy incrementali su stato incerto e guest condivisi.
- Mantenere [Windows Sandbox](https://learn.microsoft.com/en-us/windows/security/application-security/application-isolation/windows-sandbox/windows-sandbox-cli)
  per le prove brevi. Una [VM Hyper-V](https://learn.microsoft.com/en-us/windows-server/virtualization/hyper-v/checkpoints)
  con checkpoint standard può conservare anche la memoria. I checkpoint
  di produzione non la conservano. Valutarla solo se ripetute perdite
  misurate di sessioni lunghe giustificano spazio disco, RAM, licenza,
  aggiornamenti, ripristino e verifica separata di offline, console,
  accelerazione e compatibilità di tutti i motori. Tempi di avvio e
  prestazioni comparative ignoti. Nessuna installazione proposta ora.
  Registro per operazione e pubblicazione progressiva sono riutilizzabili
  altrove. Mount, profili e criteri di ammissione restano specifici TGC.


## LAB.02

21 dicembre 2026. Qualifica del percorso [automatizzato](runtime_lab_operations.md#procedura-ordinaria)
sul bundle TGC `7a38cd2dec1dd66f5abd0584734b7ee05f20890b` e sul
pacchetto Alice 02.12 adottato, senza ingresso in campagna. Le richieste
registrano il digest del runner effettivo, cambiato nel corso della qualifica.
Nessuna variazione al deployer o alla mod.

| Profilo | Sessione e prova effettiva |
| --- | --- |
| Alice Core | `lab02-d75fc3581fc4432c858a242f5b0e4c3d` ha generato lo scenario 195, SHA-256 `f940c377ecedea2f43ccd541a22946bfb91b6a1645064969aeefb0444b2febf1`. Due risposte e uscita 0, poi falso negativo sulle cartelle. Dopo la distruzione del guest `lab02-169c161536014bd0b9cb1f79e21474ab` ha rifatto il deployment, riusato il file e completato il carico e finish. |
| Alice Timeline | `lab02-29b015efc8e94ee99dcdef4d75a9b239` ha generato e caricato il formato 195, SHA-256 `36601e5966d0fc1b1c4ca399f9cbfbcd7124f4f93d9cd9cf8f3e15b2a336b0a7`, due risposte, uscita 0 e finish. |
| 3.04 Timeline | `lab02-084d502ccad64411b382dae4aab312a1` ha raggiunto il menu TGC. Il primo controllo dei moduli WOW64 ha dato un falso negativo. Il secondo avvio nello stesso guest ha dato 12 risposte, uscita 0 e WARP nel nuovo system.log. Ricevuta, log e immagine in outbox/retry, separati dal fallimento originale. |
| 3.04 Core | I 16.429 file e il descrittore Core ricostruiti separatamente coincidono con le unità TGC effettivamente distribuite nella prova Timeline. Avvio singolo storico T14. Nessun nuovo avvio separato. |
| Loader Core | `lab02-6f54f95701404dd58d6a5e5cc1ed9a1b` ha completato startup e finish. Finestra Victoria 2 responsiva, menu TGC, driver d3d10warp.dll, Script Extender 0.1.0 e Performance Patch 1.0.0 caricati, uscita 0. |
| Loader Timeline | Catalogo, descrittore e 16.547 file ricostruiti dal bundle, digest dello snapshot `d5239a52b9e2facf9a17be0c91c30b7bfd7c72203b1b0c82a9af58e3efae22bc`. Avvio storico tgc0609-loader. Nessun nuovo avvio separato. |

Sui sei profili i test simulano piano, applicazione e verifica. Nei
confronti di composizione usare checkout dal bundle con
`core.autocrlf=false` come nel guest. I byte CRLF della working copy
host producevano una differenza spuria. Con Alice il guest ha esposto
RTX 4070 Ti SUPER e Microsoft Remote Display Adapter. Entrambi i
diagnostici hanno 0 errori e 320 avvisi. Gli inventari dei salvataggi
confrontano percorsi e contenuti dei file. Il primo avvio aveva creato
soltanto la directory vuota TGCAlice. Il controllo nativo corretto legge
la riga Graphics driver dal log del motore. L'enumerazione PowerShell
a 64 bit del processo a 32 bit mostrava solo il livello WOW64.

### Interruzione e recupero

La quota ha interrotto la supervisione durante la prima prova Core.
Al rientro, dopo oltre tre ore, il guest originale era vivo. Il worker
aveva concluso alle 09:32:47 locali, conservando deployment, scenario e
diagnostica mentre la supervisione era assente. I timestamp del log e
delle ricevute sono osservabili. Non è noto l'istante esatto del limite
di quota e la sopravvivenza osservata non è una garanzia per altre
terminazioni.

Dopo le cinque chiusure, una perdita di alimentazione segnalata
dall'utente ha interrotto la finalizzazione. Dopo il riavvio, controllo
dei digest delle richieste, confronto indipendente delle catene in
checkpoints e outbox per tutte le sessioni, verifica del payload della
cache Core e dei due hash della ripetizione 3.04. Tutti coincidenti,
inclusi i due esiti negativi originali. Il runner locale corrisponde
byte per byte alla copia della prova Loader. Confermata la persistenza
dei dati già pubblicati. Nessuna evidenza di ripristino di un processo
in corso durante una perdita di alimentazione.

Chiusura verificata senza variazioni sui 105 ambiti host di ciascun
guest (106 con cache), elenco finale vuoto. Le due preparazioni
superate prima del lancio sono contrassegnate not-run dopo verifica
host. I controlli coprono gli ambiti inventariati e non escludono
scritture transitorie. Gli screenshot nativi mostrano il menu TGC
parzialmente coperto da Start. Non qualificano interazioni o campagne.

In precedenza, dopo [tsdiscon](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/tsdiscon)
nel solo guest, due letture in stato Disc hanno misurato un aumento di
81.660.344 byte per il PID 2248. Heartbeat e riaggancio sullo stesso ID
verificati. Ricollegare prima della grafica. Una seconda generazione
Core verso un nome dedicato è stata interrotta dopo 5 secondi, senza
pubblicare un file né alterare l'originale. Le prove sono in outbox,
file disconnect.txt, disconnected.txt, reconnected.txt, post-load.json e
interruption.json. La quota e la disconnessione sono episodi distinti.

Conservati 74.987.527 byte di scenario riutilizzabili. La chiave
`5488e4d7a776e74e29eb3c0e8935c3e5375943ac17237555fb86cbaf0355d790`
ha consentito il caricamento nel nuovo guest perché il digest del
deployment `d676729cc8d2eaa6963cb394f4dd871a3cba20073bfcfa07a1d382f9917477fa`
coincideva. Il ripristino ha richiesto 0,41 s fra inizio della fase e
caricamento contro 22,62 s con generazione ed export. Dopo perdita del
guest restano le ricevute, non la radice gestita, lo stato transazionale
o la memoria dei processi. Rifare il deployment. Interruzioni interne a
checkout, apply o generazione non danno credito alla fase incompleta.

### Misure

Baseline private locali, digest della directory input verificato sui file
delle fonti qualificate. Non copiare questi asset nel repository.

- `lab02-57a5a94` · 16.588 file, 2.407.612.099 byte, preparazione una
  tantum 69 s. Digest `94e92a0fde778b3c41f26541ad26937d10cebf9096dc0fdd8b118145fecf40d8`.
- `lab02-native-57a5a94` · 16.378 file, 2.526.110.946 byte, preparazione
  68,9 s. Digest `37b57f1eb345a36b8064d2df7e9916eeef545434be3717db32074a7c16a63481`.
  La base Shared di tgc0703-v1 e le copie Loader di tgc0609-v2 coincidono
  sui 9.047 file comuni. I 15 file aggiuntivi sono il payload Loader 3.0.0.
  Usati i supplementi 3.04 e frontend già qualificati.

Secondi misurati da worker.log e ricevute. Input comprende il trasferimento
dell'eventuale ZIP e la verifica integrale. Apply include staging e
pubblicazione. Il totale da start all'archivio include le attese umane o
di supervisione e non include prepare.

| Prova | Input | Checkout | Copia e verifica gioco | Plan / apply / verify | Worker | Start → archivio |
| --- | ---: | ---: | ---: | --- | ---: | ---: |
| Core iniziale | 827,0 | 34,1 | 20,6 | 13,9 / 82,4 / 12,0 | 1.022 | 13.285 con interruzione |
| Timeline ZIP | 25,2 | 30,8 | 9,6 | 14,8 / 88,6 / 11,7 | 215 | 275 |
| Core ZIP e cache | 22,9 | 29,7 | 10,5 | 17,4 / 92,3 / 14,6 | 198 | 256 |
| 3.04 Timeline | 25,1 | 30,9 | 10,2 | 17,1 / 82,9 / 14,4 | 772 | 1.004 con ripetizione mirata |
| Loader Core | 26,5 | 31,7 | 9,3 | 18,2 / 93,9 / 14,9 | 789 | 861 |

La fase input Core è scesa del 97% circa. Il confronto dipende dalla
macchina e dalle cache OS. L'archivio senza compressione riduce le
operazioni per file sul mount, senza eliminare il costo dei byte o
dell'estrazione. Per 3.04 Timeline le dipendenze hanno richiesto 495 s
nel guest, per Loader 497 s. Nessuna installazione sull'host. La procedura ordinaria usa
cinque comandi principali oltre alla revisione, senza supervisione
continua tra dispatch e status. Nessun dato sul consumo della quota o
sul tempo attivo dell'agente. Per variazioni circoscritte verificata
l'invalidazione sintetica della cache al cambio di commit o pacchetto.
Nessuna simulazione completa aggiuntiva solo per cronometrare una modifica.


### Criterio di adozione

Adottare il percorso entro la copertura indicata. Conservare il
controllo del desktop e la revisione delle evidenze. Al prossimo
bisogno reale su Core 3.04 o Timeline Loader acquisire il primo
startup integrato di quel profilo. Nessun motivo per introdurre una VM
persistente sulla sola base del costo delle dipendenze. Suite generale
`python -B -m unittest discover -s tools/deploy/tests` con 156 test
superati e due esclusi per privilegi di creazione symlink. Dopo il
riavvio, 19 test mirati superati. Nessun cambio a gioco o motore.
Tooling specifico del fork, nessuna proposta upstream.

<a id="0708"></a>

## 07.08 · Economia e infrastrutture Alice

Qualifica tecnica superata. TGC 0eb72d5e214776c9f5e180dd5cec8d7648671fd8 e Alice 7a0d90237f50364a20c6f80ee5c1b37693e16614, Release SSE 197/48. In 07.09 questo motore sostituisce 2937c716 per entrambi i profili. Rigenerare gli scenari e iniziare nuove campagne. Nessuna migrazione dei dati agricoli. Il manifest del pacchetto completo in Q0708/candidate ha SHA-256 7ffada826ac7e5952997c033088c5599bba5ef8e41d0f65c789943d2252e90ba. Baseline tgc0708b con fixture proof, digest 398d1d6fa0f03762335fec64190301f359866a4d6d927517ab84d4729509e3b8. Nuove generazioni senza cache.

| Profilo e radice sotto Shared/mod | Sessione e SHA-256 scenario | Generazione / carico in secondi | Byte scenario / save |
|---|---|---|---|
| core+alice · TGCAlice | tgc0708-1f055b19fbbd4c7db70c0e740533393c · ec177e1a178c8407c837bf722258c45d96ee126172c797b8264942b6db2e4ec4 | 28,18 / 9,49 | 75.034.094 / 5.562.588 |
| core+alice+1966 · TGCAlice1966 | tgc0708-58c6bbff1b7b45d797635ee1cb7467a2 · d8e78314e4403c68da73807a856170a554653612cfa6aaef5f8b71082c29991f | 28,93 / 9,09 | 75.058.898 / 5.570.907 |

Entrambi passano plan, apply e verify in guest. Header con Shared e la sola composizione prevista. Diagnostica identica byte per byte al rispettivo 06.09, zero errori e 320 avvisi. Alice.exe risponde due volte, esce con 0 e conserva scenario e bookmark. Durate tra inizio fasi e ricevuta load, incluse esportazione e chiusura del processo. Finish archivia 15 file per sessione e verifica 105 ambiti host invariati. Nessun guest residuo.

In transfer/&lt;id&gt;/outbox/proof la sonda separata verifica due save e ricariche alla stessa data, rifiuto delle intestazioni 196 e 47, dimensioni 3.530 × 53 e stabilità di ruolo, capacità e bonus. Nove campi identici byte per byte nei save decompressi, comprese le matrici L e S. Università verificate fino a 6 e 8 in fixture con ricostruzione, coda e completamento. Q0708 conserva script, confronti e log. Il launcher strumentato misura le fasi economiche separatamente dal pacchetto. Nessuna campagna o qualifica grafica aggiuntiva. Per la taratura vedere [A3](../rebaseline_backlog.md#industria-07).

Il primo Core tgc0708-be02eadbcd3345e091fa47db3b11ccb5 fallisce al plan per mod vuota omessa. Conservare anche le directory vuote nelle baseline. Host-after negativo per due righe max_strength nel log Alice host durante le regressioni concorrenti. Guest chiuso, recover rifiutato, diagnostica in outbox/failure. Concludere le suite host prima delle impronte. La prima richiesta Timeline tgc0708-686e5c7a8a63427e8e1e3500f777bb98 non è stata lanciata. Evitare il riuso della baseline tgc0708. Applicare i [controlli preventivi](runtime_lab_operations.md#prima-di-prepare) anche alle fixture di persistenza.

## 07.12 — Ferrovie e geografia

Sessione tgc0712-f2f443a157d7454daff35b84c702639a, cc558a860dc2d75ad0428d9bcf45a375321971b5, baseline tgc0712-native 439b3e2d64e2d6836769c3090834ad32423fe4cfefc3e468dec2326bd86e8abc. Steam 3.04 senza Loader, SHA-256 62d48c204364dd706584777c2e2b3c7ab3c5f1dd0170872554943575d53d6648. WARP, vGPU disattivata. Worker Core + Timeline fino a startup, 14 file archiviati, nessun parziale. Prove manuali distinte in outbox/V1, inventario V1.sha256 della restituzione. Due uscite 0, finish completato e 105 ambiti host invariati. Nessuna nuova qualifica Alice.

1. Overlay diagnostico Q712, M10, 11 celle. RUS 500.000, quattro controlli liberi. La sonda legge N9/10/11, i flag registrano idonei rispettivamente 963, poi anche 994, infine anche 1747 con p1. Mai 990 già a L10. Con delivery.v2 due cantieri 38 prefinanziati, senza modifica dei livelli durante la prova. Al 7 gennaio 1836 ancora aperti. Al 17 Lubny 8→9, al 30 anche San Pietroburgo 9→10. Livelli e N11 persistono alla ricarica. Celle leggibili, mappa a 142% a L10. Binari fra nodi adiacenti non accertati.
2. A L8/9/10 infrastructure effettiva 1,136/1,278/1,420. Passo di throughput +21,3 punti, resa RGO +7,1 e supply +0,568. Con movement_cost = −0,04444444 il pannello mostra −119.580,8%, −134.528,4%, −149.476,0%. Ripetuto a L10 col secondo avvio. Fallisce la curva approvata. Causa interna e tempi di marcia non accertati. Applicare [07-D05](../technology_design.md#07-d05--specifica-industriale-0712).
3. Ricaricato lo stesso save f del 30 gennaio con Q712 e con Q712 + G712. Il 1° febbraio Trinidad conserva 9.489 occupati, 16% e 1,387 cotone. La quota passa da 0 a 4% nel legname di Novo-Arkhangelsk e da 2 a 11% a New Echota, a occupazione uguale fra rami. Velikiy Ustjug resta al 46%, Falkland senza occupati. Denominatori stimabili dalle percentuali, invenzioni e criminalità divergono in parte. Nessuna conclusione migratoria. Non usare oldtick, copia del 30 gennaio mentre un avviso impediva il salvataggio. Usare febold e febnew.

<a name="0713"></a>
## 07.13 — Movimento ferroviario

Sessione tgc0713-982323f2652c41069e35beebd1917b4c su 95dc03f086a0c253ce1912c29ec87f0417410b4a. Baseline tgc0713-native 91fb3cc5c00385dd0c967d7c20aa1131d6116a331ec3b7639d7a721fb3410e17. Stesso Steam 3.04 di 07.12, senza Loader, WARP. Worker Core + Timeline fino a startup, 14 file archiviati, nessun parziale. Prove manuali in outbox/V1 inventariate in V1.sha256 della restituzione. Tre uscite 0, chiusura confermata, 105 ambiti host invariati.

- Scartato il primo avvio. Malgrado le impronte corrette dell’overlay first, firststart.v2 restituisce 1,280 a L8. Non attribuire al candidato questa composizione. Nella copia diagnostica Q713 del carrier Timeline nel guest verificati buildings, GFX e DDS contro gli ingressi. Al caricamento f=0,142 e movimento −0,044 danno a L8/9/10 rispettivamente +170,4/191,7/213% di throughput, +56,8/63,9/71% di resa RGO, +4,54/5,11/5,68 di supply e −35,2/39,6/44% di movimento. q713start coincide con l’ingresso, q713end risalvato il 9 gennaio conserva 1,136/1,278/1,420.
- RUS 394, comandante 42, dieci reggimenti da 994 a 1003, entrambi L8. Dal 1° gennaio 1836 ancora in origine il 4 e a destinazione il 5 (serie 1798559114737557000 e 1798559143668675000). Controllo M8 senza livelli maggiori, 0,16 e −0,05, −40% a L8. Arrivo nel passaggio 3→4 (serie 1798568090902495200, fotogramma 22 in origine, 23 posizione aggiornata prima del calendario, 24 data aggiornata, controlend del 5 a destinazione). Quattro giorni contro circa tre. Nessuna deduzione lineare sulla velocità. Accolto il primo candidato, secondo non eseguito. La visuale non discrimina con sicurezza i binari. Qualificare con le risorse definitive in 07.14. Nessuna campagna di bilanciamento né qualifica della revisione integrata.

<a name="0714"></a>
## 07.14 — Immagini tecnologiche e infrastrutture

Revisione grafica 19776daee54e1537b0da07856cadb8f83017fbed. Perimetro e inventario in [07-G](../technology_design.md#grafica0714). La selezione delle immagini, il disegno dei binari e la leggibilità del livello 10 dopo caricamento richiedono osservazione in gioco. Controlli statici sui sei profili, una sessione isolata Timeline per motore. I file delle immagini comuni sono identici anche nelle composizioni senza Timeline. Le prove manuali oltre il worker restano nella rispettiva outbox/V1. Nessuna estensione della qualifica a campagne o ad altri eseguibili.

### Victoria II 3.04

Sessione tgc0714-8a366d84a0924c12b4089d04ad8b0f1a, baseline tgc0714-v 75b401fffbc4cf0c8e7a74aae2172ea54bd38c2d278a70e01a2fd6ec3251d121. v2game.exe 62d48c204364dd706584777c2e2b3c7ab3c5f1dd0170872554943575d53d6648, Microsoft Basic Render Driver, Core + Timeline. Dopo il worker deployment/startup, la prova manuale usa gli stessi due descrittori e first.v2 derivato da probe.v2 di 07.12, senza overlay grafico. Uscita 0, 14 file archiviati dal worker, 105 ambiti protetti invariati.

- 20/20 riquadri identici in RGB a (497,598), 165 × 185, serie event-1798586269225324800 e 1798586290795227100. La prima scansione esplorativa selezionava la riga successiva e lasciava tooltip in vista. Calibrare con un ID noto e spostare il puntatore in zona neutra prima della cattura.
- Tikhvin 8, Yamburg 9, Sankt-Peterburg 10. Corrispondenza esatta dei 1.200 pixel opachi per fotogramma a (53,641), serie 1798586393015819700 e 1798586316765331600. Tooltip movimento −35,2%, −39,6%, −44,0%. Dopo ricarica al 5 gennaio il 10 coincide ancora. A 8 e 9 i tooltip coprono gran parte dell'icona, confronto limitato ai valori e alla fascia sinistra esposta, serie 1798586741297764700 e 1798586705160353600.
- Il salvataggio iniziale ha livelli senza path nazionale russo. La rete si materializza dopo l'avanzamento. Il salvataggio del 5 gennaio 1836, SHA-256 cd2c1e2466e2278530e3da7b748ae796aee8c42384b5795da2bd011f5cdceb10, contiene 992–1004–1003–994–996–997 a livelli 8–8–10–10–9–9. Binari visibili in 1798586553876732400-7 e dopo ricarica in 1798586741297764700-13. Nessuna nuova risorsa di mappa necessaria.
- Percorrenza nativa 994→1003, RUS 1-i Armeiskii Korpus con comandante 42. Ordine già presente il 1° gennaio. Il segnalino lascia l'origine nel passaggio 3→4 (travel-1798586520942553000-10, fotogrammi 17–19). Il 5 è a Novgorod, previous=994, location=1003, dig_in_last_date 4 gennaio. Una prova di attraversamento, senza estrapolazioni sulla curva.

### Project Alice 7a0d9023

Sessione tgc0714-3b41a4395d7c4c65ab22fdda2e63705c, baseline tgc0714-a 352c40c357a037d2690b45c2a3e9c9c2639f175b2ac2b15785d5d28e5fdfebf2. Alice.exe Release SSE 38270ecb3ca328a0c87fef04a719401cb5d1d70ff161a98eecd0f415de245e56. Worker deployment, generazione 197 e caricamento del profilo core+alice+1966 senza cache, due risposte, uscita 0. La diagnostica dello scenario contiene quattro errori su due effetti tecnologici e 320 righe non vuote nella sezione avvisi. Vedere il [registro](../rebaseline_backlog.md#rischi0714) prima di qualificare la progressione. 15 file archiviati, 105 ambiti protetti invariati.

Prova grafica separata nello stesso guest. Q714.bin 36f7fbf0b7aa0d264b4edcec1239542564207af3e79cd9809f6dbd6deb7da622, radici gioco, TGCAlice1966, Q714. Quest'ultima è una fixture con sei sole storie provinciali e nessuna immagine. RUS in pausa al 1° gennaio 1836, salvataggio rail714.bin nella sottocartella TGCAlice1966Q714 (SHA-256 129242fcef93d5e350c2342525650d67be04102b97ba6cfa4465b1ce89089f2e). Riapertura dello stesso scenario e scelta esplicita di rail714, due uscite 0.

- Serie 1798587289041831800 e 1798587308933785700, pannello 1070 × 650 a (1000,550). Riquadro a (352,432) nel pannello, 20/20 identici in RGB.
- A (23,1407) 1.200 pixel opachi coincidenti per ciascuna cella 8, 9 e 10, anche dopo ricarica. Serie 1798587352812421700, 1798587376667013900 e 1798587612360512800. I tooltip distinguono i tre livelli. La legenda inglese del gradiente conserva erroneamente Level 6.
- Mappa infrastrutturale prima e dopo (1798587421791279600-4, 1798587648411013900-3). Rete continua visibile nelle zone delle coppie di pari e diverso livello. La prova A/B/A Railroad Networks (1798587482298151200-1, -4, -7) isola il disegno dalla colorazione. Non leggere ogni linea come un collegamento ferroviario esclusivo. Il renderer disegna anche connessioni fra province senza ferrovia. A zoom ravvicinato map.cpp 1317–1371 passa allo shader il maggiore dei livelli, e assets/shaders/glsl/wavy_textured_line_f.glsl lo usa nella modulazione del tratto. L'osservazione dimostra la continuità visiva, senza attribuire una geometria indipendente a ogni livello. Nessun test di marcia Alice.

<a name="0715a"></a>

## 07.15a — Throughput industriale nativo

Domanda circoscritta prima della qualifica. Il campo delle tecnologie registrato nel parser entra nel calcolo produttivo dopo il caricamento? L'analisi statica identifica il percorso, la prova distingue l'effetto con e senza disponibilità dei materiali. Nessuna campagna di bilanciamento.

- Sessione tgc0715a-018b255080b94abcb1c48a45f3fb8be6, baseline tgc0715a-v, SHA-256 462baf5a931359e18c7d368bc9d9db2f280ba802e7c479aa6ac7f1fe5c300f9b. Worker con checkout 19776daee, plan, apply, verify, startup e chiusura archiviati. Manifest 8a906ef24a8ee75406eda26267379ecbff83c4113f20fbb28ffc090dd3fae74f. Stessi dati giocabili di 702ac45fb. Uscita 0, host-after PASS 105/105. Conservare la ricevuta del desktop fuori dall'outbox prima di dispatch. Una prima ammissione rifiutata per outbox non vuota è stata ripetuta dopo l'archiviazione della ricevuta.
- Victoria II 3.04 SHA-256 62d48c204364dd706584777c2e2b3c7ab3c5f1dd0170872554943575d53d6648. CTechnology 0x56A330 → CTechStatistics 0x56D450, token 0x20B → 0x56DD55. Scrittura per ID a 0x56DE30. Accumulo nazionale 0x56CDAF. Il ciclo produttivo di 0x4EE990 legge a 0x4EECC9–0x4EECE1 l'offset 16 × (23 + 4 × categoria + fattore), cioè 0x1D0 per fabbrica 1 e throughput 2. La conversione e la somma precedono il prodotto a 0x4EED76.
- Nel guest partire da probe.v2 di 07.12, RUS, 1 gennaio 1836. In ENG.technology aggiungere resilient_baseload_planning nel controllo oppure numerically_controlled_machining e high_temperature_alloys nella prova, ciascuna con {1 0.000}. Entrambi ricevono factory_output +0,02. Confrontare produces di state_buildings per tipo e state_province_id a parità di data, occupazione e livello. Conservare il primo intervallo senza disponibilità garantita. Nei due salvataggi del 2 gennaio early715 e test715 lo stabilimento 268 passa da 32,77502 a 32,27472 per steel, da 4,12463 a 4,08255 per machine_parts. Anche al 3 gennaio (base715 e warm715) la produzione realizzata non cresce sistematicamente. Lo stesso tempo di attesa non garantisce la stessa data.
- Ripetere dal 1° gennaio portando a 1000,00000 ogni voce di stockpile già presente nelle sole 17 fabbriche ENG di acciaio, parti meccaniche e cemento. Risultati al 2 gennaio in V1/amplecontrol.v2 (680c0778346d0f314e48d71db06c9a72a80ba3fc42c538df96b2307e6a6148c0) e V1/ampletest.v2 (bc294e4840def55888244811ba3357ca0893e6b32eaee50e34d7e8f10651e813). Produzione maggiore in 7/7 acciaierie e 5/5 fabbriche meccaniche, invariata in 5/5 cementifici. In 268 a livelli 4/4/2 e occupati 14889/7012/5817 si osservano 51,74268 → 56,36719, 4,46606 → 4,66553 e 3,07681 invariato. Incrementi sul fattore preesistente, senza promessa di variazioni percentuali identiche del prodotto finale. I salvataggi confermano gli ID dopo caricamento. Nessuna prova autonoma di ricerca nativa completa.
- Esito A1. Candidato Alice locale c11e519f con A7, legenda e4c33eb2 e throughput. MSVC SSE Debug e Release, 39 casi e 1.600 asserzioni per configurazione. Scenario 198, save 48. Il checkpoint resta 7a0d9023. Vedere [contratti e limiti](../technology_design.md#lezione0715a). Verifica completata in [07.15b](#0715b).

<a name="0715b"></a>

## 07.15b · Qualifica integrata di Industria

**Perimetro Full.** La nuova lista per tecnologia cambia il formato e la ricostruzione. TGC a4b05db1e82d0bcd004c10de43e5b0b9649fe896, Alice c11e519f0971bffe7a4127284923e575884fc7e7, tree 1cc29f11c3d883b711a2de2a2075c79874ef48c0. bdc02da2 aggiunge solo documentazione. Candidato separato 2026-12-30-c11e519f-win64-sse-runtime, SHA-256 di SHA256SUMS.txt 45141b1c2efcc787e6cc79daaa3e943c1b7001fe6109826ed41cf94b4443fdba. Durante la qualifica era adottato 7a0d9023, 197/48. In 07.15c è stato adottato lo stesso pacchetto c11e519f, 198/48. Le ricevute restano immutate. Nessuna installazione operativa.

Q0711 MSVC x64 SSE Debug e Release. Per configurazione 190 casi censiti, selezione integrata 07.08 più goods_throughput, factory_throughput e rail_legend. 121 casi Catch2, 10.685 asserzioni e 120 CTest pass. State eligibility cost for empty regions è nascosto e gira in Catch. Pacchetto di 719 file, 141 Lua invariati. In caso di nuovi asset rigenerare il glob CMake e verificare il piano Ninja. Qui sono bastate sei copie aggiuntive per configurazione. Il tentativo iniziale è stato fermato prima dell'assemblaggio.

TGC 224 test generali più 171 di deployment (28 profili Alice, 11 Extender, 108 deployer, 24 laboratorio). 393 pass, due skip WinError 1314 per symlink. Timeout di tasklist durante il link nella prova di alterazione dei mount, ripetizione isolata pass a build finite. Validator 25 aree pass, audit adottato 0/1708/2987 come 07.14. Drift nelle due direzioni da cc558a86 con --fail-on-warn, 0 FAIL e 0 WARN. Sei cataloghi statici, 35/146 e 60/176 industriali. Contenuto giocabile identico a 19776daee. Valgono le prove native 07.14–15a per le proprietà osservate. Corrispondenza di eseguibile, bootstrapper, DLL e INI dei due Loader con gli ingressi tgc0609-v2. Nessun nuovo avvio nativo o Loader.

| Profilo | Sessione e baseline SHA-256 | Scenario 198 SHA-256 | Generazione | Caricamento |
|---|---|---|---|---|
| core+alice+1966 | tgc0715b-e3b8009115a346129ae871dcd571d119 · 2a3c7861b1c7d66d8c921b5b41a765a5113241bc0b7bf72dbbf05f48b235f8cc | 3535bdbdf5f77b86ba87a3704c68bcc4737a88be9e539d762876f64582b127f8 | pass | pass |
| core+alice | tgc0715br-24d928d470004f04a2bb04fe9f48256a · 5205f40e7413377dc6418e13e7561e08aab0d2b6f7e79accbadd1d449108c2ed | c6dadfc8f179ac52a00ae7d0338d5a2914561c342a73e843fd6509ec5b1742ee | pass | pass |

Worker prepare → launch → dispatch → status → finish con plan, apply e verify isolati. Due risposte per finestra, uscita 0, quindici file archiviati per sessione e 105 ambiti invariati. Rispetto a Timeline 07.14 stessi 320 avvisi nello stesso ordine e quattro errori eliminati. Core mantiene i 320 avvisi di 07.08 nello stesso ordine, senza errori.

**Sonde.** In Q0715b conservare frozen.json, package.py, test.ps1, full.cpp, guest.py, replay/, receipts.py e i due inventari. In transfer di ogni sessione usare outbox/proof e outbox/V1 oltre ai checkpoint del worker. La sonda apre lo scenario generato e usa fill_unsaved_data dopo ogni lettura. Su 3.530 province e 53 merci confronta potenziale, terra, posti, ruoli e bonus. Due scritture e ricariche compresse save 48 per profilo, checksum di scenario coincidente. Nessun avanzamento o prova di migrazione.

| Timeline, nazione 104 | Throughput specifico | Scala nuova | Efficienza a scala 1 |
|---|---|---|---|
| machine_parts 21, tecnologia 262 e poi invenzione 795 | 0 → 0,05 → 0,08 | 0,05 → 0,10 → 0,13 | 0,5 → 0,525 → 0,54 |
| steel 19, tecnologia 274 e poi invenzione 451 | 0 → 0,10 → 0,20 | 0,05 → 0,15 → 0,25 | 0,5 → 0,55 → 0,60 |
| cement 20 | 0 | 0,05 | 0,5 |

Throughput nazionale generale nullo, factory_output 0,01 → 0,03 solo con numerically_controlled_machining. Nessuna modifica alle unità nei due gruppi. Le invenzioni solid_state_control_systems e bessemer_steel si sommano una sola volta. Core conserva bessemer_steel senza le due tecnologie Timeline. Non interpretare le variazioni di scala come produzione immediata.

**Università.** Il primo full09 si ferma prima degli ordini per il riferimento 856 di 07.08. Da 0eb72d5e2 il file industriale aggiuntivo passa da 33 a 30 invenzioni. Ricontati i sei cataloghi, 623 e 853. Conservato il negativo, corretto solo il riferimento nella sonda e riaperto il medesimo scenario esportato con hash verificato in replayTL. Ordini, sezione di salvataggio, completamento e ricerca superano 32 asserzioni per profilo, massimi 6 e 8.

**1493.** In establish_the_kaiping_tramway testati allow ed effetto compilati con proprietario civilizzato, stato capitale saturo, livello 1 e massimo mondiale 5. Con N1, controllo mancante o tetto fisico raggiunto nessun addebito. A N2 e controllo presente livello 1 → 2 e tesoro 100.000 → 25.000. Il filtro del sito precede sia il pagamento sia l'opera. Prestigio, riforma eventuale, tecnologia e flag non autorizzano da soli la spesa. Potential e riforma verificati solo nello script. Non estendere il risultato a tutti i percorsi incivili o alle costruzioni estere.

**Riscontro UI in pausa.** V1/map.png in entrambi i guest, Level 6 e Level 10, V1/cnmap.png in Core, 6 级. Numero e unità invertiti in zh-CN, spazio sufficiente, legenda centrata e colori conservati. Il menu presenta otto lingue con locale.txt. I dodici file mapmodes.csv includono anche hu-HU, it-IT, nl-NL e pl-PL, senza implicare dodici opzioni selezionabili. Nessun nuovo supporto linguistico richiesto.

A7 in V1/t1.png su Timeline, scala 128,70% e totale 73,92%. In Core caricare LondonA7.bin, Londra, industrie, munizioni, tooltip delle unità di produzione (V1/facs.png e a7.png). Sette fabbriche portate a 50.000 posti, dieci livelli ciascuna. In proof/a7ui.log scala 1,10 e totale uguale alla produzione per tutte. Per le munizioni 0,638073, UI 63,81%, base 101,84%, scala +110,00%, locale 100%, abitazioni 56,9%. Il segno + della stringa storica può risultare ambiguo. È un fattore 1,10, incremento del 10%. Riesaminare il testo con le localizzazioni. Non estendere alle altre stime.

La chiusura manuale è confermata dall'assenza dei processi nel guest, senza codice numerico restituito per le due finestre manuali. I codici 0 riguardano il worker. Nessuna prova di campagna, migrazione o equivalenza economica fra motori.
