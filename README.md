# Boku no Natsuyasumi · Patch italiana

Prototipo italiano per il disco giapponese di *Boku no Natsuyasumi* su PlayStation
(SCPS-10088). Comprende le 85 righe di dialogo del giorno 1, inclusa la scelta
«Sì / No», e la prima pagina del diario, `NIKKI_001`. Gli eventi condivisi
tra più giorni sono in lavorazione.

## Come ottenere e applicare la patch

Parti da un dump del tuo disco SCPS-10088. Per compilare la PoC usa la
[guida a build e test](poc-it/VERIFICA.md), che descrive anche come generare la
PPF e la xdelta e verificarle sul dump. Le patch e gli hash vengono scritti in
`build/italiano-patch/`.

Se hai già una patch, applicala al BIN originale a settori da 2352 byte. Per un
dump in formato CHD, estrai prima il BIN con `chdman`. Controlla l'hash del
risultato, poi apri nell'emulatore un CUE che punti all'immagine patchata.

## Come riconoscere la versione

Confronta lo SHA-1 del tuo BIN con la colonna del dump originale. Dopo
l'applicazione confronta lo SHA-1 dell'IMG con la colonna dell'immagine patchata.
I due formati di patch producono la stessa immagine.

| versione | SHA-1 del dump originale | SHA-1 dell'immagine patchata |
|---|---|---|
| PoC italiana | `5959bf7d9835d0a60aeb0143e2d0fc564bfea9fa` | `f800ae8de8db00423cc48ac40b3b89ba8bb4af2b` |
| Dialoghi del giorno 1 | `5959bf7d9835d0a60aeb0143e2d0fc564bfea9fa` | `c59989bec2a9aa4e4a86f20ca36af43517e31602` |

## Dove è stata provata

Il dialogo d'arrivo e la prima pagina del diario sono stati verificati con
Beetle PSX. Le presentazioni e la scena del futon sono state provate con
PCSX-ReARMed. Le verifiche per scena sono nel
[file di avanzamento](poc-it/PROGRESS.md).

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
[glossario](poc-it/GLOSSARY.md) raccoglie le scelte terminologiche e il
[file di avanzamento](poc-it/PROGRESS.md) indica il prossimo lotto.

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
