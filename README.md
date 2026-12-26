# Boku no Natsuyasumi · Traduzione italiana per PS1

**[Scarica la patch 1.1.1](https://github.com/Alexxanddr/boku-ps1-ita/releases/download/v1.1.1/boku-ps1-ita-v1.1.1.zip)** (ZIP, 44,1 MiB) · [Novità](CHANGELOG.md) · [Segnalazioni](https://github.com/Alexxanddr/boku-ps1-ita/issues) · [Contributi](CONTRIBUTING.md)

Traduzione italiana **fan-made e non ufficiale** dell’edizione giapponese per
PlayStation. L’intero progetto italiano è stato realizzato con **GPT-6.3 Astra**.

La patch traduce dialoghi, menu, diario illustrato e scritte grafiche. Filmati
e clip vocali sono sottotitolati in italiano. Le voci restano in giapponese.

<p align="center">
  <img src="docs/screenshots/italiano/titolo.png" width="320" alt="Logo di Boku no Natsuyasumi e menu italiano con Nuova partita, Continua, Ricordi d’estate e Opzioni.">
</p>

## Come giocare in italiano

Serve un’immagine del disco originale **SCPS-10088** in formato BIN o IMG,
con una traccia `MODE2/2352` (658.959.840 byte). Per il formato CHD vedi
[conversione e verifica](#come-riconoscere-la-versione). Gioco e BIOS sono esclusi.

1. Estrai lo ZIP. In [Delta Patcher](https://github.com/marco-calautti/DeltaPatcher/releases)
   seleziona una copia del BIN o IMG originale in **Original file** e il file
   `.xdelta` in **XDelta patch**.
2. Attiva **Backup original file** e **Checksum validation**, poi premi **Apply patch**.
3. Rinomina il file con `PATCHED` nel nome come l’IMG qui sotto. Mettilo
   accanto al CUE dello ZIP e apri il **CUE** nell’emulatore.

```text
Boku no Natsuyasumi (Japan) [T-It boku-ps1 v1.1.1].img
Boku no Natsuyasumi (Japan) [T-It boku-ps1 v1.1.1].cue
```

Il file `.ppf` è un’alternativa a XDelta. I due formati producono la stessa
immagine. Se hai usato XDelta, tieni il PPF fuori dalla cartella di gioco.

### Aggiornamento dalla 1.0.0 o 1.1.0

Riparti dal disco originale. Avvia il nuovo CUE e carica il salvataggio dalla
Memory Card con **Continua**. Uno stato rapido dell’emulatore può ripristinare
codice e testi della versione precedente. Nella 1.1.1 al titolo compare **PREMI START**.

### Comandi e opzioni

Con il DualShock in modalità analogica, usa lo stick sinistro per camminare
e tieni premuto **✕** per correre. Ai cambi di inquadratura mantieni lo stick
inclinato per proseguire nella stessa direzione o riportalo al centro per
orientarti di nuovo. La croce direzionale resta disponibile.

Per ascoltare le voci e leggere i dialoghi scegli **Opzioni → Voce + Testo**.

## Schermate della versione italiana

| Opzioni (1.1.0) | Sottotitoli (1.1.0) | Enciclopedia degli insetti (1.1.0) |
| --- | --- | --- |
| <img src="docs/screenshots/italiano/opzioni.png" width="320" alt="Menu delle opzioni in italiano, con le impostazioni per testo, audio e vibrazione."> | <img src="docs/screenshots/italiano/sottotitoli.png" width="320" alt="Fotogramma dell’apertura con un sottotitolo italiano nella parte bassa dello schermo."> | <img src="docs/screenshots/italiano/enciclopedia.png" width="320" alt="Pagina dell’enciclopedia con l’illustrazione di una farfalla e la descrizione in italiano."> |

## Come riconoscere la versione

Confronta lo SHA-1 del BIN o IMG con la tabella. Se Delta Patcher segnala
un errore di checksum, verifica prima l’immagine originale. Se il CUE non
trova il disco, controlla il nome completo dell’IMG, estensione compresa.

| versione | SHA-1 del dump originale | SHA-1 dell'immagine patchata |
| --- | --- | --- |
| v1.1.1 | `5959bf7d9835d0a60aeb0143e2d0fc564bfea9fa` | `655a2ea296b0c9f6fc49e91efd244935a983e95d` |
| v1.1.0 | `5959bf7d9835d0a60aeb0143e2d0fc564bfea9fa` | `25a5cbe5baccd27a24b2c8ce7789c6f692fec389` |
| v1.0.0 | `5959bf7d9835d0a60aeb0143e2d0fc564bfea9fa` | `7a6e8ad333716b87e3a50d236647dfe536be044d` |

<details>
<summary>Conversione da CHD e comandi per lo SHA-1</summary>

Estrai il BIN con [chdman](https://docs.mamedev.org/tools/chdman.html#extractcd).
Per l’avvio usa il CUE della patch.

```sh
chdman extractcd -i "gioco.chd" -o "gioco.cue" -ob "gioco.bin"
```

- **Windows (PowerShell)** — `Get-FileHash -Algorithm SHA1 -LiteralPath 'gioco.bin'`
- **macOS** — `shasum -a 1 "gioco.bin"`
- **Linux** — `sha1sum "gioco.bin"`

</details>

## Dove è stata provata

La 1.1.1 è stata verificata in PCSX-ReARMed. Le prove precedenti includono
DuckStation per i comandi analogici e Beetle PSX per testi e impaginazione.
La compatibilità con una PlayStation fisica resta da verificare.

## A chi si rivolge

Chi ha il disco originale può applicare la [patch pronta all’uso](https://github.com/Alexxanddr/boku-ps1-ita/releases/latest).
Per lavorare sui testi o sugli strumenti consulta la [guida ai contributi](CONTRIBUTING.md)
e le [istruzioni di compilazione](italiano/VERIFICA.md).

## Come nasce la traduzione

La versione italiana parte dalla traduzione inglese di Jay McCarthy. Il confronto
con i testi e le voci giapponesi ha guidato le scelte di registro, la resa dei
giochi di parole e la revisione dei dialoghi. Il [glossario](italiano/GLOSSARY.md)
e il [registro delle verifiche](italiano/PROGRESS.md) possono contenere anticipazioni.

## Progetti collegati e crediti

- Adattamento italiano a cura di [Alessandro Sottile](https://github.com/Alexxanddr).
- Traduzione inglese e strumenti originali di Jay McCarthy.
  Il fork deriva da [jeapostrophe/boku-ps1, commit `95a0634`](https://github.com/jeapostrophe/boku-ps1/commit/95a0634a4b0cf0d84adfeacbc20d9dbdc4301e46).
- [Documentazione tecnica originale](TECHNICAL.md) e [progetti collegati](research/related-projects.md).

## Licenze

Strumenti, script e codice assembly sotto [licenza MIT](LICENSE).
Testi italiani sotto [licenza CC BY-SA 4.0](LICENSE-translation).
In caso di ridistribuzione conserva istruzioni, hash, attribuzioni e licenze.

*Boku no Natsuyasumi* © Sony Interactive Entertainment.
