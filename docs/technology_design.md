# Progettare la progressione tecnologica

Decisioni di Thomas, mandati 05 e 06. Il [manifest](../TGC_Timeline_1966/docs/manifest_1966_timeline.md) governa il calendario. La [diagnostica](../TGC/docs/1966_balance_audit.md#conditional-research-paths) misura il punto di partenza e il [registro](rebaseline_backlog.md#technology-review) raccoglie i rischi. Restano da deliberare numero definitivo di livelli e curva dei costi. Le scelte approvate per famiglia sono raccolte in [05-D05](#05-d05--motivazioni-per-famiglia).

## 05-D01 — Architettura e simmetria

Conservare cinque rami di cinque aree ciascuno, con uguale numero di livelli in tutte le aree della stessa configurazione. Sette in Core e dodici in Timeline sono riferimenti iniziali. Thomas sceglie la simmetria per ragioni stilistiche e ricorda segnaposto indesiderati in Victoria II con aree diseguali. È una testimonianza dell'autore, senza riproduzione nel mandato.

I [predecessori ordinari](../TGC/docs/1966_balance_audit.md#timeline-research-continuity) dipendono dall'adiacenza nella stessa area. Mantenere ogni successione contigua in un solo file. Si possono rappresentare catene di lunghezze differenti a livello del grafo, senza dedurne un limite universale o una garanzia di resa grafica. Date, effetti e percorsi possono differire a parità di livelli.

## 05-D02 — Continuità progettuale

Estendere Victoria II e TGC conservando ciò che funziona e la voce della [localizzazione narrativa](../AGENTS.md#narrative-localization-policy). Motivare ogni modifica con rilevanza storica, identità funzionale, scala comparabile e coerenza degli effetti. Se manca un passaggio significativo, riesaminare la granularità comune prima di riempire una casella.

**Coerenza iconografica.** Ogni revisione tecnologica verifica nel proprio perimetro la corrispondenza fra titolo localizzato, periodo, funzione e immagine. Conservare le risorse appropriate ed evitare sostituzioni puramente estetiche. Prima di crearne altre, verificare disponibilità e possibilità di riuso senza duplicazioni riconoscibili. Controllare stile, leggibilità alla scala dell'interfaccia, contrasto, proporzioni, bordi, canali, formato e decodifica. Per ogni profilo pertinente seguire l'ID fino alla risorsa effettiva, incluse dichiarazioni GUI/GFX, nomi, estensioni, ripieghi e precedenza dei carrier. Registrare le scelte in [05-D05](#05-d05--motivazioni-per-famiglia).

Modificare anche il Core quando la motivazione riguarda il gioco di base. Portare esplicitamente le modifiche comuni nei carrier. I livelli degli edifici possono crescere se ciascun incremento ha una funzione riconoscibile e sono verificati sblocco, costruzione, automazione, risorse grafiche e persistenza sui due motori.

Distinguere conoscenza ricercabile (tecnologia), applicazione o scoperta condizionata (invenzione), capacità schierabile (unità), investimento materiale (edificio), circostanza (evento) e scelta deliberata (decisione). Per esempio, nella famiglia delle portaerei separare conoscenze aeronautiche e navali, conversione, classe attivata, porto idoneo e impiego. Ciascun passaggio può avere un proprio ritardo e un proprio costo.

## 05-D03 — Capacità storicamente plausibili

Puntare a una progressione generalizzata con specializzazione selettiva. Confrontare nazioni in condizioni storiche comparabili per capacità conseguite e tempi di impiego. Consentire esiti diversi se cambiano istruzione, risorse, istituzioni o priorità. La storia orienta la calibrazione. Non fissare quote di completamento né assicurare o precludere artificialmente l'intero albero.

Rendere possibile il recupero con condizioni e investimenti adeguati, senza garantirlo. La filosofia moltiplica la capacità scientifica, l’istruzione può svilupparne la base attraverso l’alfabetizzazione, le università richiedono capitale e sedi. Valutare la convenienza di queste scelte secondo il motore. Non è richiesta equivalenza strategica. Una priorità dominante giustifica un intervento solo se si dimostra un beneficio di gioco.

La prima formulazione storica orienta la ricerca di una finestra plausibile. Evitare soglie ridondanti. L’anno tecnologico apre la ricerca, il suo completamento può rendere eleggibile una scoperta, l’applicazione può richiedere ulteriori investimenti. Confrontare strategie con le [scelte effettive dell'IA](rebaseline_backlog.md#technology-research-ai) dei due motori nei limiti delle prove disponibili. Misurare separatamente reddito, data nominale, completamento, eleggibilità, scoperta, produzione, costruzione e tempo di utilizzo entro il 1976. Conservare la libera prosecuzione.

## 05-D04 — Ordine dei lavori

Usare le chiavi di [common/technology.txt](../TGC/common/technology.txt). L'ordine riflette le dipendenze e consente di riaprire una scelta motivandone l'impatto su altre famiglie.

| Mandato successivo | Ramo e aree | Dipendenze da verificare |
|---|---|---|
| 1. Cultura e capacità di ricerca | `culture_tech` · `aesthetics`, `philosophy`, `social_thought`, `political_thought`, `psychology` | Istruzione, POP, ricerca e recupero in ogni ramo |
| 2. Industria e infrastrutture | `industry_tech` · `tech_power`, `mechanization`, `metallurgy`, `tech_infrastructure`, `chemistry_and_electricity` | Trasporti, produzione, materiali e rifornimenti |
| 3. Economia e commercio | `commerce_tech` · `financial_institutions`, `monetary_system`, `economic_thought_and_critique`, `market_functionality`, `tech_organization` | RGO, fabbriche, finanza e sostenibilità degli investimenti |
| 4. Esercito e aviazione | `army_tech` · `army_doctrine`, `light_armament`, `heavy_armament`, `military_science`, `army_leadership` | Attivazioni, consumi, aviazione imbarcata |
| 5. Marina e guerra navale | `navy_tech` · `naval_doctrine`, `ship_construction`, `naval_engineering`, `naval_science`, `naval_leadership` | Porti, classi, logistica e scelte IA |
| 6. Armonizzazione e bilanciamento complessivo | Tutte le aree | Simmetria, curva dei costi, interazioni e accessibilità sui due motori |

Riesaminare tutte le aggiunte e variazioni Timeline, comprese le [tre compensazioni 02.06](rebaseline_backlog.md#compensazioni-timeline-0206), [supertankers](rebaseline_backlog.md#nav_attr--attrito-navale-annidato-e-nazionale) e le [compensazioni sospese](rebaseline_backlog.md#prerequisiti-e-orizzonte-terminale-della-timeline). L'approvazione precedente resta tracciata. Analisi puntuale e implementazione spettano ai rispettivi mandati.

## 05-D05 — Motivazioni per famiglia

- [06 · Cultura e capacità scientifica](culture_design.md) — configurazione 06.05, automazione 06.10 e [registro per ID](culture_design.md#06-r--registro-delle-decisioni-per-id).

Aggiungere le successive famiglie con lo stesso criterio. Identificare ramo, area, tipo e ID stabili, composizioni e revisioni. Raggruppare le progressioni con una motivazione comune e spiegare le eccezioni. Tenere distinti i seguenti elementi.

- **Evidenza storica** con fenomeno, cronologia, fonti, copertura e incertezze.
- **Contratto tecnico** con percorso dal dato al consumatore, unità di misura, vincoli e divergenze per motore.
- **Interpretazione** con nesso tra fenomeno, rappresentazione e statistica scelta. Segnalare l'intento ereditato ignoto e qualificare ogni ricostruzione ipotetica.
- **Scelta approvata** con motivazioni di date, premi e condizioni, alternative scartate, compromessi e dipendenze.
- **Ipotesi di bilanciamento** con derivazione quantitativa esplicita, riferimenti, assunzioni, sensibilità e criteri di verifica definiti prima del confronto con le [soglie](../TGC/docs/1966_balance_audit.md#legacy-normative-contract).
- **Iconografia** secondo [05-D02](#05-d02--continuità-progettuale). Tracciare per ID conferme, lacune, riusi e sostituzioni, motivazioni e profili. Documentare provenienza e riutilizzabilità delle nuove immagini, con fonte, autore se noto e licenza compatibile per materiale esterno. Dichiarare la natura sintetica delle immagini generate. Distinguere le associazioni e le anteprime statiche dalla resa osservata in gioco.
- **Risultato verificato** con metodo ripetibile, profili, esiti, limiti, ipotesi residue e condizioni di riesame.

Aggiornare la motivazione insieme alla decisione. Affidare gli stati superati alla cronologia Git, conservando le prove utili alla riproduzione e alla prevenzione delle regressioni.

## 07-D01 — Capacità e livelli infrastrutturali

La famiglia infrastrutturale conserva un massimo fisico configurabile M per edificio. Otto è il valore ferroviario attuale di Timeline, sei quello Core. Il numero di tecnologie e il massimo fisico possono differire. Il prossimo massimo e il calendario definitivo restano aperti.

**V1 · Attivazione iniziale.** Da 0d5aff6d8 experimental_railroad sblocca il primo livello alla ricerca o concessione della tecnologia. first_railroads rimane nella catena di scoperta senza bonus proprio, da riesaminare nella revisione storica. Le cinque invenzioni successive aggiungono un livello ciascuna. Timeline aggiunge altri sei incrementi tecnologici da high_ways_free_ways a integrated_freight_corridors. N completo vale quindi 6 in Core e 12 in Timeline. Nessuna modifica alla curva dei benefici.

Victoria II 3.04 può riportare N a uno con un’attivazione tardiva nel ricalcolo. Collocarla sul primo gradino prima degli incrementi preserva la somma senza imporre una nuova catena di scoperte per le strade tardive. È accettato l’accesso anticipato per chi possiede solo la tecnologia. Alice conta un incremento per fonte attiva in entrambe le forme. Riesaminare l’ordine effettivo e la persistenza a ogni modifica delle fonti o dei motori. Vedere [V1](rebaseline_backlog.md#industria-07).

Per aprire un cantiere ordinario al livello L occorrono sia L < M sia L + p < N, dove p è la penalità territoriale e N la capacità nazionale. Con M=8, L=7 e p=1, passare da N=8 a N=9 rende possibile l'ottavo livello. Lo stesso premio in pianura non consente il nono. Saturare N a M eliminerebbe il beneficio nei territori difficili. A consegna si ricontrollano M e N del proprietario, senza ricalcolare p. Si mantengono gli edifici acquisiti superiori ai limiti e il vincolo universitario. La costruzione ferroviaria ordinaria ammette più siti nello stesso stato.

Le concessioni speciali nella capitale devono poter raggiungere anche paesi privi di tecnologia ferroviaria. Il confronto mondiale, quando richiesto, riguarda le capacità dei paesi esistenti. Il [registro tecnico](rebaseline_backlog.md#industria-07) distingue le verifiche sui motori. Prima di scegliere nuovi livelli stimare separatamente il beneficio per terreno, i modificatori cumulati, la persistenza e le risorse grafiche per entrambi i profili.

## 07-D02 — Sviluppo delle miniere

**Decisione 07.06, candidata Alice su 02c63daf.** La ricerca amplia le possibilità d’investimento. Per ogni bene minerario il limite accessibile è H = G × max(0, 1 + t + n + p). G è il potenziale geografico, t il premio specifico del proprietario, n e p i totali minerari nazionale e provinciale. Overseas è già compreso in p. La proprietà terriera non misura l’accesso al sottosuolo. G nullo resta nullo. Con G=100.000, il +100% tecnologico e il +75% delle invenzioni per carbone, ferro e zolfo portano H a 275.000 senza modificare gli impianti S, la domanda di personale o la resa per addetto. Il massimo occupabile resta S.

Lo stock ereditato o divenuto eccedente conserva il deterioramento ordinario. La miniera può migliorare la resa. Ogni ampliamento richiede capitale e lavoro con istruzione di base entro il margine residuo dopo il deterioramento. Il contratto evita la distruzione immediata degli impianti e gli ordini senza spazio. Il ripristino del massimo occupabile precedente al febbraio 2025 eliminerebbe il ruolo degli investimenti. Una semplice accelerazione non aumenterebbe la capienza a saturazione.

La base mineraria bd82a0a5 è compresa nella [qualifica tecnica 07.08](deployment/runtime_lab_matrix.md#0708) di Alice 7a0d9023. Prima della calibrazione verificare i casi territoriali, le attività monetarie, la proprietà e la concorrenza per capitale nel [registro tecnico](rebaseline_backlog.md#industria-07). In 07.09 il checkpoint 7a0d9023 sostituisce 2937c716 per le decisioni 07-D01–04. La qualifica riguarda i contratti tecnici. Il bilanciamento industriale resta aperto. Nessuna equivalenza quantitativa dimostrata con Victoria II 3.04.

## 07-D03 — Identità dei capitalisti

La capacità dichiarata con can_build può appartenere a più POP. Per il ruolo unico di Alice la soluzione adottata in 07.09 privilegia fra questi il proprietario dei modelli di fabbrica. Nelle definizioni TGC è capitalists. post_revolt_bureau resta un tipo distinto, con i propri script e redditi. Non estendere automaticamente a tutti i candidati i benefici degli azionisti. Preservare le categorie personalizzate. In 07.08 i due scenari assegnano il ruolo al tipo 4 e riproducono le 110 variazioni di quota previste. Le ricariche conservano il ruolo.

A dati iniziali fissi, i capitalisti nelle province possedute sono 6.895 persone e la burocrazia post-rivoluzionaria è assente. La selezione incide su incentivi, pesi proprietari, dividendi, investimenti, input industriali e interfaccia. Non cambia la formula della proprietà. Riesaminare su modifiche delle categorie abilitate, dei proprietari delle fabbriche o delle regole native. Vedere [A3](rebaseline_backlog.md#industria-07).

## 07-D04 — Intensificazione agricola

Il checkpoint 7a0d9023 applica E. Scenari 197 e nuove campagne con save 48 sono necessari perché i vecchi save non conservano L. Il limite commerciale condiviso è la superficie B. Il singolo bene ha vocazione G, superficie impegnata L e capacità sviluppata S. I posti storici impegnano un’unità ciascuno. I nuovi richiedono 1/M unità per posto, con M = max(0, 1 + premio nazionale per bene + farm_rgo_size nazionale e provinciale). A M nullo non si amplia. I premi non rivalutano il passato. Con 100 unità libere il grano a +75% può sviluppare fino a 175 posti se non ha rivali e G lo consente. Servono ancora capitale e lavoro. Il massimo occupabile resta S.

S e L si deteriorano insieme nel percorso attivo. Gli ordini finanziabili rispettano il residuo individuale e sono ripartiti simultaneamente sulla terra libera. Le nuove concessioni esplicite restano a densità base entro lo spazio disponibile. Un passaggio territoriale o una riduzione di B non demoliscono gli impianti. L persistente evita che una revoca modifichi artificialmente l’ingombro o cancelli investimenti. In 07.08 oltre 7.700 coppie provincia-bene per profilo mostrano L diversa da S di oltre 0,001. La ricarica conserva entrambe. Le eccedenze ereditate sono già presenti alla distribuzione iniziale e si riducono durante la presimulazione.

La riserva qB avrebbe ridotto il margine aggregato di nuova terra di circa il 25,7% nelle fotografie 06.09 con i ruoli precedenti. Il limite per singola risorsa ponderato per q non risolverebbe la concorrenza aggregata. La decisione mantiene distinti tecnologia e riforma della proprietà. La sussistenza teorica resta B(1−q) e può sovrapporsi all’uso commerciale. Riesaminare questa divergenza nella revisione economica insieme agli effetti distributivi e ai premi estremi. Nessun cambiamento ai valori TGC o al motore nativo.

## 07-D05 — Specifica industriale 07.12

Progetto approvato e calibrato per 07.13. Nessuna modifica giocabile in questa fase. La [matrice per ID](industry_0712/Decisioni.tsv) conserva le colonne di 07.11, il numero di riga originale e il motivo del nuovo stato. [Parametri comuni](industry_0712/Parametri.tsv) completa i valori per profilo. [Margini](industry_0712/Margini.tsv) e [rinvii](industry_0712/Rinvii.tsv) si riferiscono agli input cc558a86. Gli anni sono soglie, le chance sono additive, i costi in RP. Gli effetti sono contributi della singola voce. Usare le colonne proposte. Le alternative storiche e i valori attuali spiegano la derivazione secondo 05-D05.

Conservare le cinque famiglie, sette livelli Core e dodici Timeline, orizzonte 1976 con prosecuzione libera. L8–12 da 40 a 64 mila RP in passi di 6 mila, 1.836.000 RP complessivi Timeline. Il ritmo separa ricerca e diffusione, con accessi e acceleratori compatibili con Cultura. Conservare il calendario della matrice. Rimuovere i dodici programmi ripetitivi tramite le operazioni indicate, senza duplicare gli effetti dei programmi assorbiti. Ricalcolare dai file effettivi gli esiti della quarta configurazione. Il confronto a fine Timeline dà output generale +30%, throughput +177% e input −1,5%. Non compensare scarti forzando altri effetti.

- **Potenza e meccanizzazione.** Separare disponibilità di potenza, avvio degli impianti e continuità del servizio. Una scoperta abilitante come nuclear_reactor non equivale a una rete commerciale. Conservare i canali industriali dei telai. Sul cotone restano 50 punti di sgranatura, 10 di fertilizzanti, 15 di suolo e 20 di trattrici. Con alfabetizzazione corretta 0,51 e rete nulla, a L7 il massimo Alice passa da 5,257 a 2,668. Raddoppiare il contributo della sgranatura porterebbe a 3,219. Con occupazione iniziale 1,65% Core e 0,85% Timeline dello stock non è dimostrata una carenza di resa. Riesaminare +145% solo con ordini inevasi, capitale e lavoro impegnati, resa prossima al limite e altri input disponibili.
- **Metallurgia.** Riservare il +125% cumulativo alla terna carbone, ferro e zolfo. Nel confronto Timeline a stock fisso col nuovo premio, il margine positivo del carbone resta circa 134 milioni di posti nel candidato principale. Un premio territoriale doppio evita circa 14.500 posti eccedenti aprendo altri dieci milioni di potenziale. Verificare saturazione regionale e sviluppo effettivo prima di aumentarlo. Per precious_metal mantenere provvisoriamente il +105% Core e togliere i passi Timeline di 30 punti di resa e 25 di dimensione. Nessun nuovo premio a precious_goods. Semina, accredito, proprietà, sussistenza e liquidità spettano a Commercio.
- **Chimica ed elettricità.** Separare intensificazione, controllo e disponibilità. Il rinvio esterno di predictive_maintenance_systems in NEW_industry_inventions.txt riga 361 passa a solid_state_control_systems. Non applicare una sostituzione testuale indiscriminata con programmable_logic_control. Verificare le 46 occorrenze dei 15 ID uscenti e l'unicità dei 12 entranti. Applicare contestualmente localizzazioni e correzioni storiche condivise.
- **Infrastrutture.** [Prova 07.12](deployment/runtime_lab_matrix.md#0712--ferrovie-e-geografia). Conservare M6/N6 Core e applicare il fallback Timeline M8/N12 con 0,16 e −0,05, nove celle Timeline, paniere e 730 giorni invariati. N oltre M assorbe p senza superare il limite fisico. Controllare L < M e L+p < N. La sola attivazione resta in experimental_railroad. first_railroads conserva il rinvio successivo senza +1 e richiede anche piston_steam_engine. Rimuovere la concessione isolata LSK, priva di province iniziali. Al primo trasferimento di ACW.txt 9336 Alice copia tecnologie e invenzioni del cedente tramite create_nation_based_on_template. L'eredità nativa resta da distinguere. Nessun regalo sostitutivo. Per modernizzazioni a pagamento richiedere almeno un destinatario effettivo alla scelta, con lo stesso filtro dell'effetto. Rinviare separatamente i cantieri pagati che divengono permanentemente impossibili. Nessuna nuova cancellazione o restituzione.

Per Cina ed Egitto controllare anche la destinazione al pagamento (75.000 e 155.000, inclusa 1493 in Cina). Separare gli altri effetti prima di valutare qualsiasi quota autonoma.

**Geografia condivisa.** In north_america, south_america, east_indies, south_africa e australia_new_zealand sostituire insieme i premi mine_rgo_size e farm_rgo_size da +10/+10 a +1/+0,5 e le corrispondenti penalità di caribbean_island da −10/−10 a −1/−0,5. Tutti i 21 casi ricadono in north_america, incluso 2238 senza titolare. Nessuna variazione degli altri terreni o delle bitmap. Su Alice conservare le distinzioni di 07-D02 e 07-D04. A stock fisso in Timeline i siti di metallo oltre soglia sono 124 contro 77 con +2 minerario. Evitare circa 534 mila posti eccedenti aprirebbe altri 4,47 milioni di margine positivo. Preferire +1 e +0,5 indipendenti. Riesaminare sviluppo regionale, insediamento e disponibilità di lavoro in Commercio e armonizzazione. Il controllo nativo conferma la funzionalità campionaria, senza dimostrare la stessa formula.

**Tracciabilità.** [Delta](industry_0712/Delta.tsv) registra gli stati delle 89 righe. Le variazioni trasversali sono nei parametri. I riferimenti 07.10–12 nelle tabelle rinviano agli allegati delle rispettive restituzioni. Prima di chiudere l'implementazione confrontare i profili effettivi nei due sensi, verificare gli ID e i rinvii, la curva RP, accessi, chance e cumulativi. Mantenere separata la verifica degli asset definitivi. Nessun aggiornamento del checkpoint Alice.
