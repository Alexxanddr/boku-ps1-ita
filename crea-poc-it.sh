#!/usr/bin/env bash
set -euo pipefail

if [[ $# != 1 ]]; then
    printf 'Uso: bash crea-poc-it.sh /percorso/al/disco.cue (oppure .bin, .img, .chd)\n' >&2
    exit 2
fi

dump="$1"
[[ "$dump" = /* ]] || dump="$PWD/$dump"
cd -- "$(dirname -- "$0")"

python="${BOKU_PYTHON:-python3}"
if ! "$python" -c 'import sys; sys.exit(sys.version_info < (3, 12))'; then
    printf 'Serve Python 3.12 o successivo. Imposta BOKU_PYTHON sul percorso del programma.\n' >&2
    exit 2
fi
armips="$(command -v "${BOKU_ARMIPS:-armips}" || true)"
if [[ ! -x "$armips" ]]; then
    printf 'Serve armips. Aggiungilo al PATH o imposta BOKU_ARMIPS sul suo percorso assoluto.\n' >&2
    exit 2
fi

"$python" -m boku import "$dump"
"$python" -m boku extract
"$python" tools/vwf/build_prototype.py --edits-only --out build/vwf-it --italian --armips "$armips" \
    --clip-subs poc-it/sottotitoli/clips.txt --movie-cues poc-it/sottotitoli/movies.txt
"$python" -m boku build --vwf build/vwf-it/edits.json --translation poc-it/dialoghi \
    --textures poc-it/diario --name italiano-demo --out build/italiano-demo
printf '\nApri nell’emulatore: %s/build/italiano-demo/image.cue\n' "$PWD"
