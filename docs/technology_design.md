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
