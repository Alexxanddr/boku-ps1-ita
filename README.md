# Boku no Natsuyasumi · Patch italiana

Traduzione italiana di *Boku no Natsuyasumi* per il disco giapponese PlayStation
SCPS-10088. La versione 1.0.0 include dialoghi, testi di sistema, diario
illustrato, scritte grafiche e sottotitoli per i filmati e i clip vocali.
Le voci originali rimangono in giapponese.

## Come giocare in italiano

Ti serve una copia in formato `.bin` o `.img` del tuo disco originale
giapponese **SCPS-10088**, con una traccia `MODE2/2352`. Se hai una coppia
BIN/CUE, il BIN è il file a cui applicare la patch. Per un file `.chd`, vedi
la sezione di conversione qui sotto.

1. Scarica ed estrai tutto il [pacchetto della patch italiana 1.0.0](https://github.com/Alexxanddr/boku-ps1-ita/releases/download/v1.0.0/boku-ps1-ita-v1.0.0.zip).
2. Metti **una copia** del tuo BIN o IMG nella cartella estratta e chiamala
   `Boku no Natsuyasumi (Japan) [T-It boku-ps1 v1.0.0].img`.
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

| File | SHA-1 atteso |
| --- | --- |
| BIN o IMG originale | `5959bf7d9835d0a60aeb0143e2d0fc564bfea9fa` |
| IMG patchato con la versione 1.0.0 | `7a6e8ad333716b87e3a50d236647dfe536be044d` |

## Dove è stata provata

Le build italiane sono state provate con Beetle PSX e PCSX-ReARMed. Sulla
build 1.0.0 sono stati ricontrollati campioni dei sottotitoli in PCSX-ReARMed
r26. Il [file di avanzamento](italiano/PROGRESS.md) elenca le verifiche per lotto.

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

<details>
<summary>Schermate della traduzione inglese di riferimento</summary>

| | |
|---|---|
| <img src="docs/screenshots/title.png" width="320" alt="Schermata del titolo con il logo giapponese sul cielo estivo e il menu della patch inglese in basso."><br>Il menu del titolo. | <img src="docs/screenshots/movie.png" width="320" alt="Fotogramma dell'introduzione con rampicanti verdi in controluce e due righe di sottotitoli inglesi."><br>L'introduzione. |
| <img src="docs/screenshots/conversation.png" width="320" alt="La famiglia di Boku arriva a casa dello zio, con la prima battuta del padre nella fascia dei dialoghi."><br>Il dialogo d'arrivo. | <img src="docs/screenshots/insect-book.png" width="320" alt="Enciclopedia degli insetti aperta su una farfalla, con foto, apertura alare e descrizione in inglese."><br>L'enciclopedia degli insetti. |
| <img src="docs/screenshots/kite-book.png" width="320" alt="Enciclopedia degli aquiloni aperta alla scheda dell'aquilone quadrato, con istruzioni in inglese."><br>L'enciclopedia degli aquiloni. | <img src="docs/screenshots/diary.png" width="320" alt="Diario illustrato del primo agosto con i disegni di Boku e il testo della traduzione inglese."><br>Il diario illustrato. |

</details>
