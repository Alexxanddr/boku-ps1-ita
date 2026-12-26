# Build e verifica della patch italiana

Esegui i comandi dalla radice del clone. Servono un dump del tuo disco
giapponese SCPS-10088, Python 3.12 o successivo, `armips` e `xdelta3`. Per
partire da un CHD serve anche `chdman`. Per la suite Python usa `uv`.

La build italiana è stata verificata con `armips` al commit
`62adab4ef30da765f5cf22a451eb08a59c54dc8b`. Il
[riferimento tecnico upstream](../research/tooling-setup.md#reproducing-it-on-a-fresh-mac)
riporta i comandi CMake per compilarlo. Su macOS Homebrew installa `xdelta3`
con `brew install xdelta`.

## Ricostruire

```bash
export BOKU_PYTHON=python3.12
bash crea-italiano.sh "/percorso/al/tuo/disco.cue"
```

Se `armips` non è nel `PATH`, imposta `BOKU_ARMIPS` sul percorso assoluto
dell'eseguibile. Lo script accetta CUE, BIN, IMG e CHD. Importa e verifica il
dump, estrae i dati in `disc/`, prepara i glifi italiani in `build/vwf-it/` e
costruisce `build/italiano/image.cue` con l'immagine associata.
La build include i [sottotitoli dei clip vocali](sottotitoli/clips.txt)
e quelli [dei filmati](sottotitoli/movies.txt), disegnati in riproduzione.

## Controllare testo e impaginazione

```bash
"$BOKU_PYTHON" -m boku lint --cells build/vwf-it/edits.json --no-additive \
  --movies italiano/sottotitoli/movies.txt italiano/dialoghi
"$BOKU_PYTHON" tools/vwf/mockup.py italiano/dialoghi --events E0171 E0112 \
  --edits build/vwf-it/edits.json --out work/mockup-it
```

Sostituisci gli ID passati a `--events` con quelli del lotto. Il lint verifica gli
ID, i caratteri, le larghezze, le pagine e il numero di opzioni. Controlla a
vista l'ordine delle opzioni, le pause e l'impaginazione nell'anteprima. La
build segnala anche le pagine del diario che non rientrano nello spazio.

Per le verifiche di gioco, apri `build/italiano/image.cue` in Beetle PSX.
Per una prova automatizzata usa il runner esistente con il tuo core libretro e
la directory del tuo BIOS.

```bash
"$BOKU_PYTHON" tools/libretro/run_core.py build/italiano/image.cue \
  --core "/percorso/al/core-mednafen_psx" --system "/percorso/al/bios" \
  --work work/beetle-it --frames 5850 \
  --press-file tools/libretro/boot-to-dialogue.press --shot 5850:arrivo
```

La sequenza di tasti è calibrata sul BIOS giapponese `scph5500.bin`.
Con un BIOS HLE il momento in cui premere i tasti può cambiare.
Annota nel file di avanzamento quali scene e risposte hai effettivamente visto.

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

`disc/image.img` è il dump grezzo verificato durante l'importazione. Per la prova
sul BIN sorgente, passa direttamente il percorso del tuo BIN a `apply-patch`.
Entrambe le invocazioni di `cmp` devono terminare con codice zero. Conserva con
le patch `PATCH.json`, le istruzioni generate, l'attribuzione riportata nel
[README](../README.md) e `LICENSE-translation`.

## Test del repository

```bash
uv run --python 3.12 pytest -q
uv run --python 3.12 pytest -q tests/test_docs.py tests/test_patchfile.py tests/test_vwf_prototype.py
uv run --python 3.12 ruff check
git diff --check
```

La suite include test upstream che richiedono risorse locali, come build
inglesi, emulatori, salvataggi o un'installazione di `armips` nel percorso
previsto dagli strumenti originali (`~/Dev/dist/armips/build/armips`).
`pytest -rs` mostra il motivo dei test
saltati. Esegui anche i controlli manuali della build italiana descritti qui e registra in
[PROGRESS.md](PROGRESS.md) l'esito e le configurazioni effettivamente provate.
