# Boku no Natsuyasumi · Patch italiana

Traduzione italiana di *Boku no Natsuyasumi* per il disco giapponese PlayStation
SCPS-10088. La versione 1.0.0 include dialoghi, testi di sistema, diario
illustrato, scritte grafiche e sottotitoli per i filmati e i clip vocali.

## Come ottenere e applicare la patch

1. Scarica `boku-ps1-ita-v1.0.0.zip` dalla pagina [Release](../../releases).
2. Prepara un dump BIN o IMG del tuo disco SCPS-10088, con una traccia
   `MODE2/2352`. Se parti da un CHD, estrai prima il BIN con `chdman`.
   Verifica lo SHA-1 del dump con la tabella qui sotto.
3. Applica la patch xdelta con `xdelta3` oppure la PPF con uno strumento
   compatibile. Segui le istruzioni nel `README.txt` incluso e usa il nome
   indicato per l'immagine in uscita, così il CUE del pacchetto può aprirla.
4. Verifica lo SHA-1 dell'immagine patchata e apri il CUE nell'emulatore.

Per compilare dai sorgenti, segui la [guida a build e test](italiano/VERIFICA.md).

## Come riconoscere la versione

Confronta lo SHA-1 del tuo BIN con la colonna del dump originale. Dopo
l'applicazione confronta lo SHA-1 dell'IMG con la colonna dell'immagine patchata.
I due formati di patch producono la stessa immagine.

| versione | SHA-1 del dump originale | SHA-1 dell'immagine patchata |
|---|---|---|
| Patch italiana 1.0.0 | `5959bf7d9835d0a60aeb0143e2d0fc564bfea9fa` | `7a6e8ad333716b87e3a50d236647dfe536be044d` |
| PoC italiana | `5959bf7d9835d0a60aeb0143e2d0fc564bfea9fa` | `f800ae8de8db00423cc48ac40b3b89ba8bb4af2b` |
| Dialoghi del giorno 1 | `5959bf7d9835d0a60aeb0143e2d0fc564bfea9fa` | `c59989bec2a9aa4e4a86f20ca36af43517e31602` |

## Dove è stata provata

Le build italiane sono state provate con Beetle PSX e PCSX-ReARMed. Sulla
build 1.0.0 sono stati ricontrollati campioni dei sottotitoli in PCSX-ReARMed
r26. Il [file di avanzamento](italiano/PROGRESS.md) elenca le verifiche per lotto.

## A chi si rivolge

La patch è per chi vuole giocare all'originale PS1 con il testo in italiano.
Le voci rimangono in giapponese. L'adattamento conserva nomi come Boku e rispetta
le pause, l'ordine delle opzioni e le diramazioni del gioco.

## Come nasce la traduzione

La versione italiana parte dalla traduzione inglese di Jay McCarthy. Il
giapponese estratto dal disco serve a sciogliere ambiguità, battute, giochi di
parole e dubbi sul registro. Si lavora per scene e si verifica ogni lotto con gli
strumenti del repository.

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
