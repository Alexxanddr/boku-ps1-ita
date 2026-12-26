# Compilare e verificare la versione italiana

**Vuoi solo giocare?** Segui la [guida alla versione stabile](../README.md#come-giocare-in-italiano).
Qui puoi creare una nuova immagine di gioco dai sorgenti, provare le
[modifiche in sviluppo](../CHANGELOG.md) o [proporre una correzione](../CONTRIBUTING.md).

## Preparare l’ambiente

I comandi usano Bash su macOS o Linux. Parti da una copia del tuo disco
giapponese SCPS-10088. [Verifica lo SHA-1 del BIN o IMG](../README.md#come-riconoscere-la-versione)
prima di iniziare. Conserva l’originale fuori dal repository.

| Operazione | Strumenti |
| --- | --- |
| Compilare l’immagine | Git, Bash, Python 3.12 o successivo e [armips](https://github.com/Kingcom/armips) |
| Importare un CHD | Anche [chdman](https://docs.mamedev.org/tools/chdman.html#extractcd) |
| Creare le patch e riapplicare XDelta | [xdelta3](https://github.com/jmacd/xdelta), disponibile su macOS con `brew install xdelta` |
| Eseguire i test e i controlli sul codice | [uv](https://docs.astral.sh/uv/) per installare ed eseguire pytest e Ruff |

Abbiamo verificato la compilazione con `armips` al commit
[`62adab4`](https://github.com/Kingcom/armips/commit/62adab4ef30da765f5cf22a451eb08a59c54dc8b).
La [guida tecnica per macOS](../research/tooling-setup.md#reproducing-it-on-a-fresh-mac)
riporta i comandi CMake. Se l’eseguibile è fuori dal `PATH`, imposta
`BOKU_ARMIPS` sul suo percorso assoluto, per esempio
`export BOKU_ARMIPS="$HOME/Dev/dist/armips/build/armips"`.

Se hai già un clone o un fork, apri la cartella del progetto. Altrimenti,
scarica i sorgenti con Git.

```bash
git clone https://github.com/Alexxanddr/boku-ps1-ita.git
cd boku-ps1-ita
```

## Ricostruire

Esegui i comandi dalla radice del progetto nello stesso terminale. Sostituisci
il percorso con quello del tuo CUE, BIN, IMG o CHD. Se usi un CUE, lascia
l’immagine accanto al file. Adatta `BOKU_PYTHON` al nome del tuo interprete.

```bash
export BOKU_PYTHON=python3.12
bash crea-italiano.sh "/percorso/al/tuo/disco.cue"
```

Al termine apri **`build/italiano/image.cue`** nell’emulatore. Tieni accanto
il file `image.img`. Lo script verifica il disco, estrae i dati in `disc/`,
prepara i caratteri italiani in `build/vwf-it/` e ricostruisce l’immagine
con i [sottotitoli delle clip vocali](sottotitoli/clips.txt) e
[dei filmati](sottotitoli/movies.txt). Per provare un nuovo testo modifica
i sorgenti in `italiano/` e ripeti la compilazione.

Il contenuto di `master` può essere più recente della versione pubblicata.
È quindi normale ottenere uno SHA-1 diverso per l’immagine tradotta. Lo SHA-1
del disco di partenza deve sempre coincidere con quello indicato nel README.

## Controllare testo e impaginazione

```bash
"$BOKU_PYTHON" -m boku lint --cells build/vwf-it/edits.json --no-additive \
  --movies italiano/sottotitoli/movies.txt italiano/dialoghi
"$BOKU_PYTHON" tools/vwf/mockup.py italiano/dialoghi --events E0171 E0112 \
  --edits build/vwf-it/edits.json --out work/mockup-it
```

Sostituisci gli ID passati a `--events` con quelli modificati. Il lint verifica gli
ID, i caratteri, le larghezze, le pagine e il numero di opzioni. Controlla a
vista l'ordine delle opzioni, le pause e l'impaginazione nell'anteprima. La
build segnala anche le pagine del diario che non rientrano nello spazio.

## Provare il gioco in emulatore

Avvia il CUE da zero e verifica i passaggi modificati. Per una prova automatizzata
con Beetle PSX, sostituisci i due percorsi con quelli del tuo core libretro
e della cartella del tuo BIOS.

```bash
"$BOKU_PYTHON" tools/libretro/run_core.py build/italiano/image.cue \
  --core "/percorso/al/core-mednafen_psx" --system "/percorso/al/bios" \
  --work work/beetle-it --frames 5850 \
  --press-file tools/libretro/boot-to-dialogue.press --shot 5850:arrivo
```

La sequenza di tasti è calibrata sul BIOS giapponese `scph5500.bin`.
Con un BIOS HLE il momento in cui premere i tasti può cambiare.
Annota quali ID e opzioni hai effettivamente controllato.

### Scritte di avvio

I tre ID `tex@BOOT.*` in [ui.txt](diario/ui.txt) usano le lettere delle
texture `T_BUMPER` e `T_TITLE`. La [procedura di composizione](../boku/texture_boot.py)
ricava i gruppi di lettere dal disco. Per cambiare le parole può essere
necessario aggiungere nuovi gruppi. La build rifiuta quelli sconosciuti.

```bash
"$BOKU_PYTHON" -m boku textures check italiano/diario
uv run --python 3.12 pytest -q tests/test_texture_boot.py
```

Avvia la nuova immagine da zero. Controlla entrambe le diciture sotto i
loghi, incluse le dissolvenze. Lascia scorrere il titolo fino alla sequenza
di attesa e verifica che «PREMI START» resti centrato e lampeggi in entrambe
le schermate. Premi START durante l’attesa per tornare al titolo, poi ancora
per aprire il menu. Controlla le quattro voci, il cursore e le opzioni.

## Generare e riapplicare le patch

Questo passaggio serve a verificare i file distribuibili. L’immagine appena
compilata è già pronta per giocare. Il comando sostituisce la cartella
`build/italiano-patch/` indicata in `--out`.

```bash
"$BOKU_PYTHON" -m boku patch --italian --modified build/italiano/image.img \
  --out build/italiano-patch

(
  set -e
  verifica_it="$(mktemp -d build/verifica-it.XXXXXX)"
  for formato in ppf xdelta; do
    "$BOKU_PYTHON" -m boku apply-patch disc/image.img \
      build/italiano-patch/*."$formato" --out "$verifica_it/$formato.img"
    cmp build/italiano/image.img "$verifica_it/$formato.img"
  done
)
```

`disc/image.img` è l’originale verificato durante l’importazione. Puoi usare
anche il tuo BIN come primo argomento di `apply-patch`. Le due invocazioni di
`cmp` devono terminare senza stampare differenze e con codice zero.

In `build/italiano-patch/` troverai le due patch, il CUE, `PATCH.json` e
`README.txt`. Il generatore usa la versione del pacchetto Python. Se esegui
i comandi senza installare il pacchetto, nei nomi dei file vedrai `v0+unknown`.
È un’etichetta locale, indipendente dal numero della release italiana.
Per identificare una prova indica il commit e lo SHA-1 dell’immagine risultante.

Se modifichi la [guida inclusa nello ZIP](../boku/guida-italiano.txt) o il
[generatore](../boku/patchfile.py), controlla che il README generato riporti
i nomi reali e che il CUE punti all’immagine prevista da `PATCH.json`.
Per la distribuzione includi soltanto i cinque file generati, [LICENSE](../LICENSE)
e [LICENSE-translation](../LICENSE-translation). Mantieni le [attribuzioni](../README.md#progetti-collegati-e-crediti)
e lascia fuori dall’archivio immagini del disco, BIOS e dati estratti.

## Test del repository

Per la guida e il pacchetto puoi iniziare dai test mirati. I test sui link
consultano l’indice Git, quindi aggiungi prima gli eventuali nuovi documenti
con `git add` indicando ciascun percorso.

```bash
uv run --python 3.12 pytest -q tests/test_docs.py tests/test_patchfile.py tests/test_release.py tests/test_make_verbs.py
uv run --python 3.12 ruff check
git diff --check
git diff --cached --check
```

Per eseguire l’intera suite e vedere i motivi dei test saltati usa

```bash
uv run --python 3.12 pytest -q -rs
```

La suite include test upstream che richiedono risorse locali, come build
inglesi, emulatori, salvataggi o un'installazione di `armips` nel percorso
previsto dagli strumenti originali (`~/Dev/dist/armips/build/armips`).
Riporta nella proposta di modifica le configurazioni provate e gli eventuali
limiti delle verifiche. Il [registro delle prove](PROGRESS.md) raccoglie i
risultati delle revisioni italiane.
