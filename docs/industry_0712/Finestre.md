# 07.13b · Accesso alle invenzioni industriali

## A · Giudizio di progetto secondo 05-D03

La specifica 07.12 applicata in 07.13 vincolava anche paesi già preparati alla data osservata di adozione. La [decisione per ID](Cronologia.tsv) prevale per limit e chance. Le colonne pre0713 descrivono il punto di partenza prima dell'implementazione, 0713 la revisione 44fbc258d, le colonne senza suffisso lo stato deliberato. Una sostituzione di ID indica provenienza progettuale, senza equivalenza automatica degli effetti. I motivi precedenti in Decisioni.tsv documentano la derivazione. Non leggere gli anni storici delle motivazioni come requisiti ulteriori.

- **A, 116 conferme.** Contano ricerca e condizioni proprie del contenuto. Non introdurre altre date in assenza di uno scarto motivato. Per esempio sanitation dipende anche da i_empiricism (1860), le radio da national_radio_networks (1900). L'episodio biografico Florence Nightingale dipende dalla Crimea, senza imporre lo stesso calendario alla medicina.
- **B, 4 soglie utili.** Volo pilotato, cianurazione, argano a frizione e vitamine distinguono un impiego pratico dall'esistenza dei principi di base. Conservare rispettivamente 1900, 1885, 1875, 1905. Per le vitamine il veto è probabilistico, la somma più favorevole prima del 1905 è 2 + 4 − 60 = −54.
- **C, 20 ridondanze.** Rimuovere 15 anni espliciti e cinque penalità già assorbiti dalla ricerca ordinaria, inclusa la robotica sperimentale. La data nominale è il massimo delle tecnologie obbligatorie dirette, anche di altri rami. Una concessione anticipata può ora bastare. Riesaminare se cambiano anni o concessioni.
- **D, 30 correzioni.** Aprire dalla generazione tecnica se adeguata, altrimenti conservare un minimo proprio. La data di maturazione aumenta la chance. Un brevetto documenta una possibilità, una prima fabbrica documenta una realizzazione, nessuno dei due misura la diffusione nazionale. Le date intermedie sono scelte di gioco motivate per ID, senza una distanza fissa dal precedente storico.
- **E, 3 requisiti.** Linea mobile e trattrici sono necessarie per organizzare rispettivamente la produzione fordista e l'impiego diffuso di trattrici. Lasciarle come bonus permetteva di saltare la capacità rappresentata. Il tag USA da solo non prova l'impossibilità di una scelta urbanistica. Esporre anche gli USA al medesimo 1% dopo high_ways_free_ways. Sorvegliare il conseguente accesso al −1% sui bisogni vitali poveri e il rischio di ritardo agricolo.
- **F, 3 conferme provvisorie.** Per electrolytic_refining, martin_steel e lixiviation_mills mantenere 1870, 1870 e 1880 finché si possano distinguere prove, impianti stabili e scala industriale per il processo specifico.

### Calibrazione

Con n prove indipendenti e q costante, P = 1 − (1 − q)^n. Su 24 mesi 1% dà 21,43%, 2% dà 38,42%, 4% dà 62,46%. Il primo gradino intero positivo lascia spazio alla frontiera senza rendere maggioritaria una scoperta nel biennio. Su 96 mesi arriva già al 61,90% per mietitrebbiatrici e trattrici se subito eleggibili. Qui si accetta un anticipo ampio per la presenza di precursori. Applicarlo indistintamente all'elettronica sarebbe troppo permissivo. Il microprocessore parte nel 1969 all'1%, 2% con MOS, dal 1971 al 3–4%. Il nylon commerciale parte nel 1936 all'1% (30,36% in tre anni), dal 1939 al 2% o 4% con rayon. Distinguere il precursore utile da un requisito tecnico imprescindibile.

Con un predecessore necessario di cumulata G, aggiornare la cumulata F del successore con F' = F + q(G − F), assumendo le prove del periodo precedente per G. Concedere anche l'esito corrente misura la sensibilità all'ordine. Se q dipende dal predecessore facoltativo conservare le masse separate per possesso. Nello scenario avanzato (ricerca sei mesi dopo l'apertura e acceleratori attivi), il fordismo passa da 0 a 22,10% prima del 1914 ma da 93,93 a 92,12% prima del 1919. La linea obbligatoria può ritardare la coda. Nel recupero bilanciato 07.11 con trattrici già presenti la motorizzazione conserva 33,52% al 1976. Se mancano sempre scende da 18,29% a zero. Sono probabilità condizionate, non frequenze osservate.

## B · Verifica della traduzione in gioco

Eseguire dalla radice `python -m unittest discover -s tools/deploy/tests -p test_alice_profile.py`. Il confronto strutturale nelle sei composizioni verifica anche la granularità intera. Su 176 coppie 53 cambiano, 123 restano identiche. Il riesame 07.13b conferma 89 decisioni aggiornate, 342 cumulativi e 244 margini. Confrontare anche il resto di ogni definizione con 44fbc258d. Nessuna variazione di premi, anni tecnologici, RP o soggetti grafici. La raggiungibilità ordinaria è una possibilità logica a condizioni favorevoli, senza garanzia di disponibilità delle risorse o di avvenimento degli eventi.

**Alice 7a0d9023.** In src/gamestate/system_state.cpp (5252–5322) il turno è mensile al giorno 15. src/culture/culture.cpp (1137–1202) verifica limit, possesso territoriale e invenzione inattiva, confronta il residuo modulo 100 con la conversione intera della chance e applica subito l'esito. In src/scripting/triggers.cpp (5910–5923) si sommano i modificatori soddisfatti alla base e si applica il fattore complessivo. Verificare anche tf_year e src/parsing/trigger_parsing.hpp (96–104, 394) e .cpp (778–796, 836) per anno inclusivo e negazione del gruppo. Una frazione positiva sotto uno si tronca a zero. Una penalità è un veto solo se la somma massima resta non positiva.

**Victoria II 3.04.** Nei dati originali della baseline tgc0713-native si trovano year in limit e nei bonus, NOT, penalità anche combinate e basi nulle. Il repertorio prova l'uso dei costrutti. Non stabilisce giorno, ordine, arrotondamento o dettagli del generatore. Si mantengono costrutti condivisi, basi e incrementi interi. Nessun nuovo affidamento su frazioni o sull'applicazione nello stesso mese. Stime native condizionali alla scansione mensile additiva. Rivalutare al primo riscontro contrario.

## Integrazioni alle fonti storiche 07.10–11

- S1 [Smithsonian · Hiram Moore](https://sirismm.si.edu/EADpdfs/NMAH.AC.1429.pdf#page=3)
- S2 [Smithsonian · Froelich](https://www.si.edu/object/waterloo-boy-model-n-traction-machine%3Anmah_857021)
- S3 [NPS · volo sperimentale](https://www.nps.gov/subjects/nationalregister/upload/NRB43-Complete.pdf#page=15)
- S4 [Brevetto Northrop · richiami precedenti](https://patents.google.com/patent/US626187A/en)
- S5 [Science Museum Group · Bessemer](https://collection.sciencemuseumgroup.org.uk/people/ap24523/bessemer-henry)
- S6 [Nobel · dinamite](https://www.nobelprize.org/uploads/2018/07/Slide_manuscript_All_Prizes_NobelPrizeLessons_2017.pdf#page=1)
- S7 [Nevada Bureau of Mines · Ophir](https://nbmg.unr.edu/ScienceEducation/ScienceOfTheComstock/Physics-Timbering.html)
- S8 [Science Museum Group · Thomas](https://collection.sciencemuseumgroup.org.uk/people/cp48369)
- S9 [MacArthur e Forrest · brevetti precedenti](https://patents.google.com/patent/US403202A/en)
- S10 [ACS · TNT](https://www.acs.org/molecule-of-the-week/archive/t/246-trinitrotoluene.html)
- S11 [Brevetto · escavatore idraulico](https://patents.google.com/patent/US371561A/en)
- S12 [ACS · polimeri di Carothers](https://www.acs.org/content/dam/acsorg/education/whatischemistry/landmarks/carotherspolymers/modern-polymer-science-wallace-h-carothers-historical-resource.pdf#page=6)
- S13 [Brevetto · refrigerazione ad assorbimento](https://patents.google.com/patent/US121975A)
- S14 [Nobel · B1 e fattori accessori](https://educationalgames-staging.nobelprize.org/educational/medicine/vitamin_b1/eijkman.php)

### Riferimenti riutilizzati dal repertorio 07.10

- **1** [DOE · Idroelettrico USA, Appleton 1882 e sviluppo 1940–70](https://www.energy.gov/sites/prod/files/2016/07/f33/Hydropower%20Vision_Ch-2_07-25-2016.pdf#page=5)
- **2** [IAEA · Obninsk 1954 e impianti successivi](https://www-pub.iaea.org/MTCD/Publications/PDF/te_1444_web.pdf#page=10)
- **3** [The Henry Ford · Linea mobile 1913](https://www.thehenryford.org/docs/default-source/default-document-library/default-document-library/early20thcenturymigrationdigikit.pdf?sfvrsn=0#page=33)
- **5** [IFR · GM 1961 e installazione europea del 1967](https://ifr.org/robot-history)
- **8** [IMO · Espansione dagli anni Cinquanta, lavori del 1967 e convenzione del 1972](https://www.imo.org/en/ourwork/safety/pages/containers-default.aspx)
- **9** [CHM · Dimostrazione del MOS nel 1960](https://www.computerhistory.org/siliconengine/metal-oxide-semiconductor-mos-transistor-demonstrated/)
- **10** [ACS · Produzione commerciale del nylon, 1939](https://www.acs.org/content/dam/acsorg/education/whatischemistry/landmarks/carotherspolymers/first-nylon-plant-historical-resource.pdf#page=2)
- **13** [DOE · Blackout del 1965 e coordinamento del 1968](https://www.energy.gov/sites/default/files/oeprod/DocumentsandMedia/BlackoutFinal-Web.pdf#page=112)
- **14** [CHM · Transistor a contatto, 1947](https://www.computerhistory.org/siliconengine/invention-of-the-point-contact-transistor/)
- **20** [DOE · Chicago, reazione controllata del 1942](https://www.energy.gov/lm/metallurgical-laboratory-university-chicago)
- **22** [BASF · Ammoniaca su scala industriale, 1913](https://www.basf.com/global/en/who-we-are/history/chronology/1902-1924/1913)
- **24** [CHM · Microprocessore commerciale del 1971](https://computerhistory.org/events/35th-anniversary-intel-4004-microprocessor/)
- **28** [MIT · Dimostrazione del 1952 e programmazione automatica nel 1959](https://infinite.mit.edu/video/mit-science-reporter%E2%80%94automatically-programmed-tools-1959/)
- **29** [Schneider Electric · Origini industriali del PLC nel 1968](https://www.se.com/uk/en/about-us/company-profile/brands/modicon/)
- **32** [CHM · Test del circuito integrato, 1958](https://www.computerhistory.org/tdih/september/12/)
- **33** [World Steel Association · Forno elettrico e conversione a ossigeno](https://worldsteel.org/wp-content/uploads/The-white-book-of-steel.pdf#page=24)
- **34** [Royal Institution · Induzione, 1831](https://www.rigb.org/explore-science/explore/collection/michael-faradays-ring-coil-apparatus)
- **39** [FAO · Irrigazione e innovazioni complementari nella rivoluzione verde](https://www.fao.org/4/AC621E/ac621e05.htm)
- **40** [IBM · Gestione delle scorte nel programma Apollo](https://www.ibm.com/history/information-management-system)
- **43** [Voestalpine · Processo LD di Linz](https://www.voestalpine.com/stahl/en/The-Steel-Division/News/60-years-of-the-Linz-Donawitz-LD-process)
- **44** [DOE · Shippingport, 1957](https://www.energy.gov/management/december-23-1957-shippingport)
- **51** [CHM · Transistor a giunzione cresciuta, 1951](https://www.computerhistory.org/siliconengine/first-grown-junction-transistors-fabricated/)
- **55** [DOE · Motore a quattro tempi 1876 e automobile 1886](https://www1.eere.energy.gov/vehiclesandfuels/pdfs/deer_2004/session1/2004_deer_fairbanks.pdf#page=13)

### Riferimenti agrari di Storia11

- [mietitrebbiatrice Holt del 1886](https://www.si.edu/object/nmah_857079)
- [trattrice Hart-Parr](https://www.asme.org/about-asme/engineering-history/landmarks/190-hart-parr-tractor)
- [Columbia Basin](https://www.usbr.gov/pn/grandcoulee/cbp/index.html)
- [FAO](https://www.fao.org/4/w2612e/w2612e06a.htm)
- [Borlaug](https://www.nobelprize.org/uploads/2018/06/borlaug-lecture.pdf#page=4)
