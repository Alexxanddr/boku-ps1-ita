# Boku no Natsuyasumi · Patch italiana

Traduzione italiana di *Boku no Natsuyasumi* per il disco giapponese PlayStation
SCPS-10088. La patch include dialoghi, testi di sistema, diario
illustrato, scritte grafiche e sottotitoli per i filmati e i clip vocali.

## Come giocare in italiano

Ti serve una copia in formato `.bin` o `.img` del tuo disco originale
giapponese **SCPS-10088**, con una traccia `MODE2/2352`. Se hai una coppia
BIN/CUE, il BIN è il file a cui applicare la patch. Per un file `.chd`, vedi
la sezione di conversione qui sotto.

1. Scarica ed estrai tutto il [pacchetto della patch italiana 1.1.0](https://github.com/Alexxanddr/boku-ps1-ita/releases/download/v1.1.0/boku-ps1-ita-v1.1.0.zip).
2. Metti **una copia** del tuo BIN o IMG nella cartella estratta e chiamala
   `Boku no Natsuyasumi (Japan) [T-It boku-ps1 v1.1.0].img`.
   Conserva il file originale in un'altra cartella. Se le estensioni sono
   nascoste, rendile visibili per evitare un doppio suffisso come `.img.bin`.
3. Scarica e apri [Delta Patcher](https://github.com/marco-calautti/DeltaPatcher/releases)
   per Windows, macOS o Linux. In **Original file** scegli la copia appena
   rinominata. In **XDelta patch** scegli il file `.xdelta` del pacchetto.
4. Nelle impostazioni di Delta Patcher lascia attiva la verifica del checksum
   e disattiva **Backup original file**, perché stai lavorando su una copia.
   Premi **Apply patch**. Il programma aggiorna la copia sul posto.
5. Apri **il file `.cue` del pacchetto** nel tuo emulatore PlayStation, per
   esempio con **Start File** in [DuckStation](https://www.duckstation.org/).
   Tieni il CUE e l'IMG patchato nella stessa cartella, con i nomi indicati.
   Se l'emulatore richiede un BIOS, configurane uno estratto dalla tua console.

Il pacchetto contiene anche una patch `.ppf` per chi ha già uno strumento PPF.
Scegli un solo formato. Entrambi producono la stessa immagine.

### Comandi con lo stick sinistro

Il supporto analogico è incluso a partire dalla patch italiana 1.1.0.

Con un DualShock in modalità analogica, muovi lo stick sinistro per camminare
nella direzione desiderata e tieni premuto **✕** per correre mentre sterzi.
Quando cambia l’inquadratura, tenere lo stick inclinato mantiene la direzione
di marcia. Riporta lo stick al centro per orientarti rispetto alla nuova
inquadratura. Il D-pad e i comandi originali restano disponibili.

Dopo aver aggiornato l’immagine, avviala da zero e riprendi dal menu **Continua**
usando la Memory Card. Gli stati rapidi di build precedenti possono ripristinare
anche il vecchio codice dei comandi.

### Se il tuo file è in formato CHD

Usa [`chdman`, incluso in MAME](https://docs.mamedev.org/tools/chdman.html#extractcd).
Sostituisci `gioco.chd` con il nome del tuo file, poi riparti dal punto 1 con
il `gioco.bin` ottenuto.

```text
chdman extractcd -i "gioco.chd" -o "gioco.cue" -ob "gioco.bin"
```

### Se la patch o il gioco non si avviano

- **Delta Patcher segnala un errore di checksum.** Controlla che l'immagine sia
  quella del disco giapponese SCPS-10088 e che la copia non sia già patchata.
  Lascia attiva la verifica del checksum.
- **L'emulatore non trova l'immagine.** Controlla che il CUE incluso nello ZIP
  sia accanto all'IMG con il nome esatto del punto 2. Se il gioco parte in
  giapponese, controlla di avere aperto il CUE della patch.

## Come riconoscere la versione

Confronta lo SHA-1 del tuo BIN o IMG originale con la prima colonna degli
hash. Dopo aver applicato la patch, confronta l’IMG con la seconda.

| versione | SHA-1 del dump originale | SHA-1 dell'immagine patchata |
| --- | --- | --- |
| v1.1.0 | `5959bf7d9835d0a60aeb0143e2d0fc564bfea9fa` | `25a5cbe5baccd27a24b2c8ce7789c6f692fec389` |
| v1.0.0 | `5959bf7d9835d0a60aeb0143e2d0fc564bfea9fa` | `7a6e8ad333716b87e3a50d236647dfe536be044d` |

## Schermate della versione italiana

| Menu del titolo | Opzioni |
| --- | --- |
| <img src="docs/screenshots/italiano/titolo.png" width="320" alt="Menu del titolo in italiano, con Nuova partita, Continua, Ricordi d’estate e Opzioni."> | <img src="docs/screenshots/italiano/opzioni.png" width="320" alt="Menu delle opzioni in italiano, con le impostazioni per testo, audio e vibrazione."> |
| **Sottotitoli dell’apertura** | **Enciclopedia degli insetti** |
| <img src="docs/screenshots/italiano/sottotitoli.png" width="320" alt="Fotogramma dell’apertura con un sottotitolo italiano nella parte bassa dello schermo."> | <img src="docs/screenshots/italiano/enciclopedia.png" width="320" alt="Pagina dell’enciclopedia con l’illustrazione di una farfalla e la descrizione in italiano."> |

## Dove è stata provata

Le build italiane sono state provate con Beetle PSX e PCSX-ReARMed. Sulla
build 1.0.0 sono stati ricontrollati campioni dei sottotitoli in PCSX-ReARMed
r26. I comandi analogici della 1.1.0 sono stati provati con DuckStation e
PCSX-ReARMed. Il [file di avanzamento](italiano/PROGRESS.md) elenca le verifiche
per lotto.

## A chi si rivolge

La patch è per chi vuole giocare all’originale PS1 con il testo in italiano.
Le voci rimangono in giapponese. L’adattamento conserva pause, opzioni e
diramazioni, con l’impaginazione adattata al testo italiano.

## Come nasce la traduzione

La versione italiana parte dalla traduzione inglese di Jay McCarthy. Il
giapponese estratto dal disco serve a sciogliere ambiguità, battute, giochi di
parole e dubbi sul registro. Si lavora per scene e si verifica ogni lotto con gli
strumenti del repository.

Per compilare dai sorgenti, segui la [guida a build e test](italiano/VERIFICA.md).
Per contribuire, parti dalle [istruzioni di lavoro](AGENTS.md). Il
[glossario](italiano/GLOSSARY.md) raccoglie le scelte terminologiche e il
[file di avanzamento](italiano/PROGRESS.md) documenta i lotti e il collaudo.

## Progetti collegati e crediti

La traduzione inglese è di Jay McCarthy. Il fork parte da
[jeapostrophe/boku-ps1](https://github.com/jeapostrophe/boku-ps1) al commit
[`95a0634a4b0cf0d84adfeacbc20d9dbdc4301e46`](https://github.com/jeapostrophe/boku-ps1/commit/95a0634a4b0cf0d84adfeacbc20d9dbdc4301e46).
La [documentazione tecnica originale](TECHNICAL.md) e le
[note sui progetti collegati](research/related-projects.md) documentano
gli strumenti ereditati, la ricerca e i relativi crediti.

## Licenze

Strumenti, script e patch assembly sono sotto licenza [MIT](LICENSE).
L'adattamento italiano dei testi è sotto licenza [CC BY-SA 4.0](LICENSE-translation).
Accompagna le patch con gli hash, le istruzioni, l'attribuzione e la licenza dei
testi. *Boku no Natsuyasumi* è © Sony Interactive Entertainment.
