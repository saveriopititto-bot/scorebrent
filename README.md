# Prezzo del petrolio (Brent)

App [Streamlit](https://streamlit.io) che scarica il prezzo del petrolio Brent da Yahoo Finance, lo converte in euro e ne analizza l'andamento. Ogni giorno dà uno **score di rifornimento** (+1 rifornisci, 0 neutro, −1 aspetta) e una previsione per i prossimi 5 giorni. Può usare anche la temperatura in Europa, da [Open-Meteo](https://open-meteo.com), l'indice di volatilità del petrolio OVX, il rischio geopolitico (GPR) e i prezzi settimanali alla pompa in Italia, per capire se aiutano a prevedere il prezzo e quanto oscillerà. Tutta l'interfaccia è in italiano, con i termini tecnici spiegati in parole semplici. L'aspetto è lo stesso di [FuelMode](https://fuelmode.streamlit.app/): palette blu petrolio e arancione, font Archivo, barra laterale e contenuto in schede bianche arrotondate, in alto un menù con tutti i bottoni su una riga.

## Da dove partire

Il menù in alto ha, sulla stessa riga, i tre bottoni delle sezioni (blu scuro quello scelto) e quelli delle schede della sezione (azzurro quella aperta). Sugli schermi stretti le schede vanno a capo.

| Sezione | Schede | A cosa serve |
|---|---|---|
| **Rifornimento** | Score rifornimento, Prossimi 5 giorni, Pompa (Italia) | Decidere quando fare il pieno. È la sezione che si apre per prima. |
| **Mercato** | Prezzo, Andamento, Z-score, Meteo, Geopolitica | Guardare il Brent e i dati che possono muoverlo. |
| **Modelli** | Prova di previsione, Oscillazione attesa, Capacità dello score, Formule | Capire quanto sono affidabili le previsioni e come sono calcolate. |

1. **Score rifornimento**: l'indicazione di oggi (+1 rifornisci, 0 neutro, −1 aspetta). In fondo alla scheda c'è la verifica con i prezzi veri alla pompa, che dice se seguirlo ha fatto risparmiare.
2. **Prossimi 5 giorni**: fin dove può arrivare il Brent nei prossimi giorni.
3. **Pompa (Italia)**: i prezzi medi di benzina e gasolio, e dopo quante settimane seguono il Brent.

La sezione scelta finisce nell'indirizzo, quindi si può aprire direttamente: `?sezione=Mercato` o `?sezione=Modelli`. Ogni sezione ricorda l'ultima scheda aperta. Per andare veloce:

- si calcola solo la scheda aperta;
- i dati esterni si scaricano solo quando una scheda li usa (all'apertura, sullo score, servono solo prezzi, OVX e prezzi alla pompa; temperature e GPR arrivano aprendo le loro schede o i modelli);
- lo score di ogni giorno resta in memoria e si ricalcola solo se cambiano i prezzi, α o θ.

A piè di pagina, sotto ogni scheda, c'è il colofon **sCore lab** con versione e diritti riservati, uguale a quello di Refillo. Non compare nella pagina incorporata in FuelMode (`?pagina=score`), che ha già il suo.

## Cosa mostra

L'app ha dodici schede, divise nelle tre sezioni del menù.

### Rifornimento

- **Score rifornimento**: un adattamento dello SCORE 4.0 che dà ogni giorno uno di tre esiti.
  - **+1 rifornisci**: il Brent è sopra la media degli ultimi 30 giorni più di quanto spieghi il suo normale oscillare. I prezzi alla pompa tendono a seguirlo con qualche giorno o settimana di ritardo (la scheda «Pompa (Italia)» misura quanto), quindi conviene fare il pieno prima che salgano.
  - **−1 aspetta**: il Brent è sotto la media più del normale, e la pompa tenderà a scendere.
  - **0 neutro**: il Brent è vicino alla media, oppure il mercato è troppo agitato per fidarsi dello scarto.
  - La scheda mostra lo score di oggi e le sue parti, la formula e un grafico degli ultimi mesi con le soglie.
  - Una tabella mostra cosa ha fatto il Brent nei 5 giorni dopo ogni esito, su tutto lo storico.
  - Se i prezzi alla pompa sono attivi, una verifica mostra come è cambiato il prezzo medio italiano di benzina e gasolio 1 e 2 settimane dopo ogni esito. Dice anche quanto si sarebbe risparmiato in media, per pieno da 50 litri, seguendo lo score.
- **Prossimi 5 giorni**: grafico con il prezzo delle ultime settimane e, tratteggiata, la previsione per i prossimi 5 giorni di borsa, in euro o in dollari.
  - La linea tratteggiata resta al prezzo di oggi, perché la direzione del Brent non si può prevedere dal passato.
  - Attorno ci sono due fasce: dove il prezzo dovrebbe trovarsi in circa 2 casi su 3 e in circa 19 casi su 20. Si allargano giorno dopo giorno.
  - L'ampiezza delle fasce viene dalla previsione dell'oscillazione (modello «+ agitazione e OVX», giorno per giorno, finestra di 20 giorni) e non dipende da «Raggruppa i prezzi».
  - Una tabella riporta gli stessi valori giorno per giorno.
- **Pompa (Italia)**: prezzi medi nazionali settimanali di benzina e gasolio, tasse incluse, dal Weekly Oil Bulletin della Commissione Europea.
  - Ultimo listino con la variazione rispetto alla settimana prima, e grafico accanto al Brent convertito in euro al litro.
  - Tabella del ritardo: per 0–4 settimane, quanto la variazione della pompa segue quella del Brent (correlazione) e quanti centesimi alla pompa segue ogni centesimo di Brent (quota trasferita). Una frase riassume dopo quante settimane reagisce la pompa e quanto trasferisce in tutto.

### Mercato

- **Prezzo**: ultimo prezzo di chiusura in dollari e in euro al barile, variazione rispetto a *n* giorni prima e grafico del periodo scelto (da 1 mese a tutto lo storico, che parte dal 2007).
- **Andamento**: di quanto il prezzo è salito o sceso in ogni giorno o settimana, con un riepilogo:
  - movimento complessivo, variazione tipica, salita e discesa più grandi;
  - quanto è stato lineare l'andamento;
  - forza della variazione recente rispetto all'oscillazione normale;
  - un indice che dice se si muove prima il prezzo o l'agitazione del mercato (l'«area di Lévy»).
- **Z-score**: di quante deviazioni standard il prezzo in euro è lontano dalla sua media mobile, z = (P − media) / deviazione standard.
  - La finestra si sceglie nella scheda: 20, 60, 120 o 250 giorni di borsa.
  - Z-score di oggi, media e deviazione standard della finestra, e percentile dello z di oggi su tutto lo storico.
  - Grafico dello z-score con le linee a 0, ±1 e ±2 (punti colorati per fascia) e grafico del prezzo con la media mobile.
  - Una tabella mostra cosa ha fatto il Brent nei 5 giorni dopo ogni fascia di z (sotto −2, da −2 a −1, da −1 a +1, da +1 a +2, sopra +2), per capire se il prezzo tende a tornare verso la media.
- **Meteo**: quanto fa più caldo o più freddo del normale in Europa, con il grafico accanto a quello del prezzo.
  - La temperatura è la media giornaliera di Berlino, Parigi, Londra, Milano e Madrid.
  - Il «normale» è la media dello stesso periodo dell'anno su tutti gli anni disponibili.
- **Geopolitica**: il Geopolitical Risk Index (GPR) di Caldara e Iacoviello, accanto al grafico del prezzo.
  - Media degli ultimi 7 e 30 giorni, e la divisione fra minacce e atti; 100 è il livello medio dal 1985 al 2019.
  - Grafico delle medie su 7 e 30 giorni e tabella degli eventi principali più recenti, con le etichette originali in inglese.

### Modelli

- **Prova di previsione**: controlla se l'andamento passato aiuta davvero a prevedere un rialzo nei giorni o nelle settimane successive.
  - La prova procede a finestre scorrevoli su tutto lo storico. Il primo 40% serve solo per imparare; poi, ogni mese circa, il modello si riaddestra su tutto il passato e prevede il mese successivo.
  - Il risultato è confrontato con una stima di riferimento che non guarda il passato recente. Per ogni gruppo di dati si vede anche in quanti anni fa meglio del riferimento.
  - Fra i dati usati per prevedere c'è l'oscillazione recente del prezzo: *sigma* (deviazione standard) e *MAD* (deviazione assoluta mediana, meno sensibile ai salti isolati). Contano soprattutto quando si chiede un rialzo minimo sopra lo 0%.
  - Se la temperatura, l'OVX o il GPR sono attivi, la prova include anche un gruppo di dati con ciascuno di essi. «Tutti i dati disponibili» li comprende tutti.
- **Oscillazione attesa**: quanto si muoverà il prezzo nei prossimi giorni o settimane, in % e in euro al barile. Prevedere quanto si muove è molto più fattibile che prevedere in che direzione, perché i periodi agitati tendono a durare.
  - Il modello è una regressione sul logaritmo dell'oscillazione. Usa sigma e MAD recenti (su 5 periodi e sulla finestra mobile), l'agitazione (cioè la distanza fra massimo e minimo) e, se attivo, l'OVX.
  - La scheda mostra anche l'OVX di oggi, tradotto in oscillazione attesa al giorno o alla settimana.
  - Nella prova c'è anche un modello con il rischio geopolitico (GPR).
  - La prova a finestre scorrevoli confronta i modelli con tre riferimenti: «come nel periodo appena passato», «OVX così com'è» e «media storica».
<<<<<<< Updated upstream
  - Gli errori sono misurati come *bias* (errore medio), *MAD* (errore assoluto medio) e *sigma* (deviazione standard dell'errore). Un grafico mostra l'oscillazione vera e quella prevista.
- **Capacità dello score**: quanto lo score resta stabile fra i limiti fissi −1 e +1, le soglie dello score con θ = 1.
  - In alto Cp e Cpk degli ultimi 5 giorni di borsa, con la variazione rispetto a ieri, e la quota di quei giorni con score fra −1 e +1. Sotto, il grafico di Cp e Cpk nel periodo scelto.
  - Cp alto vuol dire che lo score oscilla poco rispetto alla larghezza della fascia; Cpk basso che è vicino a uscirne da un lato. Sopra 1, se continua così, lo score resta quasi sempre dentro la fascia.
  - Il bottone «Esegui la prova della rete» addestra la rete neurale (vedi «Capacità dello score (Cp e Cpk)» più sotto) a finestre scorrevoli e la confronta con «domani come oggi». Mostra errori, miglioramento, Cp e Cpk previsti per domani, il grafico del Cpk vero e previsto e l'area di Lévy confrontata con una passeggiata casuale. Ci vuole circa un minuto; poi il risultato resta in memoria finché non cambia lo score.
  - Usa lo stesso score S della scheda «Score rifornimento», quindi cambia con α. I limiti non seguono θ: restano ±1 anche se nella barra laterale si sceglie un'altra soglia.
- **Formule**: tutte le formule del modello matematico, con spiegazioni e passaggi, nell'ordine in cui vengono applicate: dati e notazione, variazioni e riepiloghi, area di Lévy, temperatura rispetto al normale, prova di previsione del rialzo (regressione logistica, Brier, AUC), oscillazione attesa (regressione ridge e correzione lognormale), fasce dei prossimi 5 giorni, score di rifornimento, prezzi alla pompa e capacità dello score (Cp, Cpk, area di Lévy di (S, dS) e back propagation della rete). Accanto a ogni formula c'è il nome della classe o del metodo del pacchetto `brent` che la calcola.

## Capacità dello score (Cp e Cpk)

Lo script `cpk_levy_nn.py` tratta lo score di ogni giorno come un processo da tenere fra due limiti, USL = 1 e LSL = −1 (le soglie ±θ con θ = 1), e prova a prevedere quanto sarà «capace» nella finestra successiva. Lo stesso calcolo, con gli stessi limiti, è nella scheda «Capacità dello score» della sezione Modelli.

1. **Serie**: lo score S di ogni giorno (o una colonna di un CSV), con i valori fuori da [−1, 1] portati sul limite. Lo script dice quanti giorni sono stati tagliati: con lo score del Brent sono molti, perché S supera spesso ±1.
2. **Finestre** di 5 giorni con passo 1. Per ognuna: media μ, deviazione standard σ (ddof = 1, mai sotto 0.01), Cp = (USL − LSL) / 6σ e Cpk = min(USL − μ, μ − LSL) / 3σ, entrambi fra 0 e 10.
3. **Area di Lévy** del cammino (S, dS), con dS(t) = (S(t+1) − S(t−1)) / 2. È la stessa formula di `CamminoPiano.area_levy`. Attenzione: anche per un moto browniano la media non è 0, perché dS dipende da S e il cammino gira in media in senso orario (su 5 giorni l'area attesa è −s²/2, con s² la varianza degli incrementi). Per questo lo script la confronta con le passeggiate casuali fatte con gli stessi incrementi rimescolati: z oltre ±2 vuol dire che la serie non si muove come una passeggiata casuale. L'errore standard usa le finestre effettive (n / 5), perché quelle vicine condividono quasi tutti i giorni.
4. **Rete neurale** con uno strato nascosto (16 neuroni tanh, uscita lineare), back propagation scritta in numpy, penalità L2. Ingresso: μ, σ, Cp, Cpk e area delle finestre k e k−1; bersaglio: Cp e Cpk della finestra k+1. Ingressi e bersagli sono standardizzati con le sole statistiche dell'addestramento.
5. **Prova a finestre scorrevoli**: il primo 70% serve solo per imparare; poi ogni 21 finestre la rete si riaddestra su tutto il passato e prevede il blocco successivo (`FinestreScorrevoli`, come nelle altre prove). Il riferimento è «domani come oggi»: Cp e Cpk della finestra k. Con `--passo 0` c'è un solo taglio 70% / 30%.

```bash
python cpk_levy_nn.py                          # dati sintetici di prova
python cpk_levy_nn.py --brent                  # score S dai prezzi del Brent (serve la rete)
python cpk_levy_nn.py --csv dati.csv --col score_gg
```

Altre opzioni: `--finestra`, `--train`, `--passo`, `--nascosti`, `--epoche`, `--alpha` e `--theta` (con `--brent`).

**Come leggere il risultato**: due finestre vicine hanno 4 giorni su 5 in comune, quindi «domani come oggi» è un riferimento molto difficile da battere. Sui dati sintetici e sullo score calcolato dai prezzi sintetici dei test la rete fa peggio del riferimento (miglioramento negativo). Una rete utile deve avere miglioramento positivo, non solo un MAE piccolo.
=======
  - Gli errori sono misurati come *bias* (errore medio), *MAD* (errore assoluto medio) e *sigma* (deviazione standard dell'errore). Un grafico mostra l'oscillazione vera e quella prevista, con i punti outlier evidenziati.
- **Formule**: tutte le formule del modello matematico, con spiegazioni e passaggi, nell'ordine in cui vengono applicate: dati e notazione, variazioni e riepiloghi, area di Lévy, temperatura rispetto al normale, prova di previsione del rialzo (regressione logistica, Brier, AUC), oscillazione attesa (regressione ridge e correzione lognormale), fasce dei prossimi 5 giorni, score di rifornimento e prezzi alla pompa. Accanto a ogni formula c'è il nome della classe o del metodo del pacchetto `brent` che la calcola.
>>>>>>> Stashed changes

## Impostazioni

Sono nella barra laterale, in quattro gruppi, tranne la scelta della valuta, che sta dentro la scheda «Prossimi 5 giorni».

| Gruppo | Impostazione | Cosa fa | Schede |
|---|---|---|---|
| Score rifornimento | Sensibilità alla turbolenza (α) | Quanto lo score si avvicina a «neutro» quando il mercato è più agitato del normale | Score rifornimento, Capacità dello score |
| | Soglia (θ) | Di quante oscillazioni tipiche il Brent deve allontanarsi dalla media dei 30 giorni per dare +1 o −1 | Score rifornimento |
| Prezzo e grafici | Periodo mostrato nei grafici | Da 1 mese a tutto lo storico | Score rifornimento, Pompa (Italia), Prezzo, Meteo, Geopolitica, Capacità dello score |
| | Confronta con il prezzo di quanti giorni fa | Giorni per la variazione mostrata in alto | Prezzo, Andamento |
| Analisi | Raggruppa i prezzi | Giorno per giorno o settimana per settimana | Andamento, Prova di previsione, Oscillazione attesa |
| | Quanti giorni/settimane analizzare | Quanti periodi recenti mostrare nei grafici e nel riepilogo | Andamento |
| | Ampiezza della finestra mobile | Quanti periodi si guardano insieme per calcolare sigma, MAD, «chi anticipa chi» e la temperatura media | Andamento, Prova di previsione, Oscillazione attesa |
| | Quanto avanti prevedere | L'orizzonte della previsione | Prova di previsione, Oscillazione attesa |
| | Rialzo minimo da prevedere | 0% = basta che il prezzo salga; 2% = deve salire di più del 2% | Prova di previsione |
| Dati | Prezzi alla pompa in Italia | Scarica i prezzi settimanali di benzina e gasolio | Score rifornimento, Pompa (Italia) |
| | Volatilità attesa dal mercato (OVX) | Scarica l'OVX e lo usa nello score e nelle previsioni | Score rifornimento, Prossimi 5 giorni, Prova di previsione, Oscillazione attesa |
| | Temperatura in Europa | Scarica le temperature e le aggiunge alle previsioni | Meteo, Prova di previsione, Oscillazione attesa |
| | Rischio geopolitico (GPR) | Scarica il GPR e lo aggiunge alle previsioni | Geopolitica, Prova di previsione, Oscillazione attesa |
| | Aggiorna i dati | Riscarica prezzi, OVX, GPR, temperature e prezzi alla pompa invece di usare quelli in memoria | Tutte |
| (nella scheda) | Mostra in | Euro o dollari | Prossimi 5 giorni |

Se un dato è spento, le parti che lo usano dicono quale casella attivare in «Dati».

## Come leggere i risultati

**Prova di previsione** (il prezzo salirà?)

- *Miglioramento sul riferimento*: positivo vuol dire che il modello sbaglia meno della stima che dà sempre la stessa probabilità.
- *Capacità di distinguere*: 0.5 è come tirare a indovinare, 1 è perfetto. Sotto la tabella c'è il margine dentro cui può variare per puro caso.
- *Anni in cui fa meglio*: un modello utile vince nella maggior parte degli anni, non solo in media.
- Con rialzo minimo 0% è normale che nessun gruppo batta il riferimento: la direzione del prezzo dal solo passato è quasi imprevedibile. Con una soglia sopra lo 0% contano di più sigma e MAD.

**Score rifornimento**

- Lo score continuo S misura di quante «oscillazioni tipiche in 5 giorni» il Brent è lontano dalla media dei 30 giorni. Diventa +1 sopra θ e −1 sotto −θ; con θ = 1 lo scarto deve superare un movimento normale di 5 giorni.
- La *stabilità* vale 1 con mercato calmo. Quando l'oscillazione attesa supera quella normale scende verso 0 e avvicina lo score a «neutro».
- Per regolarlo: se nella tabella storica +1 e −1 si comportano quasi come «Tutti i giorni», alza θ. I segnali diventano più rari ma più netti. Abbassa α se vuoi che lo score resti attivo anche nei periodi agitati.
- Lo score riguarda il Brent: la scelta del distributore dipende anche dai prezzi locali, che l'app non conosce.
- Nella tabella storica, il segnale è coerente se dopo un +1 il Brent è salito più spesso della media di tutti i giorni e dopo un −1 meno spesso. Questa tabella guarda solo il Brent.
- La verifica con i prezzi alla pompa è la prova vera. Lo score funziona se dopo un +1 la pompa è salita e dopo un −1 è scesa. Il *risparmio medio per pieno* è positivo se seguirlo ha fatto spendere meno: con +1 si fa il pieno subito invece che 1 o 2 settimane dopo, con −1 si aspetta. Conta anche quante volte ha fatto risparmiare, non solo la media.

**Pompa (Italia)**

- Nella tabella del ritardo, la riga con la correlazione più alta dice dopo quante settimane la pompa reagisce al Brent. Una correlazione vicina a 0 vuol dire che a quel ritardo non c'è legame.
- La *quota trasferita* dice quanti centesimi alla pompa segue ogni centesimo di Brent al litro. Sommata sui vari ritardi è di solito sotto 1: accise e costi fissi non seguono il petrolio.
- Il grafico del Brent in €/litro mostra il costo della sola materia prima. La distanza dal prezzo alla pompa sono tasse, raffinazione e distribuzione.

**Prossimi 5 giorni**

- La fascia più scura contiene il prezzo in circa 2 casi su 3, quella più chiara in circa 19 su 20, se il prezzo si comporta come nel passato. Nei giorni di notizie improvvise può uscirne più spesso.
- Le date sono i giorni lavorativi successivi: non tengono conto delle festività di borsa.

**Meteo e Geopolitica**

- Sono dati di contesto: mostrano se fa più freddo o più caldo del solito in Europa e se il mondo è più teso del normale. Il grafico del prezzo sotto serve per confrontarli a occhio.
- Che contino davvero per il Brent lo dicono le prove: nella «Prova di previsione» e nell'«Oscillazione attesa» si confrontano i gruppi con e senza temperatura o GPR. Se il gruppo con il dato in più non fa meglio, quel dato non aiuta a prevedere.
- Per il GPR, un valore sopra 100 vuol dire più articoli del solito su guerre e tensioni. Le *minacce* misurano la paura di un conflitto, gli *atti* i conflitti in corso. Gli eventi in tabella sono le etichette degli autori, in inglese.

**Oscillazione attesa** (quanto si muoverà il prezzo?)

- *Oscillazione attesa*: movimento tipico previsto per ogni giorno o settimana. Se è sopra il normale, il mercato è più agitato del solito.
- *Movimento probabile*: in circa 2 casi su 3 la variazione complessiva resta dentro questo intervallo.
- La previsione in alto e le fasce di «Prossimi 5 giorni» usano il modello «+ agitazione e OVX» (o «+ agitazione» se l'OVX non c'è), anche se nella prova un altro modello fa meglio. Temperatura e GPR entrano solo nella prova.
- Nella prova, *bias* vicino a zero vuol dire che il modello non sovrastima né sottostima. *MAD* e *sigma* più bassi vogliono dire errori più piccoli e più costanti. *Miglioramento* e *anni in cui fa meglio* sono misurati contro «come nel periodo appena passato». Il riferimento «OVX così com'è» dice quanto vale da sola l'opinione del mercato: se un modello lo batte, aggiunge qualcosa a ciò che il mercato già sa.

## Metodo in breve

- **Prova a finestre scorrevoli**: entrambe le prove imparano sul primo 40% dello storico. Poi, ogni 21 giorni (o 4 settimane), si riaddestrano su tutto il passato e prevedono il blocco successivo. Dal periodo di studio si escludono i casi il cui esito non era ancora noto all'inizio del blocco, così il modello non vede mai il futuro.
- **Previsione del rialzo**: regressione logistica con penalità ridge sui dati della finestra mobile, cioè variazione di prezzo e agitazione, legame fra i due, area di Lévy, sigma, MAD, temperatura, OVX e GPR.
- **Previsione dell'oscillazione**: regressione ridge sul logaritmo dell'oscillazione dei prossimi periodi, con una correzione per non sottostimarla tornando dalla scala logaritmica. La previsione mostrata in alto nella scheda usa il modello «+ agitazione e OVX», oppure «+ agitazione» se l'OVX non è disponibile.
- **Score rifornimento**: S = ln(Pₜ / P̄₃₀) / (σ·√5) · e^(−α·max(0, σ/σ_norm − 1)). Pₜ è il Brent in euro di oggi e P̄₃₀ la media degli ultimi 30 giorni di calendario. σ è l'oscillazione attesa al giorno (modello «+ agitazione e OVX») e σ_norm l'oscillazione tipica osservata fino a quel giorno. È lo SCORE 4.0 riadattato: il rapporto fra prezzo e media prende il posto del rapporto fra tempo di riferimento e tempo effettivo, σ√5 fa da normalizzazione e l'esponenziale è la stabilità. Per i giorni passati σ viene calcolata con il modello riaddestrato ogni mese, senza guardare il futuro.
- **Fasce dei prossimi 5 giorni**: con oscillazione attesa σ al giorno, dopo k giorni la fascia va da P·e^(−zσ√k) a P·e^(zσ√k), con z = 1 (2 casi su 3) e z = 1.96 (19 su 20). In dollari si usa la stessa ampiezza in percentuale.
- **OVX**: è una volatilità annua in %. Per confrontarlo con l'oscillazione per periodo si divide per √252 (giorni) o √52 (settimane).
- **Ritardo della pompa**: sulle serie settimanali allineate al lunedì del listino, la variazione del Brent in €/litro nella settimana w si confronta con quella della pompa nella settimana w+k, per k da 0 a 4. La quota trasferita è la pendenza della retta; la somma delle quote positive dice quanto passa in tutto alla pompa.
- **Verifica dello score sulla pompa**: per ogni listino si prende l'esito dello score del lunedì (o dell'ultimo giorno di borsa prima). Il risparmio per pieno è 50 × esito × (prezzo dopo h settimane − prezzo di oggi), mediato sulle settimane con +1 o −1.
- **GPR**: nei dati per prevedere entra il logaritmo della media degli ultimi 7 giorni di calendario, oppure della media della settimana. Quando gli ultimi giorni non sono ancora pubblicati si usa l'ultimo valore disponibile, per al massimo 10 giorni di borsa.
- **Temperatura rispetto al normale**: il normale è la media dello stesso giorno dell'anno su tutti gli anni disponibili, smussata su 31 giorni.

## Avvio

Serve Python 3.10 o successivo.

```bash
pip install -r requirements.txt
streamlit run app.py
```

L'app si apre nel browser all'indirizzo http://localhost:8501. Deve poter raggiungere:

- Yahoo Finance (`query1.finance.yahoo.com`, `query2.finance.yahoo.com`, `fc.yahoo.com`) per i prezzi e l'OVX;
- Open-Meteo (`archive-api.open-meteo.com`, `api.open-meteo.com`) per le temperature. Se Open-Meteo non risponde, l'app funziona lo stesso senza la temperatura;
- `www.matteoiacoviello.com` per il rischio geopolitico (GPR). Anche senza GPR l'app funziona;
- `www.fuel-prices.eu` per i prezzi settimanali alla pompa in Italia. Anche senza, l'app funziona.

### Su Streamlit Community Cloud

L'app si pubblica scegliendo questo repository, il branch `main` e il file `app.py`; le librerie vengono installate da `requirements.txt`.

Dopo un aggiornamento che cambia più file, Streamlit può ricaricare solo `app.py` e tenere in memoria la versione vecchia dei pacchetti `brent` e `interfaccia`. Ne nasce un errore come `got an unexpected keyword argument`. In quel caso basta riavviare l'app: **Manage app → ⋮ → Reboot app**.

### Antifreeze: l'app sempre sveglia

Streamlit Community Cloud mette in ibernazione le app che nessuno apre per un po'. Chi la apre dopo, anche dentro la scheda «Petrolio» di FuelMode, trova la pagina «This app has gone to sleep» e deve aspettare che riparta. Per evitarlo, il workflow **Antifreeze** (`.github/workflows/antifreeze.yml`) apre l'app ogni ora con lo script `tieni_sveglia.py`.

- Lo script usa un browser vero (Chromium con Playwright), perché una semplice richiesta all'indirizzo non conta come visita: serve una sessione di Streamlit.
- Se l'app dorme già, preme il bottone «Yes, get this app back up!» e aspetta che riparta.
- Se dopo 3 minuti l'app non si è caricata, il workflow fallisce e GitHub manda la solita email di errore.
- Parte ogni ora, e non ogni 6 ore, perché GitHub ritarda o salta molte esecuzioni programmate: in refillo, con «ogni 6 ore», partiva meno di 2 volte al giorno e trovava quasi sempre l'app già addormentata.
- Si può lanciare anche a mano da **Actions → Antifreeze → Run workflow**, eventualmente con un altro indirizzo.

GitHub sospende i workflow programmati di un repository senza aggiornamenti da 60 giorni e lo segnala per email: basta riattivarlo da **Actions → Antifreeze → Enable workflow**.

Per provarlo sul proprio computer:

```bash
pip install -r requirements-antifreeze.txt
python -m playwright install chromium
python tieni_sveglia.py                                  # https://scorebrent.streamlit.app/
python tieni_sveglia.py --url http://localhost:8501/     # l'app avviata in locale
```

## Esportazione in Supabase (per FuelMode)

Ogni giorno lo score di rifornimento viene scritto nella tabella `brent_score` di Supabase, una riga per giorno di borsa, così FuelMode può leggerlo. Lo fa lo script `esporta_score.py`, che usa gli stessi dati e lo stesso calcolo dell'app (`brent.fonti` e `brent.score.ScoreRifornimento`). Con α = 1 e θ = 1 il valore in Supabase è identico a quello della scheda «Score rifornimento».

### Da fare una volta

1. **Creare la tabella**: in Supabase apri *SQL Editor → New query*, incolla il contenuto di `supabase/brent_score.sql` ed esegui. La tabella si può leggere con la chiave pubblica (`anon`); scrive solo lo script, con la chiave `service_role`.
2. **Aggiungere i segreti su GitHub**: nel repository, *Settings → Secrets and variables → Actions → New repository secret*:
   - `SUPABASE_URL`: l'indirizzo del progetto, per esempio `https://abcdefgh.supabase.co` (in Supabase: *Project Settings → API*);
   - `SUPABASE_SERVICE_ROLE_KEY`: la chiave `service_role` dalla stessa pagina. È una chiave segreta: va solo nei segreti di GitHub, mai in FuelMode, nell'app o nel codice.
3. **Caricare lo storico**: in GitHub, *Actions → Esporta score in Supabase → Run workflow*, con «giorni» = `0`. Scrive tutti i giorni dal 2015 circa.

Questi passaggi sono già fatti: la tabella esiste, i segreti sono configurati e lo storico è caricato (prima esecuzione: 2852 righe). Servono di nuovo solo se si cambia progetto Supabase.

Da quel momento il workflow (`.github/workflows/esporta-score.yml`) parte da solo dal lunedì al venerdì alle 22:30 UTC, dopo la chiusura del Brent. Ogni volta invia gli ultimi 5 giorni, così recupera anche un giorno saltato. Le righe già presenti vengono aggiornate, non duplicate.

### Colonne della tabella `brent_score`

| colonna | significato |
|---|---|
| `data` | giorno di borsa (chiave) |
| `esito` | +1 rifornisci, 0 neutro, −1 aspetta |
| `score` | score continuo S |
| `brent_eur`, `media_30_eur` | Brent in euro al barile e media degli ultimi 30 giorni |
| `scarto` | ln(prezzo / media 30 giorni) |
| `oscillazione_5g` | oscillazione attesa in 5 giorni (0.05 = 5%) |
| `stabilita` | fattore di stabilità, fra 0 e 1 |
| `alpha`, `theta` | parametri usati |
| `modello` | modello dell'oscillazione («+ agitazione e OVX», o «+ agitazione» se quel giorno l'OVX mancava) |
| `aggiornato_il` | quando è stata scritta la riga |

### Leggere lo score da FuelMode

FuelMode ([fuelmode.streamlit.app](https://fuelmode.streamlit.app/), repository [test3](https://github.com/saveriopititto-bot/test3)) lo legge già, e il collegamento è attivo. In cima alla scheda «Risultato» il riquadro «Consiglio» segue l'esito, con un cerchio colorato: «Conviene» con bordo verde e freccia in su (+1), «Rifornisci» con bordo arancione e pallino (0), «Aspetta» con bordo rosso e freccia in giù (−1). Lo score non cambia il calcolo del risparmio né la classifica dei distributori.

La scheda «Petrolio» di FuelMode incorpora invece questa app, aperta solo sulla pagina «Score rifornimento»: indirizzo `https://scorebrent.streamlit.app/?embed=true&pagina=score`. Con `?pagina=score` l'app mostra solo quella pagina, senza titolo, barra laterale e altre schede, con le impostazioni predefinite (α = 1, θ = 1). Non scarica meteo e rischio geopolitico, che allo score non servono. Nasconde anche intestazione e margini della pagina: la scheda bianca dello score riempie il riquadro di FuelMode ed è allineata ai bordi delle sue schede. La barra «Built with Streamlit / Fullscreen» che Streamlit Cloud aggiunge in fondo all'app incorporata non si può togliere da qui: la copre FuelMode, con una fascia del colore dello sfondo.

Se dopo un aggiornamento di questa app FuelMode mostra ancora tutta l'app invece della sola pagina dello score (oppure `https://scorebrent.streamlit.app/?pagina=score` mostra ancora titolo e schede), Streamlit Cloud non ha ricaricato la versione nuova: basta riavviare scorebrent con **Manage app → ⋮ → Reboot app**.

Per leggere lo score da Supabase, nei Secrets dell'app FuelMode su Streamlit Cloud (*Manage app → ⋮ → Settings → Secrets*) servono:

```toml
SUPABASE_URL = "https://<progetto>.supabase.co"
SUPABASE_ANON_KEY = "<chiave anon o publishable>"
```

Si usa la chiave **pubblica** (`anon` o `publishable`), che permette solo di leggere, mai quella `service_role`.

Qualunque altra app può leggerlo allo stesso modo: basta la chiave pubblica. L'esito più recente:

```
GET https://<progetto>.supabase.co/rest/v1/brent_score?select=data,esito,score&order=data.desc&limit=1
apikey: <chiave anon>
```

Con la libreria JavaScript di Supabase:

```js
const { data } = await supabase.from("brent_score").select("data, esito, score")
  .order("data", { ascending: false }).limit(1);
```

Con Python, senza librerie di Supabase:

```python
import requests
r = requests.get("https://<progetto>.supabase.co/rest/v1/brent_score",
                 params={"select": "data,esito,score", "order": "data.desc", "limit": 1},
                 headers={"apikey": "<chiave anon>"})
oggi = r.json()[0]   # oggi["esito"]: 1 rifornisci, 0 neutro, -1 aspetta
```

Il dato cambia una volta per giorno di borsa, poco dopo le 22:30 UTC: basta leggerlo una volta al giorno o all'apertura dell'app.

### Provare lo script sul proprio computer

```bash
pip install -r requirements-export.txt
python esporta_score.py --prova            # calcola e stampa le ultime righe, senza inviarle
SUPABASE_URL=... SUPABASE_SERVICE_ROLE_KEY=... python esporta_score.py   # invia gli ultimi 5 giorni
```

Opzioni: `--giorni N` (0 = tutto lo storico), `--alpha` e `--theta` (default 1). Gli α e θ scelti nella barra laterale dell'app non cambiano l'esportazione. Per usare valori diversi, cambiali nel workflow e rilancialo con «giorni» = `0` per riscrivere lo storico.

## Test automatici

I test sono nella cartella `tests/` e girano senza connessione: Yahoo Finance, Open-Meteo, GPR e prezzi alla pompa sono sostituiti da dati sintetici sempre uguali (`tests/conftest.py`).

```bash
pip install -r requirements-dev.txt
python -m pytest
```

Ci vuole circa un minuto. GitHub li esegue da solo (workflow «Test», `.github/workflows/test.yml`) a ogni pull request e a ogni aggiornamento di `main`, con Python 3.10 e 3.12.

| File | Cosa controlla |
|---|---|
| `test_zscore.py` | Z-score: valore a mano, niente z con prezzo fermo, invarianza per scala e traslazione, percentile, fasce della verifica che coprono tutti i giorni. |
| `test_cammino.py` | Variazioni, riepiloghi e linearità; area di Lévy: quadrato di area 1, invarianza per traslazione, cambio di segno, zero se un canale dipende linearmente dall'altro, segno positivo quando il prezzo anticipa. |
| `test_mercato_meteo.py` | Prezzo in euro e cambio, settimane che finiscono il venerdì, OVX diviso per √252, temperatura rispetto al normale (anche negli anni bisestili). |
| `test_modelli.py` | Standardizzazione, regressione logistica e ridge, correzione lognormale, finestre scorrevoli che non usano il futuro, AUC, Brier e anni vinti. |
| `test_previsioni.py` | Predittori e prove di rialzo e oscillazione. Su una passeggiata casuale la prova non deve trovare previsioni utili; su una serie con momentum sì. Cambiare i prezzi dopo un giorno non deve cambiare le previsioni fatte fino a quel giorno. |
| `test_score_pompa.py` | Formula dello score, stabilità, soglie (±θ incluse), storico e verifica; ritardo della pompa e risparmio per pieno. |
| `test_fonti.py` | Le fonti dati: righe impossibili scartate, almeno 3 città per la temperatura, solo prezzi italiani. |
| `test_esporta.py` | Righe per Supabase, invio a blocchi da 500, errori dell'API, riga di comando, e che il modello si importi senza Streamlit. |
| `test_app.py` | L'app intera con il simulatore di Streamlit: il menù e le tre sezioni, settimana per settimana, la prova della rete nella scheda «Capacità dello score», la finestra della scheda «Z-score», la pagina per FuelMode, dati esterni spenti o irraggiungibili, Yahoo irraggiungibile, un errore che resta nella sua scheda. |
| `test_capacita.py` | Cp e Cpk, area di Lévy uguale alla formula originale, finestre mobili, back propagation uguale al gradiente numerico, prova che non usa il futuro, riferimento «domani come oggi», area di una passeggiata casuale e riga di comando. |
| `test_regressione.py` | Lo score di ogni giorno (quello che va in Supabase) e le tabelle delle due prove devono restare uguali ai valori salvati in `tests/riferimenti/`. |

Se una modifica al modello cambia i risultati di proposito, `test_regressione.py` fallisce: si controlla che la differenza sia quella voluta e si rigenerano i valori di riferimento con `python -m tests.riferimenti`.

## File

| File | Contenuto |
|---|---|
| `app.py` | Punto di avvio dell'app: crea `interfaccia.app.App` e la esegue. |
| `brent/` | Il modello matematico, a classi e senza Streamlit: lo usano sia l'app sia lo script di esportazione. |
| `brent/fonti.py` | Download dei dati: `FonteYahoo` (Brent, cambio, OVX), `FonteMeteo` (Open-Meteo), `FonteGpr` (rischio geopolitico), `FontePompa` (prezzi alla pompa). |
| `brent/mercato.py` | `PrezziBrent` (prezzi in euro, raggruppati per giorno o settimana), `Frequenza`, `Ovx` (volatilità per periodo) e `SerieAnalisi` (le serie x, y, m, o, g allineate). |
| `brent/zscore.py` | `ZScore` (z-score su media mobile, percentile nello storico, verifica dei 5 giorni dopo ogni fascia). |
| `brent/cammino.py` | `Percorso` e `Riepilogo` (variazioni fra periodi, riepiloghi e linearità), `CamminoPiano` (area di Lévy, anche su finestra mobile). |
| `brent/meteo.py` | `AnomaliaStagionale`: temperatura rispetto al normale. |
| `brent/modelli.py` | I mattoni dei modelli: `InsiemiPredittori`, `Standardizzatore`, `RegressioneLogistica`, `RegressioneRidge`, `FinestreScorrevoli` (prova senza usare il futuro), `Punteggi` (Brier, AUC, anni vinti, residui e outliers) e `grafico_outliers`. |
| `brent/rialzo.py` | `PrevisioneRialzo`: predittori della finestra mobile e prova della previsione del rialzo. |
| `brent/oscillazione.py` | `PrevisioneOscillazione`: predittori, previsione, previsione scorrevole e prova dell'oscillazione. |
| `brent/score.py` | `ScoreRifornimento` (score, storico e verifica sul Brent), `Esito` (+1, 0, −1) e `StoricoScore`. |
| `brent/capacita.py` | `LimitiSpecifica` (Cp, Cpk), `FinestreCapacita` (finestre mobili e area di Lévy), `ReteNeurale` (strato nascosto e back propagation), `PrevisioneCapacita` (prova a finestre scorrevoli e previsione) e `AreaLevyRiepilogo`. |
| `brent/pompa.py` | `AnalisiPompa`: ritardo della pompa rispetto al Brent e verifica dello score sui prezzi alla pompa. |
| `interfaccia/` | L'interfaccia Streamlit. |
| `interfaccia/app.py` | `App`: configura la pagina, legge le impostazioni, carica i dati e mostra la scheda scelta (o la sola scheda dello score con `?pagina=score`). |
| `interfaccia/menu.py` | `Menu`: i bottoni delle sezioni e delle schede su una riga, con la sezione scelta nell'indirizzo (`?sezione=`). |
| `interfaccia/impostazioni.py` | `Impostazioni`: la barra laterale. |
| `interfaccia/caricamento.py` | `Caricamento`: le fonti di `brent/fonti.py`, il calcolo dello score e la prova della rete su Cp e Cpk, con la cache di Streamlit. |
| `interfaccia/contesto.py` | `Contesto`: impostazioni, dati scaricati al primo uso (`DatoFacoltativo` per quelli che possono mancare) e calcoli condivisi dalle schede, come lo score. |
| `interfaccia/grafici.py` | `Grafici`: i grafici nel tempo con le date in formato italiano. |
| `interfaccia/stile.py` | `Palette` e `Stile`: lo stile di FuelMode, CSS globale, colofon e colori, usati anche per gli esiti dello score (verde +1, arancione 0, rosso −1). |
| `interfaccia/schede/` | Una classe per scheda, tutte figlie di `Scheda` (`base.py`): `SchedaPrezzo`, `SchedaScore`, `SchedaProssimi`, `SchedaPompa`, `SchedaAndamento`, `SchedaZScore`, `SchedaMeteo`, `SchedaGeopolitica`, `SchedaProva`, `SchedaOscillazione`, `SchedaCapacita`, `SchedaFormule`. Le sezioni del menù e l'ordine delle schede sono in `schede/__init__.py` (`SEZIONI`). Se una scheda va in errore, l'errore resta dentro la scheda e le altre si vedono lo stesso. |
| `esporta_score.py` | `EsportazioneScore` calcola lo score e prepara le righe, `ClienteSupabase` le scrive nella tabella `brent_score` di Supabase. |
| `cpk_levy_nn.py` | Riga di comando per Cp e Cpk dello score e la loro previsione con la rete neurale. |
| `supabase/brent_score.sql` | Crea la tabella `brent_score` e la regola di lettura pubblica. |
| `.github/workflows/esporta-score.yml` | Esegue l'esportazione ogni giorno di borsa e su richiesta. |
| `tieni_sveglia.py` | Antifreeze: apre l'app su Streamlit Cloud con un browser vero, e la risveglia se dorme. |
| `.github/workflows/antifreeze.yml` | Esegue `tieni_sveglia.py` ogni ora e su richiesta. |
| `requirements.txt` | Le librerie Python dell'app. |
| `requirements-export.txt` | Le librerie che servono solo allo script di esportazione (senza Streamlit). |
| `requirements-antifreeze.txt` | La libreria che serve solo a `tieni_sveglia.py` (Playwright). |
| `requirements-dev.txt` | Le librerie per i test automatici (quelle dell'app più pytest). |
| `tests/` | I test automatici (vedi «Test automatici»). |
| `pytest.ini` | Configurazione di pytest. |
| `.github/workflows/test.yml` | Esegue i test a ogni pull request e a ogni aggiornamento di `main`. |
| `.streamlit/config.toml` | Configurazione di Streamlit: nasconde il pulsante «Deploy» e imposta il tema di FuelMode (colori, font e colori dei grafici). |

## Dati e avvertenze

- **Fonti**: contratto future sul Brent `BZ=F` (dollari al barile) e cambio `EURUSD=X`, scaricati con [yfinance](https://github.com/ranaroussi/yfinance) per tutto lo storico disponibile e aggiornati al massimo ogni 15 minuti.
- **OVX**: CBOE Crude Oil Volatility Index (`^OVX` su Yahoo Finance), disponibile dal 2007. È la volatilità a 30 giorni attesa dalle opzioni sul petrolio WTI americano, che si muove quasi insieme al Brent. Se non si scarica, l'app continua senza.
- **Prezzi alla pompa**: prezzi medi nazionali settimanali di Euro-super 95 e gasolio in Italia, tasse incluse, in vigore il lunedì. Vengono dal Weekly Oil Bulletin della Commissione Europea, ripubblicato in un unico file Parquet da fuel-prices.eu, che lo controlla cella per cella sul file storico ufficiale. Attribuzione richiesta: «EU Weekly Oil Bulletin, European Commission; compiled by fuel-prices.eu», licenza CC BY 4.0. Il listino esce qualche giorno dopo il lunedì. Per leggere il Parquet serve `pyarrow`, che arriva con Streamlit.
- **GPR**: Geopolitical Risk Index giornaliero (`data_gpr_daily_recent.xls`) di D. Caldara e M. Iacoviello, «Measuring Geopolitical Risk», *American Economic Review*, 2022, da [matteoiacoviello.com](https://www.matteoiacoviello.com/gpr.htm). Conta la quota di articoli di 10 grandi giornali su guerre, terrorismo e tensioni internazionali; parte dal 1985 ed è aggiornato dagli autori con qualche giorno di ritardo. Gli autori chiedono di citare l'articolo e il sito, con la data di scaricamento. Per leggere il file serve la libreria `xlrd`.
- **Meteo**: temperatura media giornaliera da [Open-Meteo.com](https://open-meteo.com), licenza CC BY 4.0, aggiornata al massimo ogni 6 ore. Lo storico arriva con qualche giorno di ritardo: gli ultimi giorni vengono dalle previsioni. L'API gratuita di Open-Meteo è per uso non commerciale e ha limiti di richieste. Se la scheda Meteo mostra un avviso, l'app continua senza temperatura.
- **Salti fra contratti**: `BZ=F` è un contratto con scadenza mensile. Il passaggio da un contratto al successivo produce piccoli salti che non sono veri movimenti del mercato.
- **Previsioni**: i periodi vicini si sovrappongono, quindi i casi davvero indipendenti nella prova di previsione sono meno di quanti sembrano.
- **Uso**: i dati possono arrivare in ritardo. L'app ha scopo di analisi e non è un consiglio di investimento.
