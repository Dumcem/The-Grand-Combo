# Laboratorio runtime Windows

Il laboratorio riproduce deployment e verifiche in copie isolate
ricostruibili. La modalità qualificata è Windows Sandbox con Protected
Client, rete e reindirizzamenti disabilitati. Qualificare la configurazione
grafica richiesta da ciascun motore.
[Operazioni e archivio](runtime_lab_operations.md) · [Matrice, fixture e ricevute](runtime_lab_matrix.md)

[Procedura ordinaria · avvio, stato e recupero](runtime_lab_operations.md#procedura-ordinaria)

[Prerequisiti di inventario, concorrenza e trasporto](runtime_lab_operations.md#prima-di-prepare)

## Confine di isolamento

| Soluzione | Condizioni e limiti |
| --- | --- |
| Windows Sandbox | Guest ricostruito da input immutabili, esposti in sola lettura. Una directory di uscita dedicata riceve l'export. Qualificare mount, console, grafica e avvio legittimo offline. |
| VM Windows con checkpoint | Ripiego con guest già autorizzato e risorse disponibili. Il checkpoint ripristina filesystem, profilo e registro del guest. Verificare console, grafica e diritti d'uso. [Checkpoint Windows](https://learn.microsoft.com/en-us/windows-server/virtualization/hyper-v/checkpoints) |
| Account Windows standard dedicato | Ripiego se già autorizzato e accessibile. Richiede sessione interattiva, Documenti e AppData indipendenti e dimostrazione che il token non scriva nelle destinazioni personali o di gioco operative. Comprende aree pubbliche scrivibili e servizi e registro di macchina condivisi. Considerare tutte le scritture nel ripristino. |

Tenere il guest offline, senza dischi host, clipboard condivisa,
reindirizzamento delle periferiche o account cloud. In una VM con
checkpoint usare supporti dedicati agli input e alle evidenze e
scollegarli durante la prova. L'host conserva log di sistema, file
di virtualizzazione, risorse condivise di calcolo ed export deliberati.
`userdir.txt`, variabili d'ambiente e `-outputScenario` controllano
singole destinazioni o nomi. L'isolamento richiede un confine verificabile
per tutte le scritture. VSS sul volume host con dati personali non offre
un ripristino mirato del laboratorio.

## Radici e prerequisiti

Usare un checkout Git canonico pulito nel guest, con Python 3.11+ e Git.
Separare le radici di gioco, checkout e stato. Lavorare fuori da
`steamapps`. Preparare copie ordinarie prive di salvataggi, cache
e collegamenti alle installazioni operative. Un guest autorizzato,
diritti d'uso, runtime di sistema, supporto grafico e avvio legittimo
offline sono prerequisiti del profilo.
[Preparazione degli input](runtime_lab_operations.md#preparazione-di-una-baseline-motore)

| Radice guest | Profili | Materiale |
| --- | --- | --- |
| `C:\TGC-Lab\Games\Shared` | `core`, `core+1966` | Victoria II 3.04 x86 e dati base Heart of Darkness. |
| Copia di gioco dedicata al singolo profilo Alice | `core+alice`, `core+alice+1966` | Dati Heart of Darkness e pacchetto completo del checkpoint Dumcem adottato. [Procedura Dumcem](runtime_lab_operations.md#alice-dumcem) |
| `C:\TGC-Lab\Games\Loader` | `core+extender` | 3.04 x86, bundle Loader 3.0.0 con entrambi i plugin e gli INI completi. |
| `C:\TGC-Lab\Games\Loader1966` | `core+extender+1966` | Gli stessi prerequisiti, con copie scrivibili e indipendenti dei plugin. [Dipendenze Loader](script_extender_profile.md#dipendenze-e-contenuti) |

Assegnare a ogni radice uno stato nuovo con `--state-root`.
Il deployer usa sia `<state-root>\targets\<id>` sia
`<game-root>\.tgc-deploy`. Le ricevute sono vincolate alla radice
che le ha create. Conservare manifest e prove fuori dagli alberi
osservati. Usare un guest nuovo o ripartire dal checkpoint pulito
tra profili che usano gli stessi percorsi utente.

## Ammissione al primo avvio

1. Registrare identità e SID della sessione, Documenti, AppData Roaming
   e Local, TEMP, directory corrente, volumi e reindirizzamenti.
   Nel guest verificare che le destinazioni personali host siano
   irraggiungibili. Con il ripiego ad account dedicato verificare in
   sola lettura le ACL effettive, comprese le aree pubbliche, le
   cartelle padre e le destinazioni risolte tramite alias.
2. In una [prova sintetica](runtime_lab_operations.md#preparazione-di-windows-sandbox),
   osservare creazione, modifica, rinomina e rimozione nelle Known Folders
   del guest, nella radice di gioco e nei percorsi di dati utente,
   plugin e stato. Verificare l'esito anche dopo la ricostruzione o il
   ripristino. Prima dell'avvio del motore confermare il desktop
   osservabile e la possibilità di tracciare filesystem, registro e
   processi figli. Registrare eventuali limiti di cattura.
   [Process Monitor](https://learn.microsoft.com/en-us/sysinternals/downloads/procmon)
3. Inventariare prima e dopo libreria e manifest Steam del gioco,
   radici Loader, profili Paradox e Alice, AppData e VirtualStore
   pertinenti, dati del deployer e destinazioni reindirizzate.
   Conservare inventari ed eventi osservati fuori dagli alberi
   controllati.
4. Durante il primo avvio autorizzato, tracciare launcher, motore e
   figli da prima della creazione a dopo l'uscita. Registrare
   identità, processo, operazione e destinazione risolta per
   scritture riuscite e tentate. Verificare salvataggi, impostazioni,
   `map/cache`, `gfx/flags`, log, screenshot, dump, VirtualStore e
   TEMP. Alice usa `Documents\Project Alice` per dati utente
   e Local AppData per `Project Alice\scenario_errors.txt`. Con
   Loader verificare `the_grand_loader.log`,
   `mod\script_extender\common\se_cb_types.generated.txt`, INI e
   output di entrambi i plugin in ogni radice. Aggiungere i percorsi
   scoperti al perimetro e interrompere in caso di violazione.
   [Known Folders nel checkpoint storico](https://github.com/Dumcem/Project-Alice/blob/f126b642cff401e229765c1f29486eaa3ba0e616/src/filesystem/simple_fs_win.cpp)

Per confronti mirati, `snapshot_runtime_paths.py` accetta etichette e
percorsi espliciti. Registra percorsi, assenze, directory vuote,
dimensioni e SHA-256 dei file ordinari. Si ferma per reparse point,
errori di lettura e collisioni di nomi. Inventariare eventuali
destinazioni reindirizzate come radici esplicite. Usare sessioni
quiete e lo stesso elenco di percorsi nei due snapshot. Il
confronto non è atomico e non misura ACL, timestamp, stream NTFS
alternativi, registro o scritture transitorie. Per attribuirli usare
una traccia quando pertinente.

```powershell
$observed = @(
    '--path', 'alice-documents', (Join-Path $personalDocuments 'Project Alice'),
    '--path', 'deployment-state', $personalDeploymentState
)
python -B tools/deploy/snapshot_runtime_paths.py @observed > "$evidence\host-before.json"
if ($LASTEXITCODE) { throw 'Baseline incompleta' }
# Dopo la chiusura del guest
python -B tools/deploy/snapshot_runtime_paths.py @observed > "$evidence\host-after.json"
if ($LASTEXITCODE) { throw 'Verifica incompleta' }
if ((Get-FileHash "$evidence\host-before.json").Hash -ne
    (Get-FileHash "$evidence\host-after.json").Hash) { throw 'Impronte host diverse' }
```

## Ciclo per una sessione

Usare la [procedura automatizzata](runtime_lab_operations.md#procedura-ordinaria)
entro la [copertura qualificata](runtime_lab_matrix.md#lab02). Affidare le
fasi deterministiche al worker e controllare le operazioni esistenti prima
di avviarne altre.

### Procedura manuale per diagnosi ed eccezioni

Questi passi servono per prove fuori copertura o per riprodurre le
ricevute precedenti. Non ripeterli dopo il deployment del worker.

1. Scegliere un ID nuovo, revisione, profilo, motore e fixture. Partire
   da input verificati o da un checkpoint pulito, con motori chiusi.
   Conservare intatta la fixture originale.
2. Seguire le [operazioni del laboratorio](runtime_lab_operations.md#sessione-motore-e-riuso).
   Per il deploy esplicito nella copia guest usare il deployer nel
   checkout del commit da verificare. Impostare `$game`, `$state`,
   `$profile` e la directory delle evidenze `$evidence` della sessione.

   ```powershell
   $target = @('--game-root', $game, '--state-root', $state, '--profile', $profile)
   python -B tools/deploy/deploy_tgc.py plan @target |
       Set-Content -LiteralPath "$evidence\plan.json" -Encoding utf8
   if ($LASTEXITCODE) { throw 'Piano bloccato o non disponibile' }
   # Eseguire i passi seguenti dopo aver esaminato il piano.
   python -B tools/deploy/deploy_tgc.py apply @target --plan-file "$evidence\plan.json" > "$evidence\apply.json"
   if ($LASTEXITCODE) { throw 'Deployment interrotto' }
   python -B tools/deploy/deploy_tgc.py verify @target > "$evidence\verify.json"
   if ($LASTEXITCODE) { throw 'Deployment non verificato' }
   ```

   Per il recovery seguire la [guida del deployer](local_deployment.md#rollback-and-interrupted-publication).
3. Raccogliere prova visiva, log, differenze di stato ed exit code in
   funzione della domanda e della [matrice](runtime_lab_matrix.md).
   Registrare data UTC, revisione, Windows guest, versione e hash del
   binario eseguito, hash di launcher, plugin e INI quando pertinenti,
   profilo, descrittori, transazione, scenario e checksum, fixture e
   sua impronta, azione, esito e riferimenti probatori. Usare `pass`,
   `fail`, `blocked` o `not-run` per ciascuna prova. Per Alice registrare
   separatamente generazione e caricamento.
4. Esportare con i motori chiusi e terminare il guest, quindi confrontare
   gli inventari host. Per una VM ripristinare il checkpoint pulito.
   Verificare la ricostruzione o il ripristino con sentinelle modificate,
   aggiunte e rimosse. Il rollback del deployer copre le coppie
   gestite. Il ripristino del guest copre anche profilo, cache, output
   plugin e altri dati.

Binari di gioco, DLL esterne, scenari, salvataggi, log e configurazioni
locali restano fuori dal repository.

<a id="riscontro-del-task-10"></a>

[Qualifica dell'isolamento e prova di rollback sintetico](runtime_lab_matrix.md#isolamento-qualificato)
