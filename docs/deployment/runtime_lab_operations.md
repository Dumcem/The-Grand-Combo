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

## LAB.01

Percorso candidato per deployment dei sei profili e generazione Alice.
Usare le variabili del [punto di ingresso](#punto-di-ingresso-locale).
Nessun cambio dei livelli di verifica. Per prove minime e ordinarie
senza rischio runtime bastano i controlli previsti da AGENTS.md.

1. Scegliere una baseline qualificata per il profilo e leggere il suo
   digest da una ricevuta indipendente della stessa composizione.
   Verificare che il bundle contenga il commit. Servono
   tools/Python/python.exe, tools/Git/cmd/git.exe e games/Shared,
   Loader o Loader1966 secondo la tabella del laboratorio. Per Alice
   usare Shared pulita in un guest nuovo per profilo, con il pacchetto
   completo già integrato, inclusi BUILD.json, LICENSE, SHA256SUMS.txt,
   senza residui di altre build o asset estranei. Le vecchie ricette con
   pacchetto separato richiedono una nuova baseline. Non sovrascriverle.
   Il runner è copiato dalla working copy pulita nella richiesta in sola
   lettura. Il deployer effettivo viene dal commit del bundle.
2. Esempio PowerShell per 3.04 con le variabili della baseline scelta.
   Controllare l'uscita di ogni comando e fermarsi al primo errore.

~~~powershell
$job = python -B $tool prepare --lab-root $lab --workstream lab01 --commit HEAD `
    --baseline $baseline --baseline-sha256 $digest --profile core | ConvertFrom-Json
if ($LASTEXITCODE -or !$job.run) { throw 'Preparazione fallita' }
$op = @('--lab-root', $lab, '--run', $job.run)
Get-Content "$lab/sessions/$($job.run)/session.wsb"
# Dopo ispezione di isolamento, mount e grafica
python -B $tool launch @op
# Solo dopo ammissione osservata e registrata nel guest
python -B $tool dispatch @op
python -B $tool status @op
~~~

Per Alice adottato sostituire la selezione con
`--profile core+alice --engine-revision 2937c7168f2fedbd24a434a9dd9f3b8ee0020e49 --scenario-version 195 --task scenario`.
Timeline usa `core+alice+1966`. Per candidati indicare commit di BUILD.json
e versione corrispondente. Aggiungere `--vgpu` solo per il confine ammesso.
`--fixture` annota la provenienza. Caricamento, interazioni e campagne
restano fuori da questa sequenza. Non confondere generated con loaded.

3. Prepare include host-before. Launch serializza gli avvii LAB.01 sul
   medesimo archivio e rinvia se esiste una Sandbox. Prima di dispatch
   completare i punti 1–2 della [sessione](#sessione-motore-e-riuso),
   incluse dipendenze offline e admission.json, lasciando Evidence e
   outbox libere. Dispatch usa ExistingLogin. Guest-start avvia un
   processo senza console con log dedicato. Nessun retry automatico.
   Git ha limite di un'ora per comando, il deployer due per fase,
   il launcher 20 minuti. Controllare spazio prima della prova anche per
   checkout, copie, stato e archivio. Il controllo prima del singolo
   export riserva 64 MiB aggiuntivi. Non è una quota del volume.
4. Per ritrovare il lavoro elencare `Get-ChildItem "$lab/sessions/lab01-*"`
   (usare il prefisso del mandato). Ricostruire `$op` con l'ID trovato.
   Leggere summary.json, sandbox-start.json, status e
   `transfer/<id>/outbox/worker.log`. Il PID è del guest. L'heartbeat
   ogni minuto indica vitalità del worker. Per distinguere avanzamento
   e stallo guardare fase, log e processi nel guest. Con ID vivo usare
   `wsb connect --id <id>` e verificare la richiesta. Non rilanciare.
   Se manca la ricevuta dopo launch-intent, confrontare con
   `wsb list --raw` e accertare la proprietà prima di agire.
5. Waiting può richiedere ammissione, unfinished indica esecuzione o
   interruzione ancora da diagnosticare. Dopo perdita del guest,
   interrupted non ha checkpoint, recoverable conserva fasi. Failed
   conserva diagnostica. Exported indica integrità provvisoria.
   Una directory .partial è inservibile. Un errore di hash blocca il
   recupero. Non eseguire mai file provenienti dall'outbox sull'host.
6. Dopo fine o interruzione seguire la [chiusura](#verifica-della-chiusura-da-cli)
   sul solo ID registrato, eseguire `python -B $tool host-check @op --phase after`
   una sola volta e `python -B $tool recover @op` al posto di archive-export.
   L'archivio sessions/<id>/checkpoints conserva i delta verificati.
   Ripetere recover con la stessa outbox è sicuro. Conservare log e
   ricevute. Non cancellare operazioni sospese o di altri mandati.
   Un deployment archiviato prova la fase conclusa. Se il guest è perso
   ricostruire stato e deploy prima di generare. Per uno scenario già
   completo riesaminare manifest, diagnostica, header e bookmark prima
   del riuso. Per scenario-store/reuse sui profili assemblati aggiungere
   commit, engine_revision, package_sha256, scenario_version, roots,
   scenario (nome file) e scenario_sha256 all'identità storica.
   Il confronto è esatto, nessun riuso automatico tra revisioni. Un
   cambio del solo runner non richiede una nuova build del motore.

## Sessione motore e riuso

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

Il percorso [LAB.01](#lab01) accetta i due profili assemblati anche
nel wrapper. I nomi Alice senza `+alice` restano riservati alla ricetta
storica. Fino alla [qualifica integrata](../rebaseline_backlog.md#runtime_lab_alice)
la procedura esplicita seguente resta il riferimento.

Per il checkpoint adottato usare il guest ammesso e la ricetta esplicita
conservata nelle ricevute indicate dalla [matrice](runtime_lab_matrix.md#alice-dumcem).
Preparare una copia guest con i dati base e il [pacchetto completo verificato](https://github.com/Dumcem/Project-Alice/blob/tgc/docs/tgc_fork_maintenance.md#windows-runtime-packages).
La configurazione del confine e il controllo host si possono preparare con
`sandbox-config` e `host-check` usando gli argomenti ammessi. La richiesta
così generata inventaria i mount. Registrare nei risultati il profilo Alice
effettivo e la sua identità separatamente.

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
il formato 195 del checkpoint adottato.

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
