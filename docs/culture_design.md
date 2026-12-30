# 06 · Cultura e capacità scientifica

Decisione di Thomas 06.05, implementazione 06.06 rispetto a TGC `5b8a376ef`. Si applica ai sei [profili](deployment/local_deployment.md). Le fonti dei valori sono le [tecnologie Core](../TGC/technologies/culture_tech.txt), il [carrier Timeline](../TGC_Timeline_1966/technologies/culture_tech.txt), le [invenzioni comuni](../TGC/inventions/culture_inventions.txt) e le [aggiunte](../TGC_Timeline_1966/inventions/NEW_culture_inventions.txt). Le quantità seguenti motivano le scelte secondo [05-D05](technology_design.md#05-d05--motivazioni-per-famiglia). I nessi di gioco sono interpretazioni progettuali, senza attribuzione retrospettiva agli autori di TGC.

## 06-F · Filosofia

**Fenomeno e scelta.** La sistematizzazione della logica, la critica delle teorie e il confronto tra discipline possono favorire ricerche in più rami. Conservare i sette incrementi Core e quelli da `scientific_philosophy` a `pragmatic_systems_theory`. La data del livello può indicare ricezione accademica. Il [Circolo di Vienna](https://plato.stanford.edu/entries/vienna-circle/) motiva la finestra dal 1920 per `logical_positivism` anche in Core. `phenomenology` può maturare dalla tecnologia del 1880 con acceleratori sociali e sperimentali. La [teoria generale dei sistemi](https://www.journals.uchicago.edu/doi/10.1093/bjps/I.2.134) era formulata nel 1950. Al livello del 1962 `general_systems_theory` premia la circolazione dei modelli, distinta dal mutamento dei [paradigmi](https://plato.stanford.edu/entries/thomas-kuhn/). Per [conoscenza tacita](https://press.uchicago.edu/ucp/books/book/chicago/T/bo6035368.html) basta il testo sull'apprendistato del livello finale.

**Contratto e scala.** Su entrambi i motori gli incrementi di `increase_research` si sommano al moltiplicatore della base giornaliera. Da soli danno 1 + 3×0,50 + 4×1 = 6,5 e poi 6,5 + 2×1 + 3×0,50 = 10. Età, prezzo effettivo, data di completamento e limiti di spesa incidono sul rendimento realizzato. A base 8 e 20 anni da 365 giorni di pieno utilizzo il vantaggio rispetto ai tagli a 8,4 e 9,1 è rispettivamente 93 440 e 52 560 RP.

**Evidenza e riesame.** Confronto 06.05 con i [percorsi condizionati](../TGC/docs/1966_balance_audit.md#conditional-research-paths), 1836–1975, ENG/POR/RUS/TKG, ingresso TKG 1870, priorità filosofica completa. A parità di percorso educativo e rete, nessuno dei due tagli anticipa un progetto esterno negli otto casi V e Alice. Si confrontano i giorni dopo il completamento, censurati al 1 gennaio 1976. In ENG V i livelli 8 e 9 recuperano direttamente circa 118 774 e 63 065 RP netti, il decimo resta sotto di 28 372. Calcolo per livello, somma delle basi giornaliere successive per l'incremento meno il prezzo pagato, senza discendenti. Fermarsi prima può liberare tempo. Con costi provvisori non emerge un beneficio dal taglio. Riesaminare all'armonizzazione accessi prioritari, saldi spendibili, strategie miste, IA e prosecuzione oltre il 1976. Queste simulazioni isolate non predicono una campagna con la revisione completa.

## 06-S · Pensiero sociale

**Fenomeno.** [Portogallo](https://www.cambridge.org/core/journals/social-science-history/article/evolution-of-child-labor-in-portugal-18502001/26D8038575400EE3D8D03A7828B4CDBD), 15/25/55% di alfabetizzazione nel 1850/1900/1950, e [Giappone](https://www.mext.go.jp/b_menu/hakusho/html/others/detail/1317264.htm), frequenza del 35,4% nel 1875, illustrano ritmi e accessi diseguali. Età, territorio, frequenza e alfabetizzazione non sono intercambiabili. Nessuna conversione diretta delle statistiche in bonus.

**Scelta e derivazione.** Anticipare capacità con `positivism` e `functionalism` porta il cumulato iniziale da 0,15 a 0,25. `state_education` aggiunge 0,08. Con il quarto livello e `darwinism` isolato si conserva 0,35 + 0,15 = 0,50. La finestra del dibattito dal 1858 sostituisce il nesso artistico. `scholarships` apre dal livello del 1870, 0,08 e chance 2–7. `social_psychology` resta tecnologia 1910, richiamata da Debug e dal peso di Chicago. Rinominare in posizione l'invenzione sperimentale elimina l'ambiguità. Ridurre il salto della tecnologia a 0,20 dà un cumulato Core di 0,75. Timeline arriva a 1,45 diretto. Si eliminano i due premi migratori tardivi. Al nono livello le tre scoperte scolastiche mantengono 0,20 + 0,30 + 0,50 e le condizioni originali. Il totale isolato 2,05 resta tra il precedente 2,95 e la proposta ridotta 1,25. I programmi successivi coprono corsi per adulti, accesso territoriale e istituti tecnici.

**Contratti e prova ripetibile.** In V (9659F0–965BBF) servono clero locale e finanziamento. A clero 2%, finanziamento unitario e altro fattore neutro, circa 0,04286 × 3,05 = 0,131 punti per passaggio. Frequenza non annualizzata. In Alice il bilancio limita la dimensione del servizio, il lavoro e l'urbanizzazione condizionano l'offerta, l'efficienza la moltiplica. Il pubblico è per primari e accettati, il privato dipende anche da risparmio, prezzi e domanda. In `economy/advanced_province_buildings.cpp` e `economy/economy_pops.cpp` distinguere domanda, copertura e accesso. Con un solo POP ammesso e senza privato, rapporto grezzo 0,30, gli indici ricevuti sono min(1, rapporto × (1+bonus)), quindi 0,915 contro 1 e 0,675. È una sensibilità.

In `economy/demographics.hpp` e `demographics_templates.hpp`, con k = float32(1/65535), iterare 365 volte in float32 n ← arrotonda al pari(clamp(n k + (s−0,9) k, 0, 1) × 65535 + 0,49). A s=0,915, da 6554 e 32768 si ottengono circa +0,557 e +0,195 punti percentuali. A 0,899 entrambi si fermano. Dipendenza da build e arrotondamento. Non gonfiare i bonus per aggirarla. Prima di concludere sulla raggiungibilità economica misurare bilancio locale, disponibilità di lavoro, domanda, quota privata e conversione a pari servizi.

## 06-A · Estetica e confini scientifici

**Scelta e scala.** Conservare il moltiplicatore dei guadagni positivi di prestigio. `futurism` usa modernism e la finestra 1908 vicina ai [manifesti](https://www.moma.org/collection/terms/futurism), senza acciaio. L'[Art Deco](https://www.vam.ac.uk/collections/art-deco) specializza il design negli anni Venti, le [serie fotografiche](https://www.loc.gov/pictures/collection/fsa/fsa.html) dal 1935 rendono visibile il disagio sociale. Distinguere il cinema neorealista e l'astrazione di metà secolo dalle nuove onde e dall'arte concettuale. Le tre nuove voci, incluse le teorie dei sistemi, usano base 2 e acceleratore 1, come le scoperte vicine. In Alice a chance costante 2 o 3 su 100 per prova mensile l'attesa geometrica è 50 o 33 mesi. Nessuna identità di frequenza presunta in V. Prestigio condiviso nominale 15 + 10 + 15. Alice conta già lo scopritore e divide per attivi + 1, quindi al più 20 prima dei modificatori per chi arriva sempre primo. V 5021C8–502238 usa un contatore proprio.

`quantum_theory` conserva la famiglia e aggiunge electricity come requisito sperimentale indiretto. Per `uncertainty_principle` il 1925 apre lo studio della [nuova meccanica](https://www.aps.org/apsnews/2025/07/werner-heisenberg-pioneers-quantum-mechanics) prima della [formulazione del 1927](https://plato.stanford.edu/entries/qt-uncertainty/). Industria riesaminerà posizione, catena elettrica e `scientific_forestry`. I dodici programmi eliminano fino a +0,12 additivo di output industriale. Industria e Commercio ne misureranno l'impatto sui prezzi e sulla produzione, senza compensazione automatica.

## 06-P · Pensiero politico e psicologia

**Interpretazione.** Comunicazione di massa, cooperazione e [codificazione diplomatica](https://legal.un.org/diplconf_records/1961_dipl_intercourse/), fino all'[autodeterminazione](https://digitallibrary.un.org/record/206145), modellano capacità di coordinamento. Nessuna adesione o riforma automatica. Propaganda richiede stampa limitata e radio oppure TV, la TV richiede vacuum_tube e il 1936. I test attitudinali appartengono alla selezione professionale del livello 9. La [terapia cognitiva](https://cares.beckinstitute.org/about-cbt/history-of-cbt/) è al livello 11. L'ergonomia resta in Cognitive Science.

**Contratto Alice.** In `parsing/parser_defs.txt`, `parsers_declarations.cpp` e `cultures_parsing.cpp` i campi nazionali di effect confluiscono nel modificatore insieme ai campi di radice. In `nations/nations.cpp` i cinque focus aggiuntivi rispettano il limite demografico, almeno uno, divisore 400 000. A 600 mila e 4 milioni eleggibili con l'intera catena si ottengono 1 e 10. Diplomazia 3×0,05 + 0,03 + 2×0,02 = 0,22, cioè +0,066 al mese prima del tetto 9. I cinque +0,01 amministrativi tra famiglie portano la base da 0,05 a 0,10 senza altri fattori, tetto 1. Commercio riesaminerà il cumulo. In `economy/demographics.cpp` i due human_rights sommano 0,10 ai modificatori dei pesi di riforma e la TV aggiunge 0,01 al campo di coscienza non coloniale. La propaganda dà 0,05 alla repressione. La pluralità in `culture/culture.cpp` applica una volta il valore ×100, con tetto 100. Le invenzioni culturali aggiuntive valgono complessivamente 20 punti se tutte ottenute senza saturazione.

**Scala militare e IA.** Conservare 40 + 40 esperienza e 0,40 + 0,30 rinforzi. In `military/military.cpp` le nuove unità terrestri e navali aggiungono 0,80 all'esperienza iniziale fino a 1. Il fattore nazionale dei rinforzi vale 1,70 a parità di velocità, senza creare uomini. Esercito e Marina riesamineranno congiuntamente tetti, pavimenti e disponibilità. Nessuna esperienza ulteriore da `mass_psychometrics`. Rimossi i due 0,02 RP tecnologici e i due 0,01 nelle invenzioni. A base 8 ciascun 0,02 darebbe 0,16 RP/giorno. In `ai/ai_campaign.cpp` la categoria ricerca pesa ×6 indipendentemente dal valore. Con istruzione il coefficiente delle ultime due tecnologie passa da ×18 a ×3 a prezzo uguale, senza cambiare selettore o pesi V. Le invenzioni non entrano in tale coefficiente.

## 06-U

**06-U1 · Investimento universitario.** Nel candidato 06.09 ogni livello aggiunge 0,002 a research_points_modifier. Con base 8 e 365 giorni si passa da 17,52 RP a sei livelli con 0,001 a 35,04 nel Core e 46,72 in Timeline. Quaranta sedi a otto aggiungono 0,64 al moltiplicatore, contro 0,96 nell'alternativa 0,003. Riesaminare su livelli effettivi, occupazione, disponibilità delle merci e investimenti alternativi. Costo nominale 15 000, tempo 800, 30 acciaio, 90 legname, 90 cemento e 20 carta. Restano one_per_state e i primi sei sblocchi. Solo Timeline aggiunge un livello in universal_education e universal_civic_schooling, con strip da nove celle di 40 px. Direct Immigration resta a sei, senza composizione Timeline.

**06-U2 · Contratto motore.** Victoria II 3.04 usa il livello effettivo e il controllore. Il precedente Alice 2937c716 perde il modificatore esclusivamente nazionale e ignora l'unicità universitaria. Il candidato Dumcem 2955e596 conserva entrambe le liste e accumula per proprietario, comprese più province nello stesso lotto. Il primo ordine prenota il posto per tipo e stato amministrativo. Sono ammessi potenziamenti delle sedi ereditate. Storia ed effetti diretti restano eccezioni. Verificare anche la divergenza navale sulle sedi multiple. Formati 196/47 alla prova 06.09. Per c11e519f usare 198/48 e verificare il digest. Ordini e ricostruzione verificati in [07.15b](deployment/runtime_lab_matrix.md#0715b). Nessuna garanzia di continuità con campagne precedenti. L'associazione delle icone segue la risorsa dichiarata e limita il fotogramma alla strip. La vista estera richiede uno slot dichiarato.

**06-U3 · Automazione nativa 06.10.** Il [6200](../TGC/events/BanksAndUniversities.txt) conserva rinuncia e sei acquisti. Soglia iniziale 25 000, spese 10/20/30/40/50/70 mila e, dal secondo, riserva di 10 000. Tecnologia e cassa hanno veti indipendenti. La quarta scelta consuma uni_ai_3 e la sesta richiede social_alienation. Una nuova sede richiede uno stato senza università e rimuove i marcatori tardivi eventualmente rimasti dopo la perdita dell'edificio. Il sesto acquisto nativo lascia uni_ai_6, senza effetti economici. Core si ferma qui. Le sedi storiche o già a sei senza marcatore non vengono ricostruite a posteriori.

Solo Timeline aggiunge [6204](../TGC_Timeline_1966/events/TGC_University_Expansion.txt). Nove opzioni in un solo evento supererebbero il limite di otto. La continuazione conserva la rinuncia da 90, un solo acquisto eleggibile da 100, base di 1500 mesi e fattori di 6200, proprietario IA civilizzato, sede presente e cooldown di 600 giorni. Richiede esattamente uno dei due marcatori tardivi. Il settimo livello consuma uni_ai_6 e lascia uni_ai_7. L'ottavo consuma quest'ultimo e chiude la catena.

| Livello | Sblocco aggiuntivo | Cassa minima | Addebito provvisorio |
|---|---|---:|---:|
| 7 | Universal Education · `universal_education` | 100 000 | 90 000 |
| 8 | Mass Higher Education · `universal_civic_schooling` | 120 000 | 110 000 |

Si prolunga l'ultimo passo di 20 000 (50 000 → 70 000), mantenendo la riserva di 10 000. Spesa aggiuntiva 200 000, totale 420 000. Progressione lineare provvisoria, senza imporre un nuovo moltiplicatore o equiparare l'evento all'ordine ordinario. La decisione 06.10 estende la convenzione esistente `university = N`. Resta da osservare in verifica integrata se livello nominale, effettivo, cantiere, pagamento e cooldown avanzano insieme. Il marcatore registra l'azione dello script, senza confermare la consegna del motore.

**Confini.** Alice resta escluso tramite project_alice. L'overlay Loader lascia 6200 solo invocabile e non emette il marcatore di ingresso. Le sue costruzioni seguono buildings_ai (soglia 3× costo nominale, spesa minima 0,15, peso upgrade ×3). Il confine presuppone una partita coerente con il profilo, senza importare marcatori nativi in Loader. Il 6203 è indipendente per sede, spesa almeno 0,8, cooldown 4000 giorni, 2/4 prestigio e 0,2/0,1 anni di ricerca. Alice applica 365 volte il flusso giornaliero per la frazione di anno.

## 06-V

**Verifica riproducibile.** Alice allora adottato [2937c716](https://github.com/Dumcem/Project-Alice/tree/2937c7168f2fedbd24a434a9dd9f3b8ee0020e49/src), confronto sviluppo `b1273cf5`. Per Steam 3.04 SHA-256 `62d48c204364dd706584777c2e2b3c7ab3c5f1dd0170872554943575d53d6648`, leggere con dumpbin /disasm:nobytes /range:0xINIZIO,0xFINE le seguenti VA esadecimali. Loader condivide i percorsi nativi esaminati in assenza di sostituzioni note. Nessuna prova dinamica.

|Campo|Riscontro nativo e limite|
|---|---|
|Focus, diplomazia, amministrazione|50B985–50B9A8 confronta il massimo +280. 50C620–50C654 moltiplica e accredita col campo +298. 5203E3–520406 e 532D31–532D4C sommano +60 con altri termini. Mancano misure di saturazione e gettito locale.|
|Radice, pluralità e repressione|562511–562516 e 44BEF0 leggono i nomi della radice, 51032C–51038A somma i vettori delle invenzioni attive. Conservare i due political_reform_desire e il core_pop_consciousness_modifier TV alla radice. Il percorso effect non garantisce tale scrittura. 56EDC3 legge pluralità in +34, 540F27–540F50 converte +2A0 per la repressione. Registro effettivo, risposta POP e tetti ancora parziali.|
|Esperienza e rinforzi|662AA3–662B35 combina +48 con +390 o +388, scrive sulle istanze a zero e limita a 100 000. 5C89D2–5C8A0E moltiplica per (1000 + campo +40)/1000 prima di altri fattori. Verificare i percorsi di creazione e rimpiazzo per tipo prima del riequilibrio.|

Da radice eseguire `python -B -m unittest discover -s tools/deploy/tests -p test_alice_profile.py` e i [controlli Timeline](../TGC/docs/1966_extension_validator.md#run) con drift bidirezionale. La regressione culturale usa sorgenti selezionate dai cataloghi. Riscontro 06.06 su sei profili, Core 175/623, Timeline 300/856, residuo Alice 100/44 in Timeline. Verificati anche ordine e pesi rispetto alla base, condizioni e testi contro la matrice approvata. Il validator copre 233 invenzioni aggiuntive. L'audit passa da 0/1708/2987 a 0/1708/2990 per tre nuove osservazioni di disponibilità. Tutte le 856 invenzioni hanno un limite inferiore diagnostico. Non è una promessa di scoperta.

**Verifica.** La [matrice del laboratorio](deployment/runtime_lab_matrix.md) identifica le revisioni 06.09. I risultati dinamici precedono l'estensione 06.10. Per questa eseguire anche `python -B -m unittest discover -s tools/deploy/tests -p test_extender_profile.py`. I test controllano le condizioni e la forma degli effetti nei cataloghi. Nessuna osservazione di consegna è implicita.

## 06-G · Immagini tecnologiche

Verifica 06.11 secondo [05-D02](technology_design.md#05-d02--continuità-progettuale) e 05-D05. Nei tre Core restano 35 DDS dedicati. Le tre Timeline aggiungono 25 TGA per i livelli tardivi. Rispetto a `948c2f94d` le prime quattro righe sostituiscono immagini esistenti e le altre sedici completano ID prima privi di file dedicato. L'assenza del file non dimostrava un riquadro vuoto in gioco.

La chiave è l'ID del [carrier](../TGC_Timeline_1966/technologies/culture_tech.txt) in [gfx/pictures/tech](../TGC_Timeline_1966/gfx/pictures/tech) con estensione `.tga`, indipendente dal titolo. Il carrier GUI Timeline e la GUI Core dichiarano entrambi `picture` con `GFX_no_tech_image` in `interface/country_technology.gui`. Il GFX comune rimanda a `noimage.tga`. Nessuna modifica alle dichiarazioni. Nel candidato Alice `ee8d938c8`, `src/parsing/cultures_parsing.cpp` considera TGA, DDS, PNG e altrimenti noimage.tga. `src/graphics/texture.cpp` tenta prima il DDS omonimo. Il TGA Timeline `social_psychology` coesiste con il DDS Core del 1910, prioritario in Alice se valido. La risorsa del 1939 usa la chiave distinta `social_psychology_advanced`. L'ordine interno di Victoria II e Loader e la resa in gioco restano fuori dalla verifica statica.

Conservati i soggetti di `universal_education` (aula), `mass_state_media` (stampa), `international_protocol` (assemblea), `media_psychology` (giornali) e `reformative_movements` (dibattito accademico). Le altre risorse locali esaminate ripetono soggetti già usati o evocano un periodo o una funzione diversi, per esempio trattati ottocenteschi, propaganda scolastica e ritratti individuali per la psicologia sperimentale.

**Provenienza.** Tutte le venti scene sotto sono illustrazioni sintetiche originali generate con OpenAI ImageGen per il mandato 06.11, prive di fotografie esterne incorporate. Il seppia richiama la serie Timeline. Persone, simboli e incontri sono illustrativi e non attestano eventi storici. La tavola sorgente in Q0611 segue la tabella per righe di cinque. TGA RGB a 24 bit, 165 × 185, senza trasparenza o cornice. Controllati decodifica, soggetti alla scala nativa e percorsi nei sei cataloghi. Le scelte dipendono dai titoli e dalle funzioni di 06-R e riguardano il fork Timeline. Nessuna proposta upstream senza un equivalente di queste tecnologie.

| ID Timeline | Titolo e anno | Scelta iconografica |
|---|---|---|
| `roaring_twenties` | Interwar Modernism (1921) | Il modello architettonico e la composizione geometrica collegano progetto e arti visive al posto del ricevimento. |
| `depression_expression` | Social Realism and Documentary Arts (1935) | La fatica di una filatrice davanti ai fusi rende leggibile il lavoro industriale attraverso il ritratto documentario, sostituendo la festa. |
| `scientific_philosophy` | Scientific Philosophy (1921) | Il confronto alla lavagna collega logica formale e argomentazione scientifica, assenti nella sala di apparati. |
| `urban_sociology` | Urban Sociology (1919) | La mappa in strada unisce case, fabbrica e osservazione sul campo al posto del paesaggio romantico. |
| `documentary_realism` | Mid-Century Modernism (1950) | Il gesto della pittrice su una grande tela distingue l’astrazione del dopoguerra dal geometrismo precedente. |
| `new_wave_realism` | New Wave and Popular Arts (1962) | La cinepresa leggera in strada rappresenta le riprese in esterni della Nouvelle Vague. |
| `civic_media_institutions` | Contemporary Mass Culture (1966) | Cuffie e giradischi mostrano come la musica registrata entra nella vita quotidiana dei giovani. |
| `applied_epistemology` | Applied Epistemology (1950) | Lo studioso confronta curva e osservazioni per valutare la capacità esplicativa di un modello. |
| `systems_philosophy` | Systems Philosophy (1962) | Il diagramma ad anello rende visibile il concetto di retroazione nei sistemi. |
| `pragmatic_systems_theory` | Philosophy of Scientific Practice (1966) | La regolazione guidata del microscopio esemplifica la trasmissione di conoscenze tacite. |
| `public_school_networks` | Public School Networks (1950) | Lo scuolabus davanti alla scuola rurale mostra come una rete raggiunge alunni dispersi sul territorio. |
| `comparative_education_systems` | Comparative Education Systems (1962) | Due carte di distretti affiancate rendono confrontabili la copertura territoriale e l’accesso. |
| `universal_civic_schooling` | Mass Higher Education (1966) | La platea universitaria gremita mostra il cambio di scala rispetto all’aula secondaria. |
| `multilateral_diplomatic_forums` | Multilateral Diplomacy (1950) | Il piccolo tavolo negoziale fra più delegazioni distingue il confronto diretto dalla plenaria di International Protocol. |
| `treaty_institutionalism` | International Legal Institutions (1962) | L’apposizione di un sigillo sul registro rappresenta la formalizzazione degli impegni dopo il negoziato. |
| `rules_based_diplomatic_order` | International Governance (1966) | Lo scambio di documenti fra delegazioni di diversi continenti richiama la partecipazione dei nuovi Stati agli accordi multilaterali. |
| `social_psychology_advanced` | Applied Social Psychology (1939) | L’osservazione di una prova attitudinale di gruppo illustra la selezione del personale. |
| `cognitive_science` | Cognitive Science (1956) | L’operatrice davanti agli strumenti analogici rappresenta attenzione, percezione ed ergonomia. |
| `applied_cognitive_policy` | Applied Cognitive Psychology (1964) | Il dispositivo didattico meccanico e la guida dell’insegnante mostrano l’apprendimento assistito con riscontro. |
| `behavioral_systems_analysis` | Behavioral Systems Analysis (1966) | L’intervento pubblico davanti a dati aggregati collega la valutazione degli interventi alla discussione collettiva. |

## 06-R · Registro delle decisioni per ID

[05-D05](technology_design.md#05-d05--motivazioni-per-famiglia) si applica al confronto fra `5b8a376ef` e `34a670a6d`, con i due sblocchi di `d86815d06`. I paragrafi 06-F/S/A/P/U forniscono fonti, consumatori e limiti. Le finestre indicano diffusione o studio possibile. I calendari dei livelli 8–12 sono ereditati, anche quando il titolo cambia. Non si presume una data universale di adozione. Per le voci prive di una fonte puntuale la cronologia resta un'interpretazione del periodo, senza attribuzione agli autori originali.

**Lettura.** Per le invenzioni la terna confronta, in ordine, limite, chance e premio con la base. E indica struttura ereditata, R struttura rivista anche solo nei requisiti o nella collocazione, N nuova. Si confrontano i nodi numerici normalizzati di limit, chance e degli effetti, escluso news. Per le tecnologie la colonna riporta gli effetti diretti. Anno e costo base sono conservati. I prezzi rimangono provvisori per l'armonizzazione, come la curva di ricerca e la valutazione complessiva dei ritorni. Nessuna delle cifre rappresenta una misura storica.

**Scale e controprove.**

- **Quantificate** in 06-F/S/U sono le somme e i confronti a base costante, compresi i tagli filosofici scartati e la redistribuzione educativa. I cinque prezzi tardivi ordinari sommano 290 000 RP (40 + 50 + 56 + 68 + 76 mila). Psicologia somma 296 000 (40 + 50 + 60 + 70 + 76 mila). Lo scarto di 6 000 è ereditato. Riesaminarlo insieme al tempo residuo dopo l'ultimo sblocco.
- **Prestigio.** Gli incrementi diretti di estetica 0,15/0,15/0,10/0,10/0,10 sommano 0,60 sul guadagno ammissibile. I premi condivisi sono distinti. I gradini osservati 5–10 per riconoscimenti circoscritti e 15–25 per filoni o programmi sono riferimenti relativi. I premi comuni da 30 a 50 restano sulla scala precedente. La scelta puntuale entro la fascia resta provvisoria dove manca una derivazione indipendente. Misurare il cumulo dopo la divisione tra scopritori.
- **Capacità.** I programmi sociali tardivi aggiungono 0,08 + 0,03 + 0,06 = 0,17 educativo, sotto il singolo premio primario 0,20. Psicologia aggiunge direttamente 0,07 e tramite applicazioni 0,06. Gli incrementi da 0,01 amministrativo e 0,02–0,03 diplomatico dividono fra attuazione interna e negoziato i totali di 06-P. Un +0,01 di pluralità vale un punto prima del tetto in Alice. Due pressioni di riforma da 0,05 ripartiscono 0,10 fra mobilitazione e organizzazione. Sono verifiche di scala, non stime causali. Restano provvisori il rapporto fra capacità e pressione politica e il valore della repressione. I premi militari ereditati attendono il confronto con Esercito e Marina.
- **Accesso.** Un acceleratore di +1 porta una base 2 a 3, +2 la raddoppia. A probabilità costante in Alice l'attesa passa da 50 a circa 33 o 25 prove. Base 1 consente una via lenta, dove un prerequisito assoluto escluderebbe intere traiettorie. Il +3 televisivo dopo il 1950 accelera la diffusione. Le soglie di coscienza e alfabetizzazione sono indicatori di contesto. I valori rivisti per analogia restano provvisori. Riesaminare se il primo accesso utile è sistematicamente oltre il periodo, se i tetti assorbono il premio o se il costo opportunità ribalta il confronto. Non duplicare il premio tramite un altro canale.

Per le tecnologie E/R confronta gli effetti diretti esclusi area, anno, costo, leadership e IA. Nelle tabelle, t e i distinguono tecnologia e invenzione. Dopo la base, ogni addendo è indipendente. conN indica coscienza media almeno N, ts la scuola culturale, lib/fascist/communist l'ideologia al governo, order il valore nazionale ordine, lowL alfabetizzazione sotto 0,5, restricted stampa non libera, broadcast radio o TV, y1950 dal 1950. Nelle righe Timeline la tecnologia della riga precedente di tipo **T** è il genitore. Il limite è riportato per intero per rendere distinguibili requisiti e acceleratori. I collegamenti agli script a inizio pagina restano l'autorità sui dati.

### Progressioni comuni ai sei profili

I sette gradini di 06-F seguono `late_enlightenment_philosophy`, `idealism`, `empiricism`, `analytic_philosophy`, `phenomenology_n_hermeneutic`, `anti__rationalism` e `ontology`. La scala 0,50 per i primi tre e 1 per gli altri quattro è ereditata. Per 06-S il contributo diretto è 0,05 in `malthusian_thought`, 0,10 ciascuno da `positivism` a `social_alienation` passando per `functionalism`, `biologism` e `social_science`, poi 0,20 in `social_psychology`. Si sposta parte della capacità alle prime istituzioni scolastiche e si limita il salto finale, secondo il confronto di 06-S. Migrazione e sblocchi comuni restano ereditati. Le altre progressioni comuni non sono state ritarate.

### Invenzioni comuni ai sei profili

| ID | Accesso | Chance | Premio | Origine | Motivazione |
|---|---|---|---|---|---|
| `logical_positivism` | t:analytic_philosophy & year=1920 | 2 +2 t:ontology +1 i:logical_investigations | shared_prestige=30 | R/R/E | Finestra del Circolo di Vienna. Ontologia e indagini logiche accelerano la ricezione. |
| `phenomenology` | t:phenomenology_n_hermeneutic | 2 +2 t:social_science +1 t:experimental_psychology | shared_prestige=40 | E/R/E | La tradizione ermeneutica basta. Sociologia e sperimentazione rendono più probabile il confronto. |
| `futurism` | t:modernism & year=1908 | 2 +2 t:mass_culture_n_the_avant_garde | shared_prestige=50 | R/R/E | Modernismo e finestra 1908 sostituiscono il vincolo industriale. Il movimento di massa accelera. |
| `quantum_theory` | t:anti__rationalism & t:electricity | 2 +2 t:electrical_power_generation +1 i:vacuum_tube | shared_prestige=50 | R/R/E | Presupposto sperimentale elettrico, con generazione e valvola come acceleratori. Nessun premio industriale. |
| `state_education` | t:positivism | 1 +4 i:infant_schools | education_efficiency=0.08 | E/E/R | Il +4 privilegia la rete infantile già presente. Lo 0,08 anticipa il contributo pubblico senza una seconda tecnologia piena. |
| `darwinism` | t:biologism & year=1858 | 2 +2 i:genetics_heredity +1 i:philosophy_of_language | education_efficiency=0.15 | R/R/R | Dibattito dal 1858. Con 0,15 si preserva la tappa cumulata 0,50 di 06-S. |
| `experimental_social_psychology` | t:social_science | 2 +2 t:experimental_psychology +2 t:behaviorism | core_pop_consciousness_modifier=0.01 shared_prestige=5 | E/E/E | Distinguere metodo sperimentale e tecnologia sociale. Coscienza e riconoscimento restano separati. |
| `scholarships` | t:social_science | 2 +2 i:high_schools +2 i:grammar_schools +1 i:state_education | education_efficiency=0.08 | R/R/R | Anticipo al livello del 1870. Le due reti scolastiche e lo Stato portano la chance da 2 a 7. |

### Estetica · aesthetics · Timeline

| ID | Accesso | Chance | Premio | Origine | Motivazione |
|---|---|---|---|---|---|
| **T** `roaring_twenties` | 1921 · 40000 RP | — | prestige=0.15 | E | Sperimentazione tra le due guerre. Art Deco ha una scheda dedicata. |
| `post_surrealism` | t:roaring_twenties & year=1930 | 1 +2 i:surrealism | shared_prestige=15 | R/R/R | Seconda generazione. La diffusione surrealista facilita la scoperta. |
| `art_deco` | t:roaring_twenties | 2 +1 i:modern_design | shared_prestige=15 | N/N/N | Prestigio delle arti decorative, distinto dalla riforma generale del design. |
| **T** `depression_expression` | 1935 · 50000 RP | — | prestige=0.15 | E | Rappresentazione del lavoro e della crisi attraverso fotografia e cinema, senza presupporre una depressione nazionale. |
| `documentary_photography` | t:depression_expression | 2 +1 t:urban_sociology | shared_prestige=10 plurality=0.01 | N/N/N | Serie fotografiche pubbliche e dibattito sulle condizioni di vita. |
| **T** `documentary_realism` | 1950 · 56000 RP | — | prestige=0.10 | E | Astrazione e neorealismo come percorsi paralleli. Il nome di periodo non esige una guerra. |
| `abstract_expressionism` | t:documentary_realism | 2 +1 i:surrealism | shared_prestige=25 | R/R/E | Spostare dal livello 8. L'influenza surrealista non è requisito. |
| `documentary_realism_program` | t:documentary_realism | 2 +1 t:urban_sociology | shared_prestige=20 | E/R/R | Diffusione del cinema di strada dopo i primi esempi. L’osservazione urbana facilita. |
| **T** `new_wave_realism` | 1962 · 68000 RP | — | prestige=0.10 | E | Distingue Pop, Op e Nouvelle Vague senza premiare la produzione industriale. |
| `op_art` | t:new_wave_realism | 2 +1 t:cognitive_science | shared_prestige=15 | R/R/R | La percezione visiva accelera, senza vincolare l'estetica alla psicologia. |
| `pop_art` | t:new_wave_realism | 2 +1 t:media_psychology | shared_prestige=20 | R/R/R | Diffusione internazionale, non nascita del movimento. |
| `new_wave_realism_program` | t:new_wave_realism | 2 +2 i:documentary_realism_program | shared_prestige=25 | E/R/R | Premiare la circolazione di forme cinematografiche sperimentali. |
| **T** `civic_media_institutions` | 1966 · 76000 RP | — | prestige=0.10 | E | Musica registrata e culture giovanili, con un filone concettuale distinto. |
| `civic_media_institutions_program` | t:civic_media_institutions | 1 +2 i:op_art +1 i:pop_art | shared_prestige=15 plurality=0.01 | E/R/R | Idea e partecipazione del pubblico. La musica rimane nella tecnologia madre. |

### Filosofia · philosophy · Timeline

| ID | Accesso | Chance | Premio | Origine | Motivazione |
|---|---|---|---|---|---|
| **T** `scientific_philosophy` | 1921 · 40000 RP | — | increase_research=1.00 | E | Logica e linguaggio scientifico. Resa ereditata fino all’armonizzazione. |
| `logical_atomism` | t:scientific_philosophy | 2 +1 i:theory_of_descriptions | shared_prestige=20 | E/R/R | Consolidamento di una corrente precedente. La teoria delle descrizioni facilita. |
| `theory_of_descriptions` | t:scientific_philosophy | 3 | shared_prestige=15 | E/R/R | Mantenere come ricezione accademica. Anticipare la genesi richiederebbe una decisione Core. |
| `uncertainty_principle` | t:scientific_philosophy & i:quantum_theory & year=1925 | 2 +1 t:electrical_power_generation | shared_prestige=25 | R/R/E | La fisica quantistica è obbligatoria. Evitare di premiare due volte electricity. Finestra di sviluppo della nuova meccanica. |
| **T** `reformative_movements` | 1935 · 50000 RP | — | increase_research=1.00 | E | Critica delle teorie e analisi normativa. Resa ereditata fino all’armonizzazione. |
| `critical_rationalism` | t:reformative_movements | 2 +1 i:logical_positivism | shared_prestige=20 | E/R/R | Il confronto critico favorisce la scoperta senza imporre adesione. |
| `pure_theory_of_law` | t:reformative_movements | 2 +1 t:international_protocol | shared_prestige=15 | E/R/R | Mantenere l'analisi giuridica senza imporre una costituzione. |
| **T** `applied_epistemology` | 1950 · 56000 RP | — | increase_research=0.50 | E | Spiegazione e semantica. Resa ereditata fino all’armonizzazione. |
| `carnaps_semantics` | t:applied_epistemology | 2 +2 i:logical_positivism | shared_prestige=15 | R/R/R | Distinguere l'analisi dei linguaggi dalla scuola empirista. Conservare il riferimento narrativo a Carnap. |
| `applied_epistemology_program` | t:applied_epistemology | 2 +2 i:carnaps_semantics | shared_prestige=15 education_efficiency=0.02 | E/R/R | Premiare la trasmissione didattica dei modelli, senza duplicare la semantica. |
| **T** `systems_philosophy` | 1962 · 68000 RP | — | increase_research=0.50 | E | Sistemi e cambiamenti di paradigma. Resa ereditata fino all’armonizzazione. |
| `systems_philosophy_program` | t:systems_philosophy | 2 +1 i:critical_rationalism | shared_prestige=20 plurality=0.01 | E/R/R | Mutamento delle convenzioni disciplinari, distinto dalla teoria dei sistemi. |
| `general_systems_theory` | t:systems_philosophy | 2 +1 t:cognitive_science | shared_prestige=15 | N/N/N | Trasferimento di modelli fra discipline, distinto dalla storia dei paradigmi. |
| **T** `pragmatic_systems_theory` | 1966 · 76000 RP | — | increase_research=0.50 | E | Conoscenza tacita e programmi di ricerca. Resa ereditata fino all’armonizzazione. |
| `pragmatic_systems_theory_program` | t:pragmatic_systems_theory | 2 +2 i:systems_philosophy_program | shared_prestige=25 education_efficiency=0.01 | E/R/R | Valutare serie di teorie. La ricezione è possibile già nel periodo del livello 12. |

### Pensiero sociale · social_thought · Timeline

| ID | Accesso | Chance | Premio | Origine | Motivazione |
|---|---|---|---|---|---|
| **T** `urban_sociology` | 1919 · 40000 RP | — | education_efficiency=0.10 | R | Riduce il salto di 0,50. Elimina la migrazione coloniale senza nesso diretto. |
| `chicago_school` | t:urban_sociology | 2 +2 t:social_psychology +1 ts +1 lib | plurality=0.02 | E/E/R | Il predecessore remoto rende usuale il +2. Mantenerlo per continuità, senza dipendenza dall'invenzione omonima. |
| **T** `universal_education` | 1936 · 50000 RP | — | education_efficiency=0.20 max_university=1 | R | Estensione secondaria. Sopprimere anche qui colonial_migration. Nessuna iscrizione automatica. |
| `modern_primary_education` | t:universal_education | 2 +1 ts +1 lib | education_efficiency=0.20 plurality=0.05 | E/E/E | Premio e chance originali. Accessibile direttamente da Universal Education. |
| `modern_secondary_education` | t:universal_education | 2 +1 ts +1 lib | education_efficiency=0.30 plurality=0.05 | E/E/E | Premio e chance originali. Accessibile direttamente da Universal Education. |
| `professional_educators` | t:universal_education | 2 +1 ts +1 lib | education_efficiency=0.50 | E/E/E | Premio e chance originali. Accessibile direttamente da Universal Education. |
| **T** `public_school_networks` | 1950 · 56000 RP | — | education_efficiency=0.20 | R | Coordinamento delle scuole e istruzione adulta. Capacità non vincolata al tipo di regime. |
| `public_school_networks_program` | t:public_school_networks | 2 +2 i:professional_educators +1 lowL | education_efficiency=0.08 | E/R/R | Corsi serali e seconda opportunità, senza incremento istantaneo di literacy. |
| **T** `comparative_education_systems` | 1962 · 68000 RP | — | education_efficiency=0.10 | R | Pianificazione e accessibilità. La comparazione non garantisce una riforma. |
| `comparative_education_systems_program` | t:comparative_education_systems | 2 +1 i:modern_primary_education +1 lowL | administrative_efficiency=0.01 education_efficiency=0.03 | E/R/R | Pianificazione della rete. Nessun servizio gratuito garantito. |
| **T** `universal_civic_schooling` | 1966 · 76000 RP | — | education_efficiency=0.10 max_university=1 | R | Università di massa e istituti tecnici superiori. Nessun livello extra nella proposta base. |
| `universal_civic_schooling_program` | t:universal_civic_schooling | 2 +2 i:modern_secondary_education | education_efficiency=0.06 shared_prestige=10 | E/R/R | Istruzione tecnica superiore, senza conversione diretta in impiegati. |

### Pensiero politico · political_thought · Timeline

| ID | Accesso | Chance | Premio | Origine | Motivazione |
|---|---|---|---|---|---|
| **T** `mass_state_media` | 1919 · 40000 RP | — | max_national_focus=1 administrative_efficiency=0.01 | R | Reti di comunicazione e coordinamento degli uffici. Il beneficio amministrativo resta ai piccoli. |
| `fascist_corporativism` | t:mass_state_media & fascist | 2 +2 order | plurality=0.01 | R/R/R | Condizionare al governo fascista. Rappresentare il dibattito sulla rappresentanza professionale. Eliminare i premi generalizzati contro i ribelli. Valutare evento se si vuole l'adozione. |
| **T** `international_protocol` | 1939 · 50000 RP | — | max_national_focus=1 diplomatic_points=0.05 | R | Scambi e soccorso internazionale senza imporre organizzazioni. |
| `human_rights_movements` | t:international_protocol | 2 +1 con3 +1 con5 +1 con7 +1 lib | radice political_reform_desire=0.05 | E/E/R | Pressione sulle riforme, senza concessione. Ridurre il cumulo. |
| **T** `multilateral_diplomatic_forums` | 1950 · 56000 RP | — | max_national_focus=1 diplomatic_points=0.05 | R | Capacità di negoziare in conferenza distinta dall'adesione. |
| `human_rights_organizations` | t:multilateral_diplomatic_forums & i:human_rights_movements | 2 +1 con5 +1 lib | radice political_reform_desire=0.05 | R/R/R | Passaggio da movimento a reti organizzate. Non crea un ente o un trattato. |
| `multilateral_diplomatic_forums_program` | t:multilateral_diplomatic_forums | 2 +1 t:media_psychology | diplomatic_points=0.03 | E/R/R | Capacità di negoziato multilingue. Nessuna adesione forzata. |
| **T** `treaty_institutionalism` | 1962 · 68000 RP | — | max_national_focus=1 administrative_efficiency=0.01 | R | Registrazione e attuazione interna degli impegni. |
| `treaty_institutionalism_program` | t:treaty_institutionalism | 2 +1 i:multilateral_diplomatic_forums_program | diplomatic_points=0.02 administrative_efficiency=0.01 | E/R/R | Prassi e garanzie diplomatiche. Non impone la ratifica di una convenzione. |
| **T** `rules_based_diplomatic_order` | 1966 · 76000 RP | — | max_national_focus=1 diplomatic_points=0.05 | R | Accordi durevoli e autodeterminazione, senza decolonizzazione automatica. |
| `rules_based_diplomatic_order_program` | t:rules_based_diplomatic_order | 2 +1 i:human_rights_movements | diplomatic_points=0.02 plurality=0.01 | E/R/R | Trattazione internazionale dell'autodeterminazione senza trasferimenti territoriali. |

### Psicologia · psychology · Timeline

| ID | Accesso | Chance | Premio | Origine | Motivazione |
|---|---|---|---|---|---|
| **T** `media_psychology` | 1919 · 40000 RP | — | regular_experience_level=10 reinforce_rate=0.1 | E | Attenzione e persuasione. Conservare la progressione militare originaria. Nessun premio RP. |
| `national_tv_networks` | t:media_psychology & i:vacuum_tube & year=1936 | 1 +2 i:national_radio_networks +3 y1950 | radice core_pop_consciousness_modifier=0.01 | R/R/R | Separare la diffusione televisiva dalla radio e rimuovere la penalità automatica alla repressione. Nessuna fabbrica. |
| `radio_tv_propaganda` | t:media_psychology & broadcast & restricted | 1 +2 fascist +2 communist +1 i:national_tv_networks | suppression_points_modifier=0.05 | R/R/R | Radio sufficiente. La restrizione della stampa è un indicatore imperfetto. Premio permanente solo come tecnica acquisita. |
| **T** `social_psychology_advanced` | 1939 · 50000 RP | — | regular_experience_level=10 reinforce_rate=0.1 | E | Organizzazione e selezione. Conservare la progressione militare originaria. Nessun premio RP. |
| `mass_opinion_research` | t:social_psychology_advanced | 2 +2 i:chicago_school +1 con4 | plurality=0.01 shared_prestige=5 | E/E/R | Il metodo campionario riceve prestigio e pluralità. Rimosso il +0,01 RP per evitare un premio generico alla ricerca. |
| `applied_social_psychology` | t:social_psychology_advanced | 2 +2 i:mass_opinion_research +1 con5 | education_efficiency=0.02 | E/E/R | Distinguerla dal titolo della tecnologia. Rimuovere la coscienza non pertinente. |
| `mass_psychometrics` | t:social_psychology_advanced | 2 +1 t:behaviorism +1 i:mass_opinion_research | shared_prestige=10 | R/R/R | Selezione su larga scala al livello 9. Riconoscimento professionale senza ulteriore esperienza. |
| **T** `cognitive_science` | 1956 · 60000 RP | — | regular_experience_level=10 reinforce_rate=0.1 education_efficiency=0.02 | E | Memoria, percezione ed ergonomia. Conservare la progressione militare originaria. Nessun premio RP. |
| **T** `applied_cognitive_policy` | 1964 · 70000 RP | — | regular_experience_level=10 education_efficiency=0.03 | R | Apprendimento e valutazione. Conservare la progressione militare originaria. Nessun premio RP. |
| `cognitive_behavioral_therapy` | t:applied_cognitive_policy | 2 +1 con4 | shared_prestige=15 | R/R/R | Non retrodatare la sintesi cognitivo-comportamentale completa. Niente pluralità automatica. |
| `evidence_based_education` | t:applied_cognitive_policy | 2 +2 i:mass_psychometrics | education_efficiency=0.04 | E/E/R | Confronto sperimentale di metodi didattici, evitando una denominazione programmatica recente. |
| `mass_media_literacy` | t:applied_cognitive_policy | 2 +1 con5 +1 i:national_tv_networks | plurality=0.01 | E/R/R | Rimuovere il premio di repressione. La lettura critica sostiene il confronto pubblico. |
| **T** `behavioral_systems_analysis` | 1966 · 76000 RP | — | education_efficiency=0.02 plurality=0.01 | R | Valutazione delle politiche e dibattito pubblico. Conservare la progressione militare originaria. Nessun premio RP. |
| `policy_feedback_institutes` | t:behavioral_systems_analysis | 2 +2 i:evidence_based_education | administrative_efficiency=0.01 | E/E/R | Il +0,01 amministrativo sostituisce il +0,01 RP per rappresentare la valutazione delle politiche senza imporre un istituto. |
| `social_impact_modeling` | t:behavioral_systems_analysis | 2 +1 con5 +1 i:policy_feedback_institutes | plurality=0.01 shared_prestige=10 | E/R/R | Eliminare il premio di repressione. Dibattito su conseguenze distributive. |
