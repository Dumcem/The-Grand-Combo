# Operazioni e archivio del laboratorio

[Isolamento e ammissione](runtime_lab.md) · [Matrice, fixture e ricevute](runtime_lab_matrix.md)

## Punto di ingresso locale

Dalla working copy canonica, in una sessione Windows ordinaria con Git e
Python 3.11+ disponibili, risolvere la radice di archivio su disco locale.
In AppContainer verificare che Local AppData risolva la destinazione host
attesa. Usare un percorso assoluto verificato se è reindirizzato.

```powershell
$lab = Join-Path ([Environment]::GetFolderPath('LocalApplicationData')) 'TGC-Runtime-Lab'
$tool = 'tools/deploy/runtime_lab.py'
```

| Directory | Contenuto |
| --- | --- |
| `baselines/` | `index.json` per trovare gli input inventariati, stato delle dipendenze, catalogo dei percorsi protetti e cache scenari. |
| `fixtures/` | Dati sintetici immutabili, ricetta e impronte. |
| `sessions/<id>/` | Riepiloghi, file `.wsb`, controlli host, manifest e, per le esportazioni archiviate, file grezzi in `raw/`. |
| `transfer/<id>/` | Richiesta e outbox di una sessione. Le ricette con esportazione propria possono conservare qui la ricevuta e il suo payload. |
| `scratch/` | Copie sacrificabili create dagli strumenti. |

Per inizializzare un archivio creare queste directory fuori da checkout,
Steam, profili di gioco, cartelle sincronizzate e directory temporanee.
Inventariare i percorsi host con etichette e percorsi assoluti in
`baselines/host-protected-paths.json`. Includere stato e journal del deployer.
Rivedere l'elenco dopo spostamenti di Steam, profili o target. Gli inventari
storici possono contenere alberi completi e percorsi espliciti selezionati.
Seguire il [perimetro di ammissione](runtime_lab.md#ammissione-al-primo-avvio).

`python -B $tool rebuild-smoke --lab-root $lab --run <nuovo-id>` riusa
`sentinels-v1`, crea, modifica e rimuove sentinelle in una copia sacrificabile,
ricostruisce la baseline e confronta i percorsi protetti. Controlla il
tooling sul filesystem host. Gli exit code sono 0 per il passo riuscito,
1 per errore e 2 per un cache miss.

<a id="preparazione-gratuita-di-windows-sandbox"></a>

## Preparazione di Windows Sandbox

Windows Sandbox richiede `Containers-DisposableClientVM` su un host idoneo.
Se la funzionalità è da abilitare, occorrono diritti amministrativi e può
servire un riavvio. Verificare che il client possa avviare un guest con
console osservabile. [Requisiti Microsoft](https://learn.microsoft.com/en-us/windows/security/application-security/application-isolation/windows-sandbox/windows-sandbox-install)

1. Preparare una baseline `admission-v1` con sole sentinelle. Generare la
   richiesta, il file `.wsb` e la prima impronta host.

   ```powershell
   python -B $tool sandbox-config --lab-root $lab --run admission-01 `
       --baseline admission-v1 --commit HEAD --engine victoria2 --profile core
   python -B $tool host-check --lab-root $lab --run admission-01 --phase before
   ```

2. Ispezionare `sessions/admission-01/session.wsb`. Il generatore imposta
   Protected Client, rete e reindirizzamenti disabilitati e
   `<vGPU>Disable</vGPU>`. I due ingressi dedicati `C:\TGCInput` e
   `C:\TGCRequest` sono in sola lettura. `C:\TGCOutbox` è la cartella
   scrivibile dedicata, inizialmente vuota. Avviare il guest con console
   osservabile. [Configurazione Microsoft](https://learn.microsoft.com/en-us/windows/security/application-security/application-isolation/windows-sandbox/windows-sandbox-configure-using-wsb-file)
3. Provare creazione, modifica e rimozione delle sentinelle sui due
   mount di ingresso e verificare sia il rifiuto delle operazioni sia la
   stabilità dei file host. Scrivere una sentinella nell'outbox e verificare
   il solo effetto previsto sull'host. Verificare l'inaccessibilità dei
   percorsi personali e del resto dell'archivio. Creare, modificare e
   rimuovere sentinelle nel workspace e nelle Known Folders del guest.
   Conservare comandi, esiti e prova osservabile della console.
4. Esportare e chiudere. In un secondo guest con gli stessi input e un
   nuovo ID, riscontrare che le modifiche guest siano scomparse, gli
   ingressi coincidano e l'outbox sia vuoto. Eseguire `host-check --phase after`
   dopo ogni chiusura. Il comando confronta anche i mount dichiarati in
   sola lettura. Occorre la verifica nel guest per qualificare i permessi.

## Preparazione di una baseline motore

Dopo la qualifica sintetica, creare `baselines/<id>/input/` con copie
dedicate del materiale utilizzabile nel guest offline. Escludere salvataggi
personali, dati Steam utente, cache, payload TGC precedenti, link e stati
di deployment. Registrare provenienza, release, impronte, dipendenze e
condizioni di avvio. Usare soltanto asset, distribuzioni e guest per cui
siano già documentati i diritti d'uso.

- Creare `checkout.bundle` con
  `git bundle create <nuovo-percorso-assoluto> <ref>`. Usare un ref che
  contenga il commit da distribuire e riusare il bundle finché lo contiene.
- Per Victoria II, `games/Shared` contiene la copia di gioco 3.04. Usare
  `games/Loader` e `games/Loader1966` per le due copie con DLL e INI
  propri. Basta preparare i profili richiesti. Verificare prima i
  [prerequisiti di avvio](#victoria-ii-e-loader).
- Per Alice usare dati base di Victoria II e il pacchetto completo del
  checkpoint adottato, seguendo la [procedura Dumcem](#alice-dumcem).
- Fornire Git e Python disponibili offline nel guest con versione e
  impronte note. Stagiare `runtime_lab.py`, `deploy_tgc.py` e
  `snapshot_runtime_paths.py` sotto `input/tools` dalla revisione di
  tooling scelta. Il deploy effettivo usa il deployer nel checkout del
  commit da provare.
- Tenere fermi gli input dalla creazione del file `.wsb` alla chiusura.
  Il generatore registra l'impronta e rifiuta input con link. La presenza
  del file di configurazione attesta solo la preparazione della richiesta.

<a id="lab02"></a>

## Procedura ordinaria

`prepare → launch → dispatch → status → finish`

Prima di avviare un nuovo lavoro consultare la [ripresa](#ripresa).
Dopo una perdita di supervisione controllare il worker e i checkpoint
anche se la shell originale è terminata. Riservare il flusso manuale a
diagnosi, eccezioni motivate e operazioni non supportate.

Usare le [variabili locali](#punto-di-ingresso-locale) e una working
copy pulita. Consultare la [copertura per profilo](runtime_lab_matrix.md#lab02)
prima di estendere le conclusioni. Per interventi minimi o ordinari
applicare AGENTS.md. Nessuna campagna implicita.

### Working copy e worktree paralleli

Eseguire i comandi dalla radice di un worktree pulito che contenga il
tooling adottato. Se il worktree del mandato ha modifiche locali o una
baseline vincolata, lasciarlo intatto. Dopo aver verificato il riferimento
remoto, usare un worktree pulito esistente oppure crearne uno con
`git worktree add --detach <percorso-libero> origin/master`. Passare
a prepare lo SHA completo **del commit del mandato** disponibile nel
repository e nel bundle. Le modifiche non registrate non sono incluse.
Al primo checkpoint pulito aggiornare il branch interessato secondo il
suo piano di integrazione. Su master usare `git merge --ff-only origin/master`
solo se la storia lo consente. Non spostare né nascondere lavoro altrui.

### Prima di prepare

1. Completare build e test host. Attendere la chiusura dei processi e delle scritture
   prima di host-before. Su Windows il controllo con tasklist blocca tests_project.exe,
   tests-debug.exe e tests-release.exe. Serve accesso all’inventario processi.
   Prima delle regressioni Windows verificare che `tasklist.exe /FO CSV /NH`
   riesca nello stesso contesto di esecuzione. Se l'inventario è negato dal
   contenitore, conservare l'errore e ripetere da un contesto host autorizzato.
   Non disattivare la guardia o interpretare l'errore come assenza di processi.
   Il controllo per nome non copre rinomine o avvii successivi. Fino a host-after
   evitare ogni scrittura concorrente, incluso data_dumps/console_log.txt.
2. Creare un nuovo input con una copia ricorsiva che conservi anche le directory
   vuote (per esempio shutil.copytree su sorgenti già verificate senza link).
   Per tutti i profili di deployment verificare nella radice scelta v2game.exe
   e le directory mod, common, history e map. Conservare gfx/models se presente,
   anche vuota. La sua assenza da sola non viola il contratto del deployer.
   Il trasporto packed registra anche le directory. Non riparare copie già censite.
3. Includere prima del digest bundle, strumenti e sonde. Per riprodurre [07.08](runtime_lab_matrix.md#0708)
   usare tgc0708b e il suo bundle per 0eb72d5e. Per un commit assente dal bundle
   qualificare una nuova baseline. Conservare in Q0708 full.cpp, full.ps1, guest.py,
   trace.cpp, trace.py, compare.py e savecheck.py. Confrontare proof con inventoryB.json.
   Ricostruire i derivati con fill_unsaved_data prima dei confronti dopo il carico.
   Rivalutare al cambio di layout, build o dati. Tenere separato il launcher strumentato.
4. Prima di avviare il guest, launch ricontrolla le impronte dei mount di sola lettura
   (input, richiesta e cache selezionata) e della sorgente anche con ZIP.
   In caso di differenze conservare la diagnosi e ripartire con un nuovo ID
   e input integri. Restano obbligatori i controlli in guest e host-after.

### Verifica della sessione protetta

Dopo launch e prima del dispatch, se la cattura è inaffidabile o il desktop
è ancora in avvio, verificare con
l’ID restituito da Sandbox la risposta della CLI e la sessione interattiva.

~~~powershell
$check=wsb exec --id $id --run-as ExistingLogin -c 'powershell.exe -NoProfile -Command "$ErrorActionPreference=''Stop''; $e=Get-Process explorer; $d=Get-Process dwm; if(!$e.Responding -or !$e.SessionId -or $e.SessionId -notin $d.SessionId -or !(Get-Process -Id $PID).SessionId.Equals($e.SessionId) -or !(Test-Path C:\TGCRequest\request.json)){exit 2}; exit 0"' --raw | ConvertFrom-Json; if($LASTEXITCODE -or $null -eq $check.ExitCode -or $check.ExitCode -ne 0){throw 'desktop not confirmed'}
~~~

In 07.13 ExistingLogin ha restituito 0x80070520 alla prima ammissione.
Se la sessione interattiva non è ancora pronta, attendere e verificare di nuovo
il desktop sullo stesso ID. Prima di ritentare manualmente controllare status,
ammissione, outbox vuota e assenza di worker. Se esistono attività o evidenze,
riprendere dai checkpoint senza rilanciare il lavoro.

Nelle prove manuali con overlay, controllare un valore discriminante dopo il caricamento. Le sole impronte non provano la precedenza. Per i salvataggi controllare anche la data interna e distinguere una copia dell’ingresso da una nuova scrittura (07.13).

L’esecuzione di un comando attesta vitalità. Explorer responsivo e DWM
nella stessa sessione non zero del comando ExistingLogin attestano un desktop
disponibile. Per Alice richiedere separatamente i due riscontri del processo
nel load. Nessuno di questi controlli attesta che la finestra sia visibile
o correttamente disegnata. In assenza di osservazione diretta o cattura
attendibile lasciare aperto il controllo grafico.

### Avvio

Selezionare una baseline ammessa con digest indipendente, verificare che
il bundle contenga il commit e che ci sia spazio per trasporto, estrazione,
checkout, stato ed export. Il runner proviene dalla working copy, il
deployer dal commit richiesto. Per riprodurre le prove locali del 21 dicembre
usare il bundle di `7a38cd2de` e le [identità archiviate](runtime_lab_matrix.md#lab02).
Per revisioni successive preparare una nuova baseline se necessario.

Impostare `$commit`, `$baseline` (nome sotto baselines), `$digest`
(SHA-256 dell'inventario qualificato) e `$workstream` (ID breve del
mandato in minuscolo). Esempio per Alice Core con il checkpoint adottato.

~~~powershell
$job = python -B $tool prepare --lab-root $lab --workstream $workstream --commit $commit `
  --baseline $baseline --baseline-sha256 $digest --packed --profile core+alice `
  --engine-revision c11e519f0971bffe7a4127284923e575884fc7e7 `
  --scenario-version 198 --vgpu --task load | ConvertFrom-Json
if ($LASTEXITCODE -or !$job.run) { throw 'Preparazione fallita' }
$op = @('--lab-root', $lab, '--run', $job.run)
Get-Content "$lab/sessions/$($job.run)/session.wsb"
# Dopo aver verificato isolamento, mount e grafica
python -B $tool launch @op
# Dopo aver osservato il desktop e verificato il confine applicabile
python -B $tool dispatch @op --admit
python -B $tool status @op
# Solo dopo exported e revisione del risultato
python -B $tool finish @op
~~~

Verificare il codice di uscita dopo ogni comando. Prepare include
host-before. Launch rinvia se esiste un guest e registra l'ID prima di
connect. Dispatch con `--admit` ripete i controlli standard di utente,
Known Folders, mount e video. La sonda grafica copre gli adattatori
osservati localmente. Su altri host rivalutare i criteri. Con ammissione
manuale già registrata usare dispatch senza quel flag. L'outbox deve
essere libera. Il worker usa ExistingLogin e log proprio. Nessun retry
automatico. Finish verifica l'identità nel guest, ferma il solo ID della
richiesta conclusa, controlla l'elenco, confronta le impronte host e
archivia. I punti di revisione restano espliciti.

| Prova | Selezione e input |
| --- | --- |
| Solo deployment | `--task deploy` sui sei profili con radici dedicate secondo la [tabella](runtime_lab.md#radici-e-prerequisiti). |
| Alice | `core+alice` o `core+alice+1966`. Shared pulita con pacchetto completo integrato, inclusi BUILD.json e SHA256SUMS.txt. Per candidati indicare commit di BUILD.json e versione corrispondente. `scenario` si ferma dopo la generazione. `load` richiede due risposte, uscita 0 e conservazione dei file di scenario e salvataggio. Esaminare anche scenario_errors.txt. |
| 3.04 e Loader | `--task startup` con `core`, `core+1966`, `core+extender` o `core+extender+1966`, senza parametri Alice o vGPU. Shared comprende supplementi game e frontend. La baseline include native/redist e native/loader per Loader. Replicare le [dipendenze qualificate](#victoria-ii-e-loader) nel solo guest. Verificare immagine, driver in system.log e log dei plugin prima di attribuire l'avvio. |

`--fixture` è un riferimento di provenienza. Il trasporto `--packed`
crea o verifica baselines/lab-packs/<digest> con ZIP senza compressione e
Python di bootstrap. Conservare soltanto cache con provenienza nota.
L'inventario completo estratto nel guest deve coincidere con il digest
originario prima del checkout. Usare il percorso senza archivio per
diagnosticare il trasporto. Git ha un'ora per comando, il deployer due
per fase e il launcher 20 minuti. L'export richiede 64 MiB aggiuntivi
di margine oltre ai dati del delta.

### Ripresa

1. Elencare `Get-ChildItem "$lab/sessions" -Directory -Filter "$workstream-*"` e scegliere il valore di `$run` dalla richiesta.
   Ricostruire `$op = @('--lab-root',$lab,'--run',$run)`. Leggere
   summary.json, sandbox-start.json, status e transfer/<id>/outbox/worker.log.
   L'heartbeat ogni minuto indica vitalità. Confrontare fase e contatori
   del PID guest prima di diagnosticare uno stallo. Con guest vivo usare
   `wsb connect --id <id>` e verificare la richiesta. Evitare doppi avvii.
   Con launch-intent senza ID accertare la proprietà mediante `wsb list --raw`.
2. Waiting indica ammissione o avvio da controllare. Unfinished con guest
   vivo richiede osservazione. Interrupted senza checkpoint impone una
   nuova prova. Recoverable conserva fasi. Failed richiede diagnosi della
   prima fase fallita. Exported attesta integrità provvisoria. Non utilizzare
   .partial o export con hash difforme. Mai eseguire file dell'outbox sull'host.
3. Per errore o interruzione verificare i processi, conservare i log, seguire
   la [chiusura per ID](#verifica-della-chiusura-da-cli) se necessaria.
   Dopo la scomparsa del guest acquisire una volta
   `python -B $tool host-check @op --phase after`, poi
   `python -B $tool recover @op`. Anche con stato failed e codice 1,
   archived=true indica conservazione della diagnostica, senza promuovere
   la prova fallita. Ripetere recover con la stessa outbox è sicuro.
4. L'archivio sessions/<id>/checkpoints conserva le ricevute. Ricostruire
   il deployment se il guest è perso. Per uno scenario generato e verificato,
   dopo revisione di diagnostica, header e bookmark, usare
   `python -B $tool cache-scenario @op`. In una nuova prepare con
   `--task load --cache-key <chiave>` il guest confronta commit, baseline,
   motore, pacchetto, profilo, parametri, manifest e scenario prima del carico.
   Una voce riusata continua a dipendere dal payload in cache. Mantenere
   l'originale e la sua provenienza. Un cambio di commit invalida il riuso
   diretto dello scenario. La build del motore resta separata.

## Sessione motore e riuso

Procedura manuale per diagnostica e riproduzione storica. Usare
[il worker](#procedura-ordinaria) per tutte le operazioni supportate.
I comandi guest-export e archive-export riguardano il vecchio formato
di export e non sostituiscono finish o recover.

1. Generare la configurazione con `sandbox-config`, ID di baseline e
   sessione, commit, motore e selezione. Acquisire
   `host-check --phase before`, aprire la Sandbox e ripetere i controlli
   di ammissione applicabili. Con la CLI, dopo `wsb start` collegare
   `wsb connect --id <id>` usando l'ID restituito. Il guest elencato può
   essere ancora privo di sessione utente e in attesa del LogonCommand.
   Per una configurazione con vGPU abilitata,
   qualificare separatamente il confine e verificare l'adattatore
   effettivamente esposto nel guest.
2. Dalla console guest, dopo avere osservato il confine, salvare
   `C:\TGC-Lab\admission.json` con `status: "pass"`,
   `request_sha256` dal riepilogo della configurazione e i riferimenti alle
   prove osservate. La ricevuta collega l'ammissione alla richiesta.
3. Per Victoria II e Loader seguire il flusso versionato qui sotto. Per
   Dumcem applicare la procedura esplicita nella copia isolata. Conservare
   in `C:\TGC-Lab\Evidence` revisione, profilo, piano, ricevute, log e
   osservazioni con i criteri della [matrice](runtime_lab_matrix.md).
4. Chiudere i motori. Per il flusso versionato, dal guest usare
   `python -B $tool guest-export` con
   `$tool = 'C:\TGCInput\tools\runtime_lab.py'`.
   Il comando esporta `Evidence` in un nuovo sottopercorso dell'outbox
   e produce `export-sha256.json`. Attendere la ricevuta e poi chiudere
   il guest. Dall'host, con lo stesso `--lab-root` e `--run`, eseguire
   `host-check --phase after` e `archive-export`. Quest'ultimo richiede
   controllo host positivo, confronta il trasferimento con la ricevuta
   e lo pubblica in `sessions/<id>/raw`. Conservare un eventuale drop
   non verificato per diagnosi.

<a id="condizioni-per-i-due-profili-loader"></a>

### Victoria II e Loader

Passare `--engine victoria2` con `core`, `core+1966`,
`core+extender` o `core+extender+1966`. Nel guest lanciare
`python -B C:\TGCInput\tools\runtime_lab.py guest-deploy`. Il comando
verifica l'impronta, clona il bundle nella copia guest e usa
`plan → apply → verify`. Controlla commit, profilo, percorsi e blocker
del piano. Si arresta se è richiesta adozione. Per Loader scrive
`userdir.txt` in ASCII senza terminatore, con la cartella privata del
profilo. Avviare in finestra e usare solo il descrittore del profilo
Loader, oppure i descrittori condivisi nel [loro ordine](local_deployment.md#profiles-and-runtime-policy).

Per la copia Steam 3.04 x86 gli input qualificati comprendono gli asset
Heart of Darkness completi, le librerie x86 incluse nella distribuzione
(in particolare `ggcoins.dll`), il DirectX fornito col gioco e i runtime
Visual C++ richiesti da Lua e TBB. Il crash a `v2game.exe+0x005EE877`
era riproducibile anche senza mod con una copia incompleta. Il menu e la
partita offline in finestra sono diventati stabili aggiungendo la libreria
originale `ggcoins.dll` nella sola copia guest.
[Identità e ricetta archiviate](runtime_lab_matrix.md#victoria-ii-e-loader)

<a id="controllo-della-configurazione-grafica"></a>

Per WARP mantenere `vGPU` disabilitata e verificare l'adattatore remoto
Microsoft nel guest e `d3d10warp.dll` nel log. Il vecchio spelling XML
`VGpu` lasciava esposta la GPU host. Una disconnessione della console può
lasciare il guest attivo. Verificare l'ID e riconnettere la console prima
di attribuire un errore grafico o di input al motore. Nelle evidenze
archiviate alcune anomalie si sono risolte al rilancio con console
connessa. La causa grafica non è stata isolata.

Per Loader verificare hash di DLL e INI e inizializzazione di entrambi i
plugin. Il banner del bootstrapper 1.1.0 è coerente con il bundle 3.0.0.
Conservare distinti cache, log, salvataggi e CB generato, quindi verificare
il deployment dopo la prova se il caso lo richiede.
[Composizione e dipendenze](script_extender_profile.md#dipendenze-e-contenuti)

### Alice Dumcem

Usare [la procedura ordinaria](#procedura-ordinaria) per i profili assemblati. La procedura
esplicita seguente serve alla riproduzione delle vecchie ricevute con
pacchetto separato. Per identificare i binari consultare il
[pacchetto verificato](https://github.com/Dumcem/Project-Alice/blob/tgc/docs/tgc_fork_maintenance.md#windows-runtime-packages).

1. Clonare il bundle in una radice guest separata, estrarre il commit
   previsto in detached HEAD e impostare `origin` all'URL canonico
   `https://github.com/Dumcem/The-Grand-Combo.git`. Verificare commit,
   working tree e impronte degli input. Invocare direttamente il
   `deploy_tgc.py` di quel checkout con
   `--profile core+alice` oppure `--profile core+alice+1966`.
   Riesaminare il piano e conservare `plan`, `apply` e `verify` come
   indicato nel [ciclo di sessione](runtime_lab.md#ciclo-per-una-sessione).
2. Dal working directory della copia di gioco, scegliere il singolo
   descrittore assemblato nel launcher oppure invocare
   `launch_alice.exe -modsMask <nome> -outputScenario <nome.bin> -autoBuild`
   su un target che espone solo l'assemblato previsto. I nomi sono
   **TGC - Project Alice** e **TGC - Timeline Extension (Project Alice)**.
   La maschera cerca una sottostringa. Il vecchio nome Timeline includeva
   quello Core, i due nomi attuali sono distinti. Verificare che un solo
   descrittore corrisponda e leggere le radici effettive dall’intestazione. Usare uno scenario nuovo per ogni profilo,
   preservare la diagnostica precedente e conservare `scenario_errors.txt`,
   hash, versione dello scenario e gli eventuali bookmark generati.
   Verificare la selezione delle radici prima di attribuire i diagnostici
   al profilo. [Launcher della ricetta storica `f126b642`](https://github.com/Dumcem/Project-Alice/blob/f126b642cff401e229765c1f29486eaa3ba0e616/src/launcher/launcher_main_win.cpp)
3. Registrare generazione e caricamento separatamente. La qualifica
   del checkpoint usava una finestra iniziale responsiva e uscita 0.
   Un errore `WGL_ARB_create_context` ha richiesto la configurazione
   offline con vGPU qualificata invece della configurazione WARP.
   La qualifica di scenario si ferma prima della campagna.
4. Raccogliere impronte effettive di launcher, motore e input, profilo,
   revisione e manifest di deployment, parametri e impronta scenario.
   Usare la procedura di export e chiusura documentata. `guest-export`
   può trasferire `Evidence` quando la ricevuta di ammissione corrisponde
   alla richiesta, indipendentemente da come il deploy esplicito ha
   prodotto le evidenze.

### Riuso delle fixture e cache storica Alice 1.3.0

Riutilizzare le fixture dalla [matrice](runtime_lab_matrix.md#fixture-condivise)
quando revisione, motore, launcher, input, profilo e manifest coincidono.
Conservare il payload originale, incluse le copie dei bookmark e dei
salvataggi richieste dalla ricetta. Il formato 183 di 1.3.0 non sostituisce
il formato 198 del checkpoint adottato (save 48). Conservare 197 per riprodurre le prove precedenti.
Per [07.15b](runtime_lab_matrix.md#0715b) il ruolo candidate nelle ricevute è storico. Per nuove prove usare il pacchetto adottato e il commit compilato, senza rinominare i vecchi input.

Per riprodurre le qualifiche **storiche** di 1.3.0 usare la baseline
`alice-130-t12`, il supplemento Visual C++ se previsto e
`--engine alice --profile core|core+1966` con il tooling e il bundle
documentati nelle ricevute. `guest-deploy` applica la composizione
condivisa storica. `guest-alice-build` usa le vecchie maschere, richiede
un deploy verificato e file di scenario e diagnostica nuovi. Un esito
`generated` indica un file presente.

Per riusare una voce con `--cache-key`, usare l'identità di archivio:
`engine_version`, `engine_sha256`, `profile`, `manifest_sha256`,
`baseline_sha256`, `scenario_parameters` e `scenario_checksum`.
I digest SHA-256 sono esadecimali minuscoli. Il generatore monta la
singola voce in sola lettura come `C:\TGCScenarioEntry`.
`scenario-reuse --identity <file> --entry C:\TGCScenarioEntry --payload <nuovo-percorso>`
confronta il record intero e verifica i contenuti. Su cache miss (exit 2)
la ricetta storica permette una nuova generazione. `scenario-store`
richiede l'identità osservata, `--cache <radice>` e `--payload <cartella>`.
Conservare la ricevuta di un errore di integrità e ricostruire sotto un
nuovo percorso. Collocare scenario e salvataggi nelle Known Folders guest
come indicato dalla fixture.

### Verifica della chiusura da CLI

Usare l'ID conservato in `sandbox-start.json` per `wsb stop --id <id>`.
Conservare l'ora UTC e l'esito di `stop` e `wsb list --raw`. Verificare
exit code 0 per entrambi, un oggetto JSON con
`WindowsSandboxEnvironments` di tipo array e l'assenza dell'ID della
sessione. Se la prova parte senza altri guest, attendere un array vuoto.
Il solo controllo di `.Count` nelle ricette storiche accettava anche
una proprietà mancante. Se la lista è invalida, conservare il drop e
lasciare la chiusura non verificata. Un dialogo del client richiede
correlazione temporale con lo stato del guest.
[CLI Windows Sandbox](https://learn.microsoft.com/en-us/windows/security/application-security/application-isolation/windows-sandbox/windows-sandbox-cli#stop) ·
[Condizione di riesame](../rebaseline_backlog.md#verifiche-runtime)

## Manutenzione

Usare un ID nuovo per sessione e per baseline aggiornata. Conservare
manifest, ricette, ricevute, diagnostica e log di fallimento cui si
riferiscono risultati o fixture. Verificare periodicamente integrità e
accesso offline. Per un aggiornamento del motore seguire
[la politica di adozione](../../AGENTS.md#project-alice-compatibility-policy).
Riesaminare drop già importati o copie obsolete soltanto con le
dipendenze e la riproducibilità verificate. `rebuild-smoke` rimuove
soltanto le cartelle scratch univoche che crea.

<a id="riscontro-del-task-11"></a>
<a id="riscontro-del-task-12"></a>

Per le [prove di isolamento](runtime_lab_matrix.md#isolamento-qualificato)
e le [qualifiche runtime](runtime_lab_matrix.md#qualifiche-completate) usare
gli ID di archivio e i riferimenti immutabili della matrice.

<a id="riscontro-del-task-13"></a>
<a id="smoke-alice-130-core"></a>
<a id="riapertura-core"></a>
<a id="qualificazione-core1966"></a>
<a id="controlli-tecnici-1966"></a>
<a id="ripetizione-delle-prove"></a>

[Fixture e ricette di Alice 1.3.0](runtime_lab_matrix.md#alice-130-storica)

<a id="task-14--victoria-ii-304-x86"></a>
<a id="dipendenza-del-frontend-e-avvio-offline"></a>
<a id="profilo-core"></a>
<a id="profilo-core1966"></a>
<a id="ripetizione-locale"></a>
<a id="task-15--qualifica-dei-profili-grand-loader"></a>
<a id="risultati-loader"></a>
<a id="procedura-versionata-e-ricetta-storica"></a>

[Fixture e ricette di Victoria II e Loader](runtime_lab_matrix.md#victoria-ii-e-loader)

<a id="diagnosi-e-avviso-bitdefender"></a>

[Diagnosi di avvio Loader e attribuzione del rifiuto di processo](runtime_lab_matrix.md#avvio-loader)

### Riscontri manuali su salvataggi nativi

Controllare che il pannello sia libero da avvisi e verificare nome, data interna
e contenuto discriminante del file esportato. La copia del file più recente può
riproporre uno stato precedente. Preservare e classificare le copie obsolete.
Per i confronti economici distinguere la vista appena caricata dal primo
aggiornamento giornaliero autorizzato. Registrare anche differenze intervenute
in invenzioni e modificatori locali. Per i coefficienti decimali confrontare il
passo fra due livelli nel salvataggio e nel tooltip prima di interpretare i
benefici o convalidare l'interfaccia.
