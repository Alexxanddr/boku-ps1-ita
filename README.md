# Boku no Natsuyasumi · Patch italiana per PlayStation

Gioca all’edizione giapponese **SCPS-10088** con dialoghi, menu, diario illustrato,
scritte grafiche e sottotitoli in italiano. Le voci originali restano in giapponese.

**[Scarica la patch italiana 1.1.0 con la guida (ZIP, 44,1 MiB)](https://github.com/Alexxanddr/boku-ps1-ita/releases/download/v1.1.0/boku-ps1-ita-v1.1.0-guida.zip)**

[Installazione](#come-giocare-in-italiano) · [Schermate](#schermate-della-versione-italiana) · [Compatibilità](#dove-è-stata-provata) · [Domande frequenti](#domande-frequenti) · [Novità](CHANGELOG.md) · [Contribuisci](CONTRIBUTING.md)

<p align="center">
  <img src="docs/screenshots/italiano/titolo.png" width="320" alt="Logo di Boku no Natsuyasumi e menu italiano con Nuova partita, Continua, Ricordi d’estate e Opzioni.">
</p>

> La patch è gratuita e richiede una copia del **tuo disco originale**. Il gioco e
> il BIOS della console sono esclusi. Se hai già installato la 1.1.0, puoi continuare
> a giocare. Rispetto allo [ZIP originale](https://github.com/Alexxanddr/boku-ps1-ita/releases/download/v1.1.0/boku-ps1-ita-v1.1.0.zip)
> cambia solo il file `README.txt`.

## Come giocare in italiano

### 1. Prepara i file

- **Disco** — Ti serve un file `.bin` o `.img` del disco giapponese SCPS-10088,
  con una sola traccia `MODE2/2352` (658.959.840 byte). Se hai un BIN e un CUE,
  il BIN contiene i dati del gioco. Il CUE indica all’emulatore dove leggerli.
  Se hai il [disco fisico](#ho-solo-il-disco-fisico) o un [file CHD](#ho-un-file-chd),
  prepara prima il BIN.
- **Patch** — Estrai lo ZIP scaricato dal link in alto. Troverai la guida,
  un file `.cue` e due formati della stessa patch. Qui useremo **solo `.xdelta`**.
  Le voci **Code → Download ZIP** e **Source code** scaricano i sorgenti.
- **Programmi** — Scarica [Delta Patcher](https://github.com/marco-calautti/DeltaPatcher/releases)
  per Windows, macOS o Linux. Per giocare ti serve un emulatore PlayStation
  già configurato, per esempio [DuckStation](https://www.duckstation.org/).
  Se richiede un BIOS, usa quello estratto dalla tua console.

### 2. Applica la patch con Delta Patcher

1. Crea una cartella vuota e mettici **una copia** del BIN o IMG. Conserva
   l’originale altrove per gli aggiornamenti. Chiameremo la copia `gioco.bin`.
2. Apri Delta Patcher. In **Original file** scegli la copia. In **XDelta patch**
   scegli il file `.xdelta` estratto dallo ZIP.
3. Nelle impostazioni attiva **Backup original file** e lascia attiva
   **Checksum validation** per controllare i dati durante l’applicazione.
4. Premi **Apply patch**. Dopo la conferma, accanto alla copia troverai un
   nuovo file con `PATCHED` nel nome, per esempio `giocoPATCHED.bin`.

### 3. Prepara la cartella di gioco

Controlla che il nome del file mostri anche l’estensione finale, per esempio
`.bin` o `.img`.

<details>
<summary>Come mostrare le estensioni su Windows e macOS</summary>

- Su [Windows 11](https://support.microsoft.com/it-it/windows/experience/storage-filemanagement/common-file-name-extensions-in-windows)
  apri Esplora file e scegli **Visualizza → Mostra → Estensioni file**.
- Su [macOS](https://support.apple.com/it-it/guide/mac-help/mchlp2304/mac)
  apri **Finder → Impostazioni → Avanzate** e attiva la visualizzazione di tutte
  le estensioni.

</details>

Rinomina **solo il nuovo file con `PATCHED`** copiando per intero il nome seguente.
Se il sistema chiede di confermare il cambio da `.bin` a `.img`, accetta.

```text
Boku no Natsuyasumi (Japan) [T-It boku-ps1 v1.1.0].img
```

Metti il file appena rinominato e **il CUE estratto dallo ZIP** in una cartella
separata. Alla fine nella cartella di gioco devono esserci questi due file.

```text
Boku no Natsuyasumi (Japan) [T-It boku-ps1 v1.1.0].cue
Boku no Natsuyasumi (Japan) [T-It boku-ps1 v1.1.0].img
```

### 4. Avvia il gioco

Apri **il file `.cue`** nell’emulatore (in DuckStation scegli **Start File**).
Alla schermata del titolo premi **START**. Se leggi **Nuova partita** e
**Continua**, la patch è attiva. In **Opzioni** scegli **Voce + Testo** per
ascoltare le voci e leggere i dialoghi.

> **Vedi ancora “PRESS START BUTTON”?** È normale nella 1.1.0. La scritta
> “PREMI START” e le altre due scritte di avvio in italiano sono per ora
> nella [versione in sviluppo](CHANGELOG.md).

## Comandi e aggiornamenti

**Stick sinistro.** Dalla 1.1.0 puoi scegliere un DualShock in modalità analogica.
Inclina lo stick sinistro per camminare e tieni premuto **✕** per correre.
Quando cambia l’inquadratura, tieni lo stick inclinato per mantenere la direzione
di marcia. Riportalo al centro per orientarti rispetto alla nuova inquadratura.
Puoi continuare a usare la croce direzionale e i comandi originali.

**Se passi dalla 1.0.0 alla 1.1.0**, salva sulla Memory Card e conservane una
copia. Ripeti l’[installazione](#come-giocare-in-italiano) partendo dal disco
originale in una cartella nuova. Avvia il nuovo CUE da zero e scegli **Continua**.
Uno stato rapido dell’emulatore può ripristinare anche il codice della vecchia
versione.

## Schermate della versione italiana

| Opzioni | Sottotitoli dell’apertura | Enciclopedia degli insetti |
| --- | --- | --- |
| <img src="docs/screenshots/italiano/opzioni.png" width="320" alt="Menu delle opzioni in italiano, con le impostazioni per testo, audio e vibrazione."> | <img src="docs/screenshots/italiano/sottotitoli.png" width="320" alt="Fotogramma dell’apertura con un sottotitolo italiano nella parte bassa dello schermo."> | <img src="docs/screenshots/italiano/enciclopedia.png" width="320" alt="Pagina dell’enciclopedia con l’illustrazione di una farfalla e la descrizione in italiano."> |

## Dove è stata provata

| Emulatore | Verifiche svolte |
| --- | --- |
| DuckStation | Comandi analogici della 1.1.0 |
| PCSX-ReARMed | Comandi analogici della 1.1.0 e campioni dei sottotitoli della 1.0.0 con il core r26 |
| Beetle PSX | Avvio, testi e impaginazione durante lo sviluppo della versione italiana |

Queste prove riguardano configurazioni specifiche. La compatibilità con una
PlayStation fisica resta da verificare. Puoi [segnalare l’esito di una prova](CONTRIBUTING.md)
anche se usi un altro emulatore.

## Domande frequenti

### Ho solo il disco fisico

Usa un lettore CD e un programma di copia che supporti il formato BIN/CUE.
Seleziona la lettura del disco in un file immagine con settori da 2352 byte.
Conserva insieme BIN e CUE e [verifica lo SHA-1 del BIN](#come-riconoscere-la-versione)
prima di applicare la patch a una copia. Copiare i singoli file del CD in
una cartella non produce l’immagine richiesta.

### Ho un file CHD

Estrai una traccia BIN con [chdman, incluso in MAME](https://docs.mamedev.org/tools/chdman.html#extractcd).
Apri il terminale nella cartella del CHD e sostituisci `gioco.chd` con il nome del
tuo file. Usa una cartella in cui `gioco.cue` e `gioco.bin` siano nomi liberi.

```text
chdman extractcd -i "gioco.chd" -o "gioco.cue" -ob "gioco.bin"
```

Riparti dal [punto 2](#2-applica-la-patch-con-delta-patcher) con una copia di
`gioco.bin`. Per avviare il gioco tradotto usa sempre il CUE dello ZIP.

### Delta Patcher segnala un errore di checksum

Confronta [l’impronta del file](#come-riconoscere-la-versione) con quella del disco
originale. Verifica di aver scelto l’edizione SCPS-10088 e una copia ancora
intatta. Un’immagine ISO con settori da 2048 byte è incompatibile anche se la
rinomini. Lascia attivo il controllo del checksum.

### Non trovo il file con PATCHED

Controlla nella cartella della copia selezionata in **Original file**.
Se il backup era disattivato, Delta Patcher può avere modificato la copia
direttamente. Verificane l’impronta prima di rinominarla oppure ripeti il
procedimento con una nuova copia dell’originale.

### L’emulatore non trova il disco o mostra uno schermo nero

Controlla che l’IMG sia accanto al CUE dello ZIP e che il nome coincida con
quello del [punto 3](#3-prepara-la-cartella-di-gioco). Un suffisso come `.img.bin`
impedisce al CUE di trovare il file. Se il problema persiste, prova ad avviare
il disco originale nello stesso emulatore e verifica la configurazione del BIOS.

### Il menu è in giapponese oppure lo stick non risponde

Avvia direttamente il nuovo CUE senza caricare uno stato rapido. Controlla
la [versione dell’immagine](#come-riconoscere-la-versione). Per usare lo stick
nella 1.1.0 seleziona un controller DualShock e attiva la modalità analogica.

### A cosa serve il file PPF?

È un formato alternativo per chi usa già un programma PPF. Produce la stessa
immagine della patch XDelta. Applica **una sola patch** e tieni il PPF fuori
dalla cartella di gioco se hai già creato l’IMG tradotto.

### Hai ancora un problema o hai trovato un refuso?

[Apri una segnalazione su GitHub](https://github.com/Alexxanddr/boku-ps1-ita/issues/new/choose).
Bastano la versione, l’emulatore e una breve descrizione. Evita spoiler nel titolo
e allegati con dati del disco, BIOS o salvataggi.

## Come riconoscere la versione

Lo SHA-1 è un’impronta del contenuto di un file. Confronta il valore del BIN
o IMG con la tabella, ignorando le differenze tra lettere maiuscole e minuscole.
Usa il file grande che contiene il gioco, escludendo CUE, ZIP e patch.

| versione | SHA-1 del dump originale | SHA-1 dell'immagine patchata |
| --- | --- | --- |
| v1.1.0 | `5959bf7d9835d0a60aeb0143e2d0fc564bfea9fa` | `25a5cbe5baccd27a24b2c8ce7789c6f692fec389` |
| v1.0.0 | `5959bf7d9835d0a60aeb0143e2d0fc564bfea9fa` | `7a6e8ad333716b87e3a50d236647dfe536be044d` |

<details>
<summary>Come calcolare lo SHA-1 su Windows, macOS e Linux</summary>

Apri il terminale nella cartella del file e sostituisci `gioco.bin` con il nome
completo, mantenendo le virgolette.

**Windows (PowerShell)**

```powershell
Get-FileHash -Algorithm SHA1 -LiteralPath 'gioco.bin'
```

**macOS**

```bash
shasum -a 1 "gioco.bin"
```

**Linux**

```bash
sha1sum "gioco.bin"
```

</details>

## A chi si rivolge

La [versione stabile](https://github.com/Alexxanddr/boku-ps1-ita/releases/tag/v1.1.0)
è pensata per chi vuole giocare all’originale PS1 in italiano. Con un BIN o IMG
compatibile puoi applicare la patch tramite l’interfaccia di Delta Patcher,
senza usare il terminale. Chi vuole provare le modifiche in sviluppo può
[compilare dai sorgenti](italiano/VERIFICA.md).

## Come nasce la traduzione

L’adattamento parte dalla traduzione inglese di Jay McCarthy. Il confronto
con i testi e le voci giapponesi aiuta a chiarire il registro, le ambiguità e i
giochi di parole. Il lavoro procede per scene, conservando pause, opzioni e
diramazioni e verificando che il testo rientri nello spazio disponibile.

Per proporre una correzione, leggi [come contribuire](CONTRIBUTING.md).
Il [glossario](italiano/GLOSSARY.md) e il [registro delle verifiche](italiano/PROGRESS.md)
sono materiali di lavoro e possono contenere anticipazioni.

## Progetti collegati e crediti

- **Traduzione italiana e manutenzione** — [Alessandro Sottile](https://github.com/Alexxanddr) e [collaboratori](https://github.com/Alexxanddr/boku-ps1-ita/graphs/contributors).
- **Traduzione inglese e strumenti originali** — Jay McCarthy, autore di
  [jeapostrophe/boku-ps1](https://github.com/jeapostrophe/boku-ps1).
  Il progetto italiano deriva dal [commit `95a0634`](https://github.com/jeapostrophe/boku-ps1/commit/95a0634a4b0cf0d84adfeacbc20d9dbdc4301e46).
- La [documentazione tecnica originale](TECHNICAL.md) e le
  [note sui progetti collegati](research/related-projects.md) raccolgono
  i riferimenti e gli altri crediti.

## Licenze

Strumenti, script e patch assembly sono distribuiti con [licenza MIT](LICENSE).
L’adattamento italiano dei testi è sotto licenza [CC BY-SA 4.0](LICENSE-translation).
Se ridistribuisci le patch, includi le impronte dei file, le istruzioni,
le attribuzioni e le licenze. *Boku no Natsuyasumi* è © Sony Interactive Entertainment.
