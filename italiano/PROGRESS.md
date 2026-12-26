# Avanzamento della traduzione italiana

> Registro tecnico in ordine cronologico, con possibili anticipazioni. Per sapere
> cosa contiene lo ZIP consulta le [novità](../CHANGELOG.md). Per le prove più
> recenti vedi il [collaudo della 1.1.1](#collaudo-della-111) e la [revisione linguistica](REVISIONE.md).

## 3 dicembre 2026 · PoC del giorno 1

| ID completati | Scena |
| --- | --- |
| `E0171.0–E0171.3` | Arrivo al cancello (H02). |
| `E0112.0–E0112.5` | Conversazione in soggiorno (G01), con la scelta «Sì / No» in `E0112.1`. |
| `nikki@NIKKI_001` | Prima pagina del diario. |

- La build sul dump verificato SCPS-10088 ha accettato tutte e dieci le righe e
  impaginato la pagina del diario. Il lint ha riportato zero errori e zero
  avvisi. L'anteprima ha disegnato entrambe le scene, con le opzioni nell'ordine
  originale, senza sforamenti né caratteri mancanti. Gli ID, il loro ordine e il
  numero di pause per riga corrispondono alla base inglese.
- PPF e xdelta riapplicate al BIN originale hanno riprodotto il risultato della
  build byte per byte. Anche la PPF e l'immagine della PoC precedente hanno
  prodotto lo stesso risultato.
- SHA-1 del BIN originale `5959bf7d9835d0a60aeb0143e2d0fc564bfea9fa`.
  SHA-1 dell'immagine patchata `f800ae8de8db00423cc48ac40b3b89ba8bb4af2b`.
- Il dialogo d'arrivo è stato ricontrollato in Beetle PSX con BIOS HLE e uno
  stato salvato della PoC. La prima verifica in Beetle PSX aveva già coperto il
  diario sulla stessa immagine. Resta da provare in emulatore l'esito delle
  due risposte alla scelta in soggiorno.

## 3 dicembre 2026 · Presentazioni del giorno 1

| ID completati | Scena |
| --- | --- |
| `E0173.0`, `E0174.0–E0174.1` | Presentazione di Boku e saluto dello zio al cancello. |
| `E0175.0`, `E0176.0` | Lo zio si presenta e dà la parola alla figlia maggiore. |

- Il confronto con il giapponese ha confermato che Boku ripete la stessa
  battuta in `E0173.0` e `E0174.0`. Lo zio lo chiama «Boku», come nelle scene
  già tradotte, e dice «la sorella maggiore» prima che Moe si presenti.
- Verificati ID, ordine e pause. Il lint ha riportato zero errori e zero
  avvisi e l'anteprima mostra tutte e otto le pagine senza sforamenti.
  La build ha accettato tutte le 15 righe della PoC e la pagina del diario.
- I test mirati per documentazione, patch e font hanno dato 74 successi e
  5 salti per l'assenza di `armips`. Ruff 0.17.1 ha superato il controllo.
- PPF e xdelta, riapplicate al dump verificato, riproducono l'immagine
  byte per byte. SHA-1 dell'immagine patchata
  `e1d9286fe8e6b4fa32b72760fd647bd43286da43`.
- In PCSX-ReARMed r26 con BIOS HLE sono state viste `E0174`, `E0175` ed
  `E0176` fino al passaggio a `E0177`. Il percorso provato passa da `E0172`
  a `E0174`, quindi `E0173` è stata verificata in anteprima. Restano da
  provare le due risposte alla scelta in soggiorno (`E0112`).

## 3 dicembre 2026 · Dialoghi del giorno 1 completati

| ID completati | Scena |
| --- | --- |
| `E0177`, `E0179`, `E0180`, `E0181`, `E0182` | Presentazioni al cancello. |
| `E0183`, `E0184`, `E0185`, `E0001` | La camera di Boku, il futon e la vista dalla finestra. |
| `E0114`, `E0121`, `E0140` | Il regalo dello zio, il bucato e Shirabe in giardino. |
| `E0190`, `E0103`, `E0104`, `E0107` | La cena e il regalo sulla scrivania. |
| `E0113`, `E0122`, `E0141` | Il modellino, le bevande in frigo e la TV. |

- Completate le 70 righe rimaste. Gli ID sono tutti in ordine e le pause
  corrispondono alla base inglese. La spiegazione del nome e le battute ripetute
  di Shirabe coincidono. In `E0184.2` si sente il tuffo sul futon.
- La build ha accettato tutte le 85 righe e la prima pagina del diario. Lint
  senza errori o avvisi e 121 pagine di anteprima senza sforamenti.
- In PCSX-ReARMed r26 con BIOS HLE sono state viste `E0177` ed `E0181–E0185`.
  In una prova isolata del soggiorno, la lettura del risultato e della chiave
  vocale ha confermato che entrambe le risposte di `E0112` portano a `E0112.2`.
  Il menu è stato controllato a vista nell'anteprima. Restano da provare nel
  gioco le scene facoltative e quelle della cena.
- I test mirati per build, impaginazione, lint, font, patch e documentazione
  hanno dato 224 successi e 5 salti per l'assenza di `armips`. Ruff è passato.
- PPF e xdelta riproducono l'immagine byte per byte dal dump verificato.
  SHA-1 dell'immagine patchata `c59989bec2a9aa4e4a86f20ca36af43517e31602`.

## 5 dicembre 2026 · Dialoghi del giorno 2 completati

| ID completati | Scena |
| --- | --- |
| `E0202`, `E0220`, `E0210` | L'incarico delle campanelle, il bucato e la fornace. |
| `E0254`, `E0255`, `E0206`, `E0205` | La base segreta, il ponte caduto e l'alveare. |
| `E0212`, `E0240`, `E0204`, `E0213`, `E0241` | Il soggiorno, Shirabe, la cena e i ladri di angurie. |

- Completate 60 righe di testo, più una riga di sola voce. ID, ordine,
  opzioni e pause corrispondono alla base inglese. Il lint dei dialoghi ha
  dato zero errori e zero avvisi. L'anteprima ha disegnato 94 pagine senza
  sforamenti o caratteri mancanti.
- La build ha accettato tutte le 145 righe con testo dei primi due giorni
  e la prima pagina del diario. PPF e xdelta riproducono il risultato byte
  per byte dal dump verificato. SHA-1 dell'immagine patchata
  `9a702dfbec45202f3c8de9ea0c3156cc6f55f98f`.
- In PCSX-ReARMed con BIOS HLE, da un salvataggio generato per il giorno 2,
  sono stati controllati il menu «Sì / No» di `E0202` e la continuazione
  della scena con l'incarico delle campanelle. Le scene facoltative e
  quelle serali sono state controllate in anteprima.
- Il quiz `E0221` resta nel gruppo degli eventi condivisi.

## 5 dicembre 2026 · Dialoghi del giorno 3 completati

| ID completati | Scena |
| --- | --- |
| `E0301`, `E0302`, `E0307` | La colazione, l'incarico nel campo e la canna da pesca. |
| `E0306`, `E0391`, `E0392`, `E0384` | La raccolta del mais. |
| `E0340`, `E0305`, `E0312` | Shirabe e le formiche, la telecronaca del baseball e il soggiorno. |
| `E0303`, `E0304`, `E0313`, `E0332`, `E0341` | Le lucciole, la cena, la scelta sulla canna, il clarinetto e l'insalata di harusame. |

- Completate 76 righe di testo, incluse cinque telecronache sottotitolate,
  più due righe di sola voce. ID, ordine, opzioni e pause corrispondono alla
  base inglese. In `E0340.10` è rimasta la parola inventata «nashinko».
- Lint dei dialoghi senza errori o avvisi e 91 pagine di anteprima senza
  sforamenti. La build ha impaginato anche i cinque sottotitoli di `E0305`,
  per un totale di 221 righe con testo nei primi tre giorni, oltre alla
  prima pagina del diario. PPF e xdelta riproducono il risultato byte per
  byte dal dump verificato. SHA-1 dell'immagine patchata
  `e9fd0e4294db3febeeb78e6c4256efea8efe0315`.
- In PCSX-ReARMed con BIOS HLE, da un salvataggio generato per il giorno 3,
  sono state viste le scene di colazione `E0301` ed `E0302`. Restano da
  provare in gioco la sincronizzazione delle telecronache, i due esiti
  della scelta `E0313` e le altre scene della giornata.
- I test mirati per build, impaginazione, lint, font, patch e documentazione
  hanno dato 224 successi e 5 salti per l'assenza di `armips`. Ruff è passato.

## 5 dicembre 2026 · Giorno 4, dalla colazione al campo di angurie

| ID completati | Scena |
| --- | --- |
| `E0401`, `E0402`, `E0471` | L'invito di Shirabe e l'incontro in veranda. |
| `E0442–E0445` | Il ponte, il Jizo-sama, i fiori e la foto tra i girasoli. |
| `E0423`, `E0433`, `E0410`, `E0412` | La foto, la chiacchierata con Moe, la fornace e i consigli di pesca. |
| `E0405` | Il ladro di angurie e l'ululato. |
| `nikki@NIKKI_004`, `nikki@NIKKI_005` | La passeggiata con Shirabe e la foto della zia. |

- Completate 86 righe con testo e 9 riferimenti di sola voce. ID, ordine e
  pause corrispondono alla base inglese. Dal giapponese sono stati verificati
  l'appellativo «Onee-chan», il nome inventato del fiore e la battuta sul
  formaggio. Il ladro compare come «Ragazzo» prima di presentarsi.
- Il lint dei dialoghi ha dato zero errori e zero avvisi. L'anteprima ha
  disegnato 123 pagine senza sforamenti. La build ha accettato tutte le
  307 righe con testo e le tre pagine del diario.
- PPF e xdelta riproducono il risultato byte per byte dal dump verificato.
  SHA-1 dell'immagine patchata `a54c0f9a0455da4044af9fd52ae3a9bfb1bd2e3a`.
- In PCSX-ReARMed con BIOS HLE sono state viste `E0401` ed `E0402` da un
  salvataggio generato per il giorno 4. Il resto del giro è stato
  controllato in anteprima.

## 5 dicembre 2026 · Serata del giorno 4 e giorno 5 completati

| ID completati | Scena |
| --- | --- |
| `E0404`, `E0406`, `E0434`, `E0441`, `E0446` | La cena, il ghiaccio tritato e i saluti di Shirabe. |
| `E0502`, `E0520`, `E0510`, `E0540` | La riunione sulle lucciole, la nostalgia, l'aeroplanino e le formiche. |
| `E0551`, `E0570` | La presentazione di Guts, il patto e i coleotteri della base. |
| `E0512`, `E0504`, `E0541` | La riunione in paese, la cena e Shirabe davanti alla TV. |
| `nikki@NIKKI_006` | L'uscita notturna per le lucciole. |

- Completate 104 righe con testo e un riferimento di sola voce. Verificati
  ID, ordine e pause. Le due versioni del menu `E0404` conservano in
  anteprima le quattro opzioni di base e la quinta opzione quando prevista.
- Il lint dei dialoghi ha dato zero errori e zero avvisi. Le 147 pagine
  d'anteprima del lotto sono senza sforamenti. La build ha accettato tutte
  le 411 righe con testo e le quattro pagine del diario.
- PPF e xdelta riproducono il risultato byte per byte dal dump verificato.
  SHA-1 dell'immagine patchata `fbb1941766a6feece28b751374e1626ad97b9db4`.
- In PCSX-ReARMed con BIOS HLE è stata vista la conversazione di colazione
  `E0502` da un salvataggio generato per il giorno 5. Restano da provare
  in gioco il menu serale del giorno 4, l'incontro con Guts e l'uscita
  verso il Ruscello delle Lucciole.
- I test mirati hanno dato 224 successi e 5 salti per l'assenza di
  `armips`. Ruff è passato.

## 5 dicembre 2026 · Giorno 6 completato

- `E0605`, `E0620`, `E0606`, `E0640`, `E0614`: il risveglio,
  la lucciola, il notiziario, le formiche e la guardia alle angurie.
- `E0650–E0653`, `E0607–E0609`, `E0612`, `E0604`, `E0641`,
  `E0670`: i ragazzi della base, la collina, gli alberi, gli scarabei
  e l'acqua zuccherata. Tradotta anche la pagina `NIKKI_030`.
- Verificato `E0605` in PCSX-ReARMed con BIOS HLE, su un salvataggio
  generato per il mattino dopo le lucciole. Il notiziario di Hiroshima
  è stato impaginato in build. Resta da controllare la sincronia in gioco.
- Completate 99 righe con testo e 2 riferimenti di sola voce.
  Verificati ID, ordine, opzioni e pause. Lint dei dialoghi senza
  errori o avvisi e 124 pagine d'anteprima senza sforamenti.
- La build ha accettato 510 righe con testo. PPF e xdelta,
  riapplicate al dump verificato, riproducono l'immagine byte per byte.
  SHA-1 `14e7b16b60e7646217761b4f58c241cf67cd5c05`.

## 5 dicembre 2026 · Giorno 7, dagli aquiloni al sumo

- `E0701`, `E0720`, `E0740`, `E0710`: la colazione, il bucato,
  il dialogo con Shirabe e gli otto aquiloni in laboratorio.
- `E0733`, `E0780`, `E0786`, `E0750–E0753`, `E0761–E0763`:
  i fiori per Moe e i consigli di Guts e Fat. Tradotta `NIKKI_031`.
- Visto `E0701` in PCSX-ReARMed con BIOS HLE, con la visita alla
  collina registrata nel salvataggio. I nomi degli aquiloni coincidono
  nelle richieste e nelle conferme di consegna.
- Completate 101 righe con testo .
  Verificati ID, ordine, opzioni e pause. Lint dei dialoghi senza
  errori o avvisi e 185 pagine d'anteprima senza sforamenti.
- La build ha accettato 611 righe con testo. PPF e xdelta,
  riapplicate al dump verificato, riproducono l'immagine byte per byte.
  SHA-1 `2ad6f7a101e5db1186d74a3f68ef42f0bcc6a7af`.

## 5 dicembre 2026 · Fine del giorno 7 e giorni 8 e 9 completati

- Giorno 7 da `E0771` a `E0741` in ordine di file: consigli di
  Quattrocchi, casa dei Sorano, pozzo, foto e TV.
- Giorni 8 e 9: tutti gli eventi con testo in `day08.txt` e
  `day09.txt`, inclusi il clarinetto, i fuochi, gli esami di Moe e il
  notiziario di Nagasaki. Tradotta `NIKKI_034`.
- Verificato l'avvio del giorno 8 in PCSX-ReARMed con BIOS HLE. La scelta
  in `E0712` è stata controllata in anteprima. Le battute facoltative e
  la sincronia del notiziario restano da provare in gioco.
- Completate 83 righe con testo e un riferimento di sola voce.
  Verificati ID, ordine, opzioni e pause. Lint dei dialoghi senza
  errori o avvisi e 125 pagine d'anteprima senza sforamenti.
- La build ha accettato 694 righe con testo. PPF e xdelta,
  riapplicate al dump verificato, riproducono l'immagine byte per byte.
  SHA-1 `1a6a6d7b80a0e612ca7f6f56d95267195b51ff2f`.

## 5 dicembre 2026 · Giorni 10 e 11 completati e apertura del giorno 12

- Giorni 10 e 11: tutti gli eventi con testo in `day10.txt` e
  `day11.txt`, dalla lettera di Moe alle stelline in veranda.
  Tradotte `NIKKI_038` e `NIKKI_039`.
- `E1202`, `E1220`, `E1210` e `E1212`: l'arrivo del monaco,
  il ricordo di Onii-chan e Ken-bo. Verificato in giapponese il gioco
  di parole fra `mashin` e «macchina».
- Visto `E1101` in PCSX-ReARMed con BIOS HLE. Le scene delle
  stelline sono state controllate in anteprima.
- Completate 90 righe con testo .
  Verificati ID, ordine, opzioni e pause. Lint dei dialoghi senza
  errori o avvisi e 115 pagine d'anteprima senza sforamenti.
- La build ha accettato 784 righe con testo. PPF e xdelta,
  riapplicate al dump verificato, riproducono l'immagine byte per byte.
  SHA-1 `7a4c64393168257dad4c87496f4d1c91e6d23ef4`.

## 5 dicembre 2026 · Fine del giorno 12, giorno 13 e apertura del giorno 14

- Giorno 12 da `E1203` a `E1204` in ordine di file: la commemorazione,
  i commenti di Moe e Shirabe e il permesso di uscire.
- Giorno 13: tutti gli eventi con testo in `day13.txt`, dalla guida
  agli insetti alle nuvole. Nel giorno 14 sono stati completati
  `E1405`, `E1406` ed `E1402`, nell'ordine del file. Tradotta
  `NIKKI_017`, la pagina del tramonto sul mare.
- In PCSX-ReARMed con BIOS HLE sono state viste `E1202`, l'apertura
  di `E1203` ed `E1402`. Le scelte del giorno 13 sono state controllate
  in anteprima. La passeggiata e le scene facoltative restano da
  provare in gioco.
- I test mirati hanno dato 224 successi e 5 salti per l'assenza di
  `armips`. Ruff è passato.
- Completate 88 righe con testo e 4 riferimenti di sola voce.
  Verificati ID, ordine, opzioni e pause. Lint dei dialoghi senza
  errori o avvisi e 113 pagine d'anteprima senza sforamenti.
- La build ha accettato 872 righe con testo. PPF e xdelta,
  riapplicate al dump verificato, riproducono l'immagine byte per byte.
  SHA-1 `cc1eb14ea5a01aed3bdc608312eab96875fb22cf`.

## 5 dicembre 2026 · Lotto 11, fine del giorno 14 e giorno 15

- ID completati in ordine di file: `E1420`, `E1412`, `E1403`, `E1430`, `E1431`, `E1440`, `E1441`, `E1404`, `E1505`, `E1501`, `E1502`, `E1503`, `E1513`, `E1522`, `E1531`, `E1541`.
- Pagine del diario: `NIKKI_018`, `NIKKI_020`.
- Completate 88 righe di testo e 1 riferimento di sola voce.
  Verificati ID, ordine, opzioni e pause. Lint senza errori o avvisi.
  117 pagine d'anteprima senza sforamenti.
- La build ha impaginato 960 righe di testo senza rifiuti. PPF e xdelta
  riapplicate al dump verificato riproducono l'immagine byte per byte.
  SHA-1 `0f9dc7745f74bb3ad48089e1382b0f28d2305a8a`.
- Avvio in PCSX-ReARMed con BIOS HLE verificato fino al titolo. Resta da controllare il testo in gioco, compresa la sincronizzazione del sottotitolo E1505.0, incluso nella build.

## 5 dicembre 2026 · Lotto 12, giorni 16 e 17

- ID completati in ordine di file: `E1602`, `E1623`, `E1612`, `E1610`, `E1630`, `E1632`, `E1641`, `E1642`, `E1701`, `E1720`, `E1712`, `E1710`, `E1705`, `E1730`, `E1740`.
- Pagine del diario: `NIKKI_023`, `NIKKI_044`, `NIKKI_045`, `NIKKI_046`.
- Completate 81 righe di testo e 1 riferimento di sola voce.
  Verificati ID, ordine, opzioni e pause. Lint senza errori o avvisi.
  107 pagine d'anteprima senza sforamenti.
- La build ha impaginato 1041 righe di testo senza rifiuti. PPF e xdelta
  riapplicate al dump verificato riproducono l'immagine byte per byte.
  SHA-1 `caf57171b6f1e52376d31956257b0a13aba56eef`.
- Avvio in PCSX-ReARMed con BIOS HLE verificato fino al titolo. Resta da controllare il testo in gioco.

## 5 dicembre 2026 · Lotto 13, giorno 18 e prima parte del giorno 19

- ID completati in ordine di file: `E1821`, `E1802`, `E1820`, `E1812`, `E1803`, `E1830`, `E1831`, `E1840`, `E1841`, `E1804`, `E1905`, `E1921`, `E1901`, `E1902`, `E1920`, `E1912`.
- Pagine del diario: `NIKKI_047`, `NIKKI_022`, `NIKKI_049`.
- Completate 77 righe di testo e 2 riferimenti di sola voce.
  Verificati ID, ordine, opzioni e pause. Lint senza errori o avvisi.
  86 pagine d'anteprima senza sforamenti.
- La build ha impaginato 1118 righe di testo senza rifiuti. PPF e xdelta
  riapplicate al dump verificato riproducono l'immagine byte per byte.
  SHA-1 `2660b3b2c74a819ec5639d49aff6dd9e02e6bbe5`.
- Avvio in PCSX-ReARMed con BIOS HLE verificato fino al titolo. Resta da controllare il testo in gioco.

## 5 dicembre 2026 · Lotto 14, fine del giorno 19 e giorno 20

- ID completati in ordine di file: `E1910`, `E1903`, `E1930`, `E1931`, `E1940`, `E1941`, `E1904`, `E2006`, `E2060`, `E2002`, `E2020`, `E2012`, `E2010`, `E2031`, `E2040`, `E2041`, `E2004`, `E2061`.
- Pagine del diario: `NIKKI_051`, `NIKKI_052`, `NIKKI_050`.
- Completate 103 righe di testo e 1 riferimento di sola voce.
  Verificati ID, ordine, opzioni e pause. Lint senza errori o avvisi.
  143 pagine d'anteprima senza sforamenti.
- La build ha impaginato 1221 righe di testo senza rifiuti. PPF e xdelta
  riapplicate al dump verificato riproducono l'immagine byte per byte.
  SHA-1 `8d031ef928442f6238dc4444d85b2a394b716e8d`.
- Avvio in PCSX-ReARMed con BIOS HLE verificato fino al titolo. Resta da controllare il testo in gioco.

## 5 dicembre 2026 · Lotto 15, giorno 21 e prima parte del giorno 22

- ID completati in ordine di file: `E2160`, `E2101`, `E2120`, `E2112`, `E2105`, `E2109`, `E2113`, `E2122`, `E2130`, `E2140`, `E2141`, `E2104`, `E2106`, `E2108`, `E2221`, `E2260`, `E2202`, `E2220`, `E2212`, `E2210`.
- Pagine del diario: `NIKKI_055`, `NIKKI_057`.
- Completate 95 righe di testo e 2 riferimenti di sola voce.
  Verificati ID, ordine, opzioni e pause. Lint senza errori o avvisi.
  120 pagine d'anteprima senza sforamenti.
- La build ha impaginato 1316 righe di testo senza rifiuti. PPF e xdelta
  riapplicate al dump verificato riproducono l'immagine byte per byte.
  SHA-1 `d0c4c47fa7b11e20e11ba5027284e49aeb782317`.
- Avvio in PCSX-ReARMed con BIOS HLE verificato fino al titolo. Resta da controllare il testo in gioco.
- Test mirati: 224 passati e 5 saltati per l'assenza di `armips`. Ruff è passato.

## 5 dicembre 2026 · Lotto 16, fine del giorno 22 e giorno 23

- ID completati in ordine di file: `E2203`, `E2205`, `E2231`, `E2241`, `E2204`, `E2360`, `E2320`, `E2312`, `E2330`, `E2331`, `E2340`, `E2341`.
- Pagine del diario: `NIKKI_053`, `NIKKI_054`, `NIKKI_056`, `NIKKI_058`, `NIKKI_060`, `NIKKI_065`.
- Completate 101 righe di testo e 2 riferimenti di sola voce.
  Verificati ID, ordine, opzioni e pause. Lint senza errori o avvisi.
  127 pagine d'anteprima senza sforamenti.
- La build ha impaginato 1417 righe di testo senza rifiuti. PPF e xdelta
  riapplicate al dump verificato riproducono l'immagine byte per byte.
  SHA-1 `7aec613a95f45a2fdeb4bab1e9a5ba9a44f7206d`.
- Avvio in PCSX-ReARMed con BIOS HLE verificato fino al titolo. Resta da controllare il testo in gioco.

## 5 dicembre 2026 · Lotto 17, giorno 24 e prima parte del giorno 25

- ID completati in ordine di file: `E2460`, `E2420`, `E2412`, `E2430`, `E2432`, `E2440`, `E2441`, `E2560`, `E2502`, `E2507`, `E2520`, `E2510`, `E2514`.
- Pagine del diario: `NIKKI_059`, `NIKKI_061`, `NIKKI_063`, `NIKKI_064`.
- Completate 99 righe di testo e 3 riferimenti di sola voce.
  Verificati ID, ordine, opzioni e pause. Lint senza errori o avvisi.
  130 pagine d'anteprima senza sforamenti.
- La build ha impaginato 1516 righe di testo senza rifiuti. PPF e xdelta
  riapplicate al dump verificato riproducono l'immagine byte per byte.
  SHA-1 `c9ff71d1ae56e86535e95dccdc73cc89c1898de9`.
- Avvio in PCSX-ReARMed con BIOS HLE verificato fino al titolo. Resta da controllare il testo in gioco.

## 5 dicembre 2026 · Lotto 18, fine del giorno 25 e prima parte del giorno 26

- ID completati in ordine di file: `E2515`, `E2530`, `E2532`, `E2540`, `E2541`, `E2615`, `E2616`, `E2617`, `E2624`, `E2660`, `E2614`, `E2623`, `E2613`.
- Completate 80 righe di testo e 1 riferimento di sola voce.
  Verificati ID, ordine, opzioni e pause. Lint senza errori o avvisi.
  101 pagine d'anteprima senza sforamenti.
- La build ha impaginato 1596 righe di testo senza rifiuti. PPF e xdelta
  riapplicate al dump verificato riproducono l'immagine byte per byte.
  SHA-1 `63675bcc4181bb58a35f2db3892fd5755996b195`.
- Avvio in PCSX-ReARMed con BIOS HLE verificato fino al titolo. Resta da controllare il testo in gioco.

## 5 dicembre 2026 · Lotto 19, fine del giorno 26 e prima parte del giorno 27

- ID completati in ordine di file: `E2630`, `E2632`, `E2640`, `E2641`, `E2760`, `E2720`, `E2710`, `E2712`, `E2714`.
- Pagine del diario: `NIKKI_066`.
- Completate 82 righe di testo e 1 riferimento di sola voce.
  Verificati ID, ordine, opzioni e pause. Lint senza errori o avvisi.
  107 pagine d'anteprima senza sforamenti.
- La build ha impaginato 1678 righe di testo senza rifiuti. PPF e xdelta
  riapplicate al dump verificato riproducono l'immagine byte per byte.
  SHA-1 `6bab3a7346302607c794c89a9e43f6d6785a4a57`.
- Avvio in PCSX-ReARMed con BIOS HLE verificato fino al titolo. Resta da controllare il testo in gioco.

## 5 dicembre 2026 · Lotto 20, fine del giorno 27 e giorno 28

- ID completati in ordine di file: `E2730`, `E2732`, `E2740`, `E2741`, `E2820`, `E2812`, `E2803`, `E2830`, `E2840`, `E2850`, `E2851`, `E2852`, `E2853`, `E2805`.
- Pagine del diario: `NIKKI_067`, `NIKKI_069`.
- Completate 97 righe di testo e 1 riferimento di sola voce.
  Verificati ID, ordine, opzioni e pause. Lint senza errori o avvisi.
  124 pagine d'anteprima senza sforamenti.
- La build ha impaginato 1775 righe di testo senza rifiuti. PPF e xdelta
  riapplicate al dump verificato riproducono l'immagine byte per byte.
  SHA-1 `de0350dfe5f76ddf30077bc7e7d81d97926700b6`.
- Avvio in PCSX-ReARMed con BIOS HLE verificato fino al titolo. Resta da controllare il testo in gioco.
- Test mirati: 74 passati e 5 saltati perché richiedono armips. Ruff è passato.

## 5 dicembre 2026 · Lotto 21, giorno 29

- ID completati in ordine di file: `E2901`, `E2902`, `E2920`, `E2912`, `E2913`, `E2922`, `E2930`, `E2932`, `E2940`, `E2950`, `E2951`, `E2952`, `E2953`, `E2904`, `E2906`, `E2907`, `E2941`.
- Pagine del diario: `NIKKI_070`.
- Completate 91 righe di testo e 1 riferimento di sola voce.
  Verificati ID, ordine, opzioni e pause. Lint senza errori o avvisi.
  113 pagine d'anteprima senza sforamenti.
- La build ha impaginato 1866 righe di testo senza rifiuti. PPF e xdelta
  riapplicate al dump verificato riproducono l'immagine byte per byte.
  SHA-1 `fa2d519b33a63f290b48ca99ba478a25b9a3be23`.
- In PCSX-ReARMed con BIOS HLE, caricato il giorno 29 e verificati in italiano `E2901` ed `E2902`.

## 5 dicembre 2026 · Lotto 22, prima parte del giorno 30

- ID completati in ordine di file: `E3006`, `E3007`, `E3023`, `E3024`, `E3034`, `E3050`, `E3001`, `E3002`, `E3014`, `E3033`, `E3030`.
- Completate 79 righe di testo e 0 riferimenti di sola voce.
  Verificati ID, ordine, opzioni e pause. Lint senza errori o avvisi.
  100 pagine d'anteprima senza sforamenti.
- La build ha impaginato 1945 righe di testo senza rifiuti. PPF e xdelta
  riapplicate al dump verificato riproducono l'immagine byte per byte.
  SHA-1 `31cb7f18ec3ad619000f786476ad403ca759b2b9`.
- In PCSX-ReARMed con BIOS HLE, caricato il giorno 30 e verificato in italiano `E3001`. Le 30 scelte di `E3023` sono state controllate in anteprima.

## 5 dicembre 2026 · Lotto 23, fine del giorno 30 e giorno 31

- ID completati in ordine di file: `E3042`, `E3003`, `E3005`, `E3013`, `E3022`, `E3031`, `E3043`, `E3004`, `E3101`, `E3102`.
- Pagine del diario: `NIKKI_071`, `NIKKI_100`.
- Completate 68 righe di testo e 1 riferimento di sola voce.
  Verificati ID, ordine, opzioni e pause. Lint senza errori o avvisi.
  87 pagine d'anteprima senza sforamenti.
- La build ha impaginato 2013 righe di testo senza rifiuti. PPF e xdelta
  riapplicate al dump verificato riproducono l'immagine byte per byte.
  SHA-1 `19ee6e324b72d1a4c659af6d7fd49944f935c85c`.
- In PCSX-ReARMed con BIOS HLE, caricato il giorno 31 e verificato in italiano `E3101`. Gli eventi `E3171`–`E3180` appartengono a `shared.txt` e restano da tradurre.
- Test mirati: 74 passati e 5 saltati perché richiedono armips. Ruff è passato.

## 7 dicembre 2026 · Lotto 24, prima parte dei dialoghi condivisi

- ID completati in ordine di file: `E0022`, `E0221`, `E4029`, `E8051`,
  `E0835`, `E8014`, `E4014`, `E4041`, `E1006`, `E0003`, `E8054`,
  `E4054`, `E0004`, `E4017`, `E4019`, `E4020`, `E4022`, `E4023`,
  `E4024`, `E8056`, `E8063`, `E4026`, `E4027`, `E4033`, `E4034`,
  `E4035`, `E4036`, `E4038`, `E4039`, `E4042`.
- Completate 84 righe di testo e 15 riferimenti di sola voce. Verificati ID,
  ordine e pause. Le 30 terne di `E0221` riprendono quelle già tradotte di
  `E3023`, nello stesso ordine.
- Lint senza errori o avvisi. Anteprima di 99 pagine senza sforamenti,
  controllate a vista tutte le terne di `E0221`.
- La build ha impaginato 2097 righe di testo senza rifiuti. PPF e xdelta,
  riapplicate al dump verificato, riproducono l'immagine byte per byte.
  SHA-1 `f5dbdf2f67804e94001fbe323b60493143a1158b`.
- In PCSX-ReARMed r26 con BIOS HLE, sul giorno 2, verificati il menu
  italiano di `E0022` e l'esito di entrambe le opzioni. Gli altri eventi
  con testo sono stati verificati con l'anteprima.
- Test mirati: 74 passati e 5 saltati perché richiedono armips. Ruff è passato.

## 7 dicembre 2026 · Lotto 25, dialoghi condivisi

- ID completati in ordine di file: `E4046`, `E4047`, `E4052`, `E5047`,
  `E5048`, `E5049`, `E5050`, `E6000`, `E6002`, `E6003`, `E6004`,
  `E6005`, `E8000`, `E8001`, `E8002`, `E8003`, `E8004`, `E8005`,
  `E8006`, `E8007`, `E8009`, `E8010`, `E8011`, `E8012`, `E8013`,
  `E8015`, `E8016`, `E8017`, `E8018`, `E8019`, `E8020`, `E8021`,
  `E8022`, `E8023`, `E8024`, `E8025`.
- Completate 88 righe con testo, di cui 4 sottotitoli, e 10 riferimenti
  di sola voce. Verificati ID, ordine, opzioni e pause. Lint senza errori
  o avvisi e 93 pagine in anteprima senza sforamenti.
- La build ha impaginato 2185 righe senza rifiuti. La rilettura dal BIN ha
  confermato i quattro sottotitoli di `E4052` e l'identità del bytecode di
  `E4052` ed `E6004` con l'originale. PPF e xdelta riproducono l'immagine
  byte per byte dal dump verificato. SHA-1
  `73f29bccdc4b358fa19f09ccb3c9d4ac345b6a7f`.
- In PCSX-ReARMed r26 con BIOS HLE, verificati `E8004` e tutti i sottotitoli
  di `E4052`, selezionando ciascuno in uno stato di prova. Il menu
  `E6004.11` è stato verificato in anteprima. Le due diramazioni restano
  da provare in gioco.
- Suite Python: 1809 passati, 256 saltati. Ruff è passato.

## 7 dicembre 2026 · Lotto 26, dialoghi condivisi

- ID completati in ordine di file: `E8027`, `E8050`, `E8052`, `E8053`,
  `E8055`, `E8057`, `E8058`, `E8059`, `E8060`, `E8061`, `E8062`,
  `E8064`, `E8065`, `E8066`, `E0006`, `E0007`, `E0009`, `E4028`,
  `E0020`, `E0002`, `E0010`, `E0023`, `E8026`, `E8028`, `E8029`,
  `E0807`, `E0830`, `E0833`, `E0808`, `E0851`, `E0852`, `E0853`,
  `E4001`, `E0906`, `E0923`, `E0950`.
- Completate 85 righe con testo e 9 riferimenti di sola voce. Verificati
  ID, ordine, opzioni e pause. Lint senza errori o avvisi e 107 pagine in
  anteprima senza sforamenti.
- La build ha impaginato 2270 righe senza rifiuti. PPF e xdelta riproducono
  l'immagine byte per byte dal dump verificato. SHA-1
  `2790bf786bd6cfb9434e307cb8952769223b8199`.
- In PCSX-ReARMed r26 con BIOS HLE, sul giorno 2, verificati il menu
  italiano di `E0020` e i risultati delle due opzioni. `E0002.2`
  ed `E4028` sono stati verificati in anteprima.

## 7 dicembre 2026 · Lotto 27, dialoghi condivisi

- ID completati in ordine di file: `E0904`, `E1008`, `E1050`, `E1005`,
  `E1010`, `E1007`, `E1051`, `E1052`, `E1053`, `E1150`, `E1205`,
  `E1214`, `E1251`, `E1252`, `E1253`, `E1305`, `E1306`, `E1451`,
  `E1452`, `E1453`, `E1506`, `E4058`, `E4059`, `E4060`, `E1504`,
  `E1605`, `E1606`, `E1650`, `E1651`, `E1652`, `E1653`, `E1604`.
- Completate 94 righe con testo e 9 riferimenti di sola voce. Verificati
  ID, ordine e pause. Lint senza errori o avvisi e 129 pagine in
  anteprima senza sforamenti.
- La build ha impaginato 2364 righe senza rifiuti. PPF e xdelta riproducono
  l'immagine byte per byte dal dump verificato. SHA-1
  `19823aced5280b08dc118f3f5fa1acde79ac8a28`.
- In PCSX-ReARMed r26 con BIOS HLE, sul giorno 4, verificate in italiano
  `E1005.0`, `E1005.1` e la prima pagina di `E1005.2`. La seconda pagina
  e gli altri eventi con testo sono stati verificati in anteprima.
- Suite Python: 1809 passati, 256 saltati. Ruff è passato.

## 7 dicembre 2026 · Lotto 28, dialoghi condivisi

- ID completati in ordine di file: `E1707`, `E1761`, `E1762`, `E1763`,
  `E1706`, `E1750`, `E1751`, `E1754`, `E1805`, `E1861`, `E1850`,
  `E1909`, `E1960`, `E1961`, `E1962`, `E1970`, `E1907`, `E1908`,
  `E1951`, `E1952`, `E1953`, `E2005`, `E2003`, `E2050`, `E2107`,
  `E2161`.
- Completate 99 righe con testo, di cui 3 sottotitoli, e 10 riferimenti
  di sola voce. Verificati ID, ordine e pause. Lint senza errori o avvisi
  e 115 pagine in anteprima senza sforamenti.
- Il renderer accetta l'etichetta italiana `Donna`; il caso è coperto
  dal test di impaginazione delle etichette. Verificata dal BIN
  l'identità del bytecode di `E1861` ed `E1960` con l'originale.
- La build ha impaginato 2463 righe senza rifiuti. PPF e xdelta riproducono
  l'immagine byte per byte dal dump verificato. SHA-1
  `57e40e9e268dbc78a16bbd2af1a5841222fbf533`.
- In PCSX-ReARMed r26 con BIOS HLE, sul giorno 18, verificate le
  etichette e l'impaginazione di `E1861.0`, `E1861.4`, `E1861.28` e
  i tre sottotitoli di `E1861.30–32`.

## 7 dicembre 2026 · Lotto 29, dialoghi condivisi

- ID completati in ordine di file: `E6001`, `E2206`, `E2207`, `E2261`,
  `E6100`, `E6101`, `E6102`, `E6103`, `E6104`, `E6105`.
- Completate 108 righe con testo e 2 riferimenti di sola voce. Verificati
  ID, ordine, opzioni e pause. Le varianti `E6100–E6105` riprendono
  parola per parola le righe corrispondenti di `E6000–E6005`.
- Lint senza errori o avvisi e 133 pagine in anteprima senza sforamenti.
  La rilettura dal BIN ha confermato il bytecode originale di `E6104`
  ed `E6105`.
- La build ha impaginato 2571 righe senza rifiuti. PPF e xdelta riproducono
  l'immagine byte per byte dal dump verificato. SHA-1
  `5f12e7d13be52e127d6c5087bbd7c3f949e3d988`.
- In PCSX-ReARMed r26 con BIOS HLE, sul giorno 22, verificati il testo
  italiano di `E2207.0`, il menu `E6104.11` e l'avvio di entrambe
  le diramazioni da uno stato di prova.
- Suite Python: 1810 passati, 256 saltati. Ruff è passato.

## 8 dicembre 2026 · Lotto 30, dialoghi condivisi

- ID completati in ordine di file: `E2251`, `E2252`, `E2253`, `E2306`,
  `E2302`, `E2303`, `E2305`, `E2304`, `E2405`, `E2401`, `E2451`,
  `E2452`, `E2453`, `E2505`, `E2506`, `E2504`, `E2605`, `E2651`,
  `E2652`, `E2653`.
- Completate 88 righe con testo, di cui un sottotitolo. Verificati ID,
  ordine e pause. Lint senza errori o avvisi e 126 pagine in anteprima
  senza sforamenti.
- La build ha impaginato 2659 righe senza rifiuti. La rilettura dal BIN
  ha confermato le 12 pause originali di `E2303.7` e la presenza di
  `E2305.0`. PPF e xdelta riproducono l'immagine byte per byte dal dump
  verificato. SHA-1 `2bfadf899111104be2bec19a43aa16d7e3de522b`.
- In PCSX-ReARMed r26 con BIOS HLE, sul giorno 23, verificate in italiano
  tutte le 13 pagine di `E2303.7` ed entrambe le pagine di `E2305.0`.
- Suite Python: 1810 passati, 256 saltati. Ruff è passato.

## 8 dicembre 2026 · Lotto 31, dialoghi condivisi completati

- ID completati in ordine di file: `E4064`, `E3171`, `E3172`, `E3173`,
  `E3174`, `E3175`, `E3176`, `E3177`, `E3178`, `E3179`, `E3180`.
- Completate 43 righe con testo e 6 riferimenti di sola voce. Le 18 righe
  di `E4064` riprendono quelle corrispondenti di `E4028`.
- Verificati ID, ordine, numero di opzioni e pause di tutti i 31 file
  giornalieri e di `shared.txt` rispetto alla base inglese. Lint senza
  errori o avvisi e 65 pagine del lotto in anteprima senza sforamenti.
- Il BIN contiene tutte le 2702 righe italiane con testo. Il bytecode
  degli 11 eventi del lotto corrisponde a quello del dump originale.
  PPF e xdelta riproducono l'immagine byte per byte. SHA-1
  `f8b5adecf42eef137a8063241c3680533c49f2a9`.
- In PCSX-ReARMed r26 con BIOS HLE, dal salvataggio del giorno 31,
  verificata la progressione da `E3101` a `E3180`. Controllate a vista
  entrambe le pagine di `E3171.0`, `E3171.1` ed `E3180.0`.
- Suite Python: 1810 passati, 256 saltati. Ruff è passato.

## 8 dicembre 2026 · Lotto 32, diario illustrato completato

- Completate le 53 pagine mancanti, per 26 testi distinti. ID:
  `NIKKI_002–003`, `NIKKI_007–008`, `NIKKI_010–013`, `NIKKI_016`,
  `NIKKI_021`, `NIKKI_024–029`, `NIKKI_033`, `NIKKI_035–037`,
  `NIKKI_040–042`, `NIKKI_048`, `NIKKI_068`, `NIKKI_072–099`.
- Generati i PNG di tutte le 93 pagine e controllate a vista le 53
  nuove impaginazioni. Nessuno sforamento o glifo mancante.
- La rilettura dal BIN ha confermato tutte le pagine e le modifiche
  circoscritte al pannello del testo, con illustrazioni e riquadri
  della data preservati. La build ha accettato anche tutte le 2702
  righe di dialogo. PPF e xdelta riproducono l'immagine byte per byte
  dal dump verificato. SHA-1 `a75a9ca279198ee20dd988e2bd8ceb77169293c4`.
- In PCSX-ReARMed r26 con BIOS HLE, sfogliate e controllate a vista
  `NIKKI_002`, `NIKKI_012`, `NIKKI_072` e `NIKKI_099` da uno
  stato di prova con quattro pagine nello storico.
- Suite Python: 1810 passati, 256 saltati. Ruff è passato.

## 8 dicembre 2026 · Lotto 33, testi di sistema completati

- Completate tutte le 314 righe di `italiano/dialoghi/arrays.txt`.
  Verificati ID, ordine, glifi espliciti, segnaposto, opzioni e pause.
  La build ha inserito 281 righe di sistema. Le 33 segnalazioni del lint
  riguardano righe tradotte senza un percorso di visualizzazione nella
  versione originale (`musi@2C.0–31` ed `exe@code:80037698`). Zero errori.
- Verificati nel BIN i tre glifi numerici di `exe@80029AFC.0` e i segmenti
  Shift-JIS a slot e giorno dinamici di `title@sjis:188`. Il formato
  `{month}/{day}` di `exe@code:80037544` segue l'ordine del renderer.
  Dopo la rilocazione rimangono 142 byte nello spazio riservato agli array.
- In PCSX-ReARMed r26 con BIOS HLE, verificati il flusso di caricamento,
  la data del salvataggio, i comandi, i testi della borsa, il quaderno
  degli insetti e il relativo elenco, e la conferma del diario.
- La build ha impaginato 2983 righe senza rifiuti. PPF e xdelta riproducono
  il BIN byte per byte dal dump verificato. SHA-1
  `95b0a66041a75fb6df770e9248a2b1ba0a5231ce`.
- Suite Python: 1810 passati, 256 saltati. Ruff è passato.

## 8 dicembre 2026 · Lotto 34, prime scritte nelle immagini

- Tradotte 93 scritte grafiche nei file `ui.txt` (18), `buttons.txt` (52),
  `records.txt` (13) e `signs.txt` (10). Conservati gli ID e l'ordine
  dei file di riferimento.
- Il controllo delle texture ha ricostruito 120 immagini, incluse le
  93 pagine del diario del lotto 32. In PCSX-ReARMed r26 con BIOS HLE,
  verificati a vista `tex@T_TITLE.0–3`, `tex@T_CONFIG.heading`,
  i quattro ID `voice_*` e `btn@T_CONFIG.back`.
- La build comprende 2983 righe di dialogo e sistema. PPF e xdelta,
  riapplicate al dump verificato, riproducono il BIN byte per byte.
  SHA-1 `1af668eae762d22c19ed2078344ce697a3f4a775`.

## 8 dicembre 2026 · Lotto 35, scritte nelle immagini completate

- Tradotte le 114 scritte rimanenti nei file `books.txt` (69),
  `sumo.txt` (42) e `kite.txt` (3). Il confronto con la base conferma
  tutti i 207 nuovi ID e il loro ordine per file, più i 93 ID del diario.
  I 19 nomi delle mosse corrispondono a `musi@2C.13–31`.
- Verificate le 16 famiglie di texture nella build. Controllate le
  anteprime di tutte le 17 pagine dei libri e di `sumo@` e `kite@hud`
  con le palette dei relativi sprite. Aggiunti e verificati sette
  glifi accentati in Bean. In PCSX-ReARMed r26 con BIOS HLE, dal
  salvataggio di prova `G01`, controllati `mzkan@0` e `tzkan@0`
  aprendo i due libri con i modi 13 e 12. Il modo 6 ha mostrato tutti
  e tre gli ID `kite@hud` con entrambe le varianti orarie.
- La build ha impaginato 2983 righe senza rifiuti. Entrambe le patch
  riproducono il BIN byte per byte dal dump verificato. SHA-1
  `c1e9ac3e411637b660ebaf46f4b3a158b4b02346`.

- Suite Python: 1811 passati, 256 saltati. Ruff è passato.
  La prova del banner `sumo@move` in emulatore resta aperta. Il
  percorso `E4025` e la prova diretta nel modo 7 si sono fermati
  prima dell'incontro.

## 8 dicembre 2026 · Lotto 36, sottotitoli completati

- Tradotte 89 righe tra [clip vocali](sottotitoli/clips.txt) (46) e
  [filmati](sottotitoli/movies.txt) (43). Conservati gli ID, i tempi,
  le interruzioni di pagina dei clip e le opzioni dei filmati.
  Tutti i sottotitoli dei filmati rientrano nei 17 caratteri al secondo.
- La build italiana carica i due file dal nuovo percorso. Il confronto
  con il dump ha confermato che le 26 risorse audio e video in `/__STR/`
  coincidono byte per byte.
- In PCSX-ReARMed r26 con BIOS HLE, verificati i 43 sottotitoli
  campionando un fotogramma interno a ogni intervallo su `M27`,
  `M28`, `M60`, `M120` e `M260`. Per `XCH.41–45`, verificati
  i tempi di tutte le 31 pagine nel modo 16. Le altre 41 voci
  `XCH` hanno passato i controlli di compilazione e impaginazione.
- Lint senza errori, con le 33 segnalazioni già registrate. Ruff
  è passato. Suite Python con 1811 test passati e 256 saltati.
- PPF e xdelta riproducono il BIN byte per byte dal dump verificato.
  SHA-1 `1a1ca56a61172388e00fd80bf0a4a9395032de74`.

## 8 dicembre 2026 · Collaudo finale dei sottotitoli e del banner

- In PCSX-ReARMed r26 con BIOS HLE, sul BIN SHA-1
  `1a1ca56a61172388e00fd80bf0a4a9395032de74`, verificati tutti i 41
  clip vocali rimasti. Per `XCH.00–33` e `XCH.35–40`, raggiunto
  `E4025` il giorno 10 da `sumo-maxed-cage`. Richiamato il lettore
  XA per ID nel modo 7. Per `XCH.34`, impostati il giorno 1 e la
  coda del modo 14. Controllati l'audio, il testo nella banda e la
  chiusura del sottotitolo dopo la fine del clip. In una partita
  giocata con i comandi normali sono comparsi anche `XCH.25`,
  `XCH.27` e `XCH.30`.
- Verificato `sumo@move.0` dopo una partita completata con i comandi
  normali. Dallo stato finale, provate anche le altre 21 varianti.
  I pixel visibili corrispondono alle texture della build nei colori
  a 5 bit. In `sumo@move.20` l'intestazione è assente come previsto.
  Verificato il ritorno in `A18` senza sottotitoli a schermo.
- Catture, log e script di prova sono in `work/collaudo-italiano/`.

## 8 dicembre 2026 · Controverifica delle traduzioni

Il foglio di controllo comprende 130 segnalazioni per 128 ID distinti.
Le doppie segnalazioni riguardano `E0305.2` e `E0305.4`.

| Gruppo | ID segnalati distinti | ID modificati |
| --- | ---: | ---: |
| Dialoghi | 72 | 55 |
| Sistema | 6 | 6 |
| Diario | 14 | 5 |
| Grafiche | 19 | 6 |
| Sottotitoli | 17 | 2 |

Aggiornati anche 36 ID collegati, fra cui le quattro descrizioni
`hhon@5328` e le 27 ripetizioni `NIKKI_073–099`.
Conservati ordine delle opzioni, pause delle battute e tempi dei sottotitoli.

- Le texture giapponesi confermano i passaggi segnalati come possibili
  aggiunte in `NIKKI_038`, `061` e `066`. Per `052` e `055`
  la grafia infantile riprende `E1912.3–4`. La figura di `tzkan@7`
  conferma il riferimento di `E0710.23` e `.38`.
- Verificati i nomi di `exe@8003D2E0.0/.1/.7/.9` nel glossario
  e nella [collezione dell’Università di Kagawa](https://www.kagawa-u.ac.jp/museum/collection/digital/butterfly/).
- Le trascrizioni automatiche su estratti mirati confermano le letture di
  `M27@619`, `M27@1050` e `M28@2514`. Per il nome proprio in
  `E0305.0/.4` resta la lettura documentata nelle note di ascolto
  di `translation/days/day03.txt`. Un nuovo passaggio sui due estratti XA
  ha confermato la discordanza della trascrizione automatica.
- Build locale in `build/controcheck-it-finale/`. Lint a zero errori,
  33 avvisi per voci irraggiungibili. Anteprime di nove scene e 118
  pagine senza sforamenti. Suite Python con 1.811 test superati e
  256 saltati. Ruff e controllo del diff superati.
- In PCSX-ReARMed verificati quattro sottotitoli consecutivi di
  `M27@1050–1289` e tutte le dieci pagine di `XCH.43` sulla build
  finale. Catture in `work/controcheck-it/finale/`.

## 8 dicembre 2026 · Patch 1.0.0

Le patch PPF e xdelta, applicate al dump originale con SHA-1
`5959bf7d9835d0a60aeb0143e2d0fc564bfea9fa`, riproducono byte per byte
l'immagine revisionata con SHA-1 `7a6e8ad333716b87e3a50d236647dfe536be044d`.
Il pacchetto della release comprende entrambe le patch, il CUE, il manifesto,
le istruzioni e le licenze.

## 26 dicembre 2026 · Revisione integrale dopo la 1.1.0

Due letture concluse dei 43 file, inclusi i testi già pubblicati. Il
[registro della revisione](REVISIONE.md) riporta i conteggi per giorno,
le decisioni e gli ID corretti. Il confronto con le
[fonti per M27@2632](REVISIONE.md#m272632) ha risolto l'ultimo dubbio
di traduzione. Testo italiano e tempi di questo sottotitolo restano
invariati. Non restano ID da leggere né dubbi linguistici aperti.

- Base `1e0fcb26`. Esaminati 3.405 testi e 99 riferimenti senza testo.
  Su 557 eventi distinti, 540 hanno testo. Corrette 287 righe, di cui
  218 in 135 eventi. In `E0305.0` e `.4` prevale l'ascolto delle due
  registrazioni rispetto alla trascrizione del controllo precedente.
- Verificati ID e ordine, 967 separatori di pagina, marcatori e 92 menu.
  Tempi espliciti invariati per 43 sottotitoli video e 46 clip. Coincidono
  anche i 47 cambi di pagina calcolati dal motore per i 16 ID vocali
  sottotitolati nei dialoghi. Le 26 aree audio e video del disco sono
  identiche all'originale.
- Importazione ed estrazione ripetute separatamente, con confronto del
  dump e di `disc/script/`. Build italiana in `build/italiano-rilettura/`
  con Python 3.12 e armips locale. Lint a zero errori e 33 avvisi per
  voci irraggiungibili. Il motore accetta 2.983 righe di dialoghi e
  sistema, senza rifiuti. Ricostruite 148 immagini in 16 famiglie.
- Anteprime standard di 3.567 pagine in 535 eventi, senza sforamenti.
  Verificate a parte le 63 pagine vocali, incluse le cinque scene prive
  di un riquadro di dialogo ordinario, e i 7 menu di `arrays.txt`.
  Controllati a vista i testi modificati nei dialoghi e tutte le scelte.
- Suite Python con armips e scheda di memoria di prova del giorno 22.
  1.902 test superati e 190 saltati. I test saltati richiedono build
  inglesi, prove opzionali su altri emulatori o un salvataggio completato.
  Superati anche gli 81 test mirati, Ruff e `git diff --check`.
- PPF e xdelta locali in `build/patch-rilettura/`, con CUE, istruzioni,
  manifesto e licenze. Riapplicate separatamente al dump con SHA-1
  `5959bf7d9835d0a60aeb0143e2d0fc564bfea9fa`, entrambe hanno riprodotto
  byte per byte l'immagine con SHA-1
  `103f8dd4af4d14bd1cf5b5fc4120b8e290eb2021`.
  La release pubblicata è rimasta invariata.

### Prove in emulatore

PCSX-ReARMed via libretro con BIOS HLE, su immagine ricostruita. Prove
mirate con salvataggi, ingressi controllati e impostazione di orario,
modalità e flag in memoria. Nessuna partita continua di 31 giorni.
Catture locali in `work/rilettura/emu/`.

- `E0305.0–4`, tutte le 48 pagine. `E2303.7`, tutte le 13 pagine.
  Entrambe le pagine di `E3171.0`, `E3171.1`, `E3177.2`, `E3177.3`
  ed `E3180.0`.
- `E2210.1`, opzioni 0, 1 e 2 con prima replica rispettivamente
  `E2210.2`, `.3` e `.4`. `E6104.11`, opzioni 0 e 1 con
  `E6104.12` ed `E6104.33`. Per `E4033.2`, `E4034.2`, `E4035.2` ed
  `E4036.2` verificati il cursore e i valori restituiti 0, 1 e 99
  (annulla). In `tako@4` provate entrambe le opzioni e le due uscite.
- `NIKKI_022`, `024`, `039`, `040`, `045`, `047`, `049`, `058`,
  `060`, `067` su indice di prova. Pagine `mzkan@0–8` e `tzkan@0–7`,
  schermate dei comandi e degli oggetti, `zukan@32E8` e i 22 risultati
  grafici `sumo@move.0–21`, confrontati anche a livello di pixel.
- Tutti i 43 intervalli di `movies.txt`, con un fotogramma interno
  per ciascuno. `XCH.00–40` con verifica della comparsa e scomparsa
  dei testi. Tutte le 31 pagine di `XCH.41–45`, con confronto delle
  durate e dei cambi pagina.

## Scritte di avvio

26 dicembre 2026 · Base `1277a74`. Tradotti `tex@BOOT.presents`,
`tex@BOOT.production` e `tex@BOOT.start` in [ui.txt](diario/ui.txt).
Le tre scritte erano in inglese già sul disco giapponese. Si aggiungono
ai 3.405 testi della revisione integrale. L'inventario italiano comprende
ora 3.408 testi, di cui 303 nelle texture.

- Ricomposte le lettere sulle texture originali `T_BUMPER` e `T_TITLE`.
  Rispetto alla build precedente cambiano solo i 4.100 byte di dati
  previsti per le tre scritte, distribuiti su 23 settori. Loghi, palette,
  copyright, codice e tempi delle animazioni restano invariati.
- [Verifica dell'avvio](VERIFICA.md#scritte-di-avvio) in PCSX-ReARMed
  con BIOS HLE. Confrontati 11.400 fotogrammi per build, dall'avvio
  alle opzioni. Fuori dalle aree delle scritte i fotogrammi coincidono.
  Verificate le due dissolvenze per 182 fotogrammi ciascuna e il
  lampeggio sul titolo e durante l'attesa. Provati anche il ritorno
  al titolo con START, la seconda pressione, il cursore e le opzioni.
- Ricostruite 149 immagini in 17 famiglie. La build ha accettato tutte
  le 2.983 righe di dialoghi e sistema. Il lint ha segnalato zero errori
  e i 33 avvisi già presenti per voci irraggiungibili.
- Suite Python con armips e scheda di prova del giorno 22. Superati
  1.908 test, saltati 190 per build di riferimento assenti, prove
  opzionali in altri emulatori o mancanza di un salvataggio completato.
  Superati anche i 242 test mirati, Ruff e `git diff --check`.
- Applicate separatamente le patch locali PPF e xdelta al dump originale.
  Entrambe hanno riprodotto byte per byte l'immagine collaudata con SHA-1
  `655a2ea296b0c9f6fc49e91efd244935a983e95d`.

## Collaudo della 1.1.1

26 dicembre 2026 · [Release](https://github.com/Alexxanddr/boku-ps1-ita/releases/tag/v1.1.1)

- Compilazione pulita da `52d0426`. Le patch XDelta e PPF estratte dallo ZIP
  e applicate separatamente al disco originale riproducono byte per byte
  l’immagine con SHA-1 `655a2ea296b0c9f6fc49e91efd244935a983e95d`.
- PCSX-ReARMed via libretro, BIOS HLE. Per ciascun formato, 11.400 fotogrammi
  dall’avvio alle opzioni coincidono con il riferimento delle scritte di avvio.
  Verificati anche i comandi del DualShock in modalità analogica e la croce
  direzionale.
- Avvio da zero e caricamento dello stesso salvataggio del giorno 22 dalla
  Memory Card su 1.1.0 e sulle due immagini 1.1.1. Coincidono giorno, ora,
  mappa, posizione e fotogramma dopo il caricamento.
- Prove mirate con salvataggi e condizioni di gioco controllate. Confrontate
  241 catture con quelle della [revisione integrale](REVISIONE.md), senza
  differenze di pixel. Coperti tutti i 43 intervalli dei filmati, le 46 clip
  vocali e campioni di dialoghi, scelte, diario e interfaccia. Il collaudo
  non comprende una partita continua di 31 giorni.
- Suite Python con armips e scheda del giorno 22. Superati 1.913 test,
  saltati 190 per risorse assenti o prove opzionali. Il controllo dei testi
  conferma zero errori e i 33 avvisi noti per voci irraggiungibili.
