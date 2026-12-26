# Contribuire alla traduzione italiana

## Segnalazioni

Controlla le [segnalazioni aperte](https://github.com/Alexxanddr/boku-ps1-ita/issues)
e le [ultime modifiche](CHANGELOG.md). Per una nuova segnalazione usa il
[modulo dedicato](https://github.com/Alexxanddr/boku-ps1-ita/issues/new/choose).

- **Testi e impaginazione** — Indica versione, giorno e schermata. Se disponibili,
  aggiungi l’ID della riga, un breve estratto e la correzione proposta.
- **Problemi tecnici** — Indica versione, sistema operativo, emulatore, formato
  del disco, passaggi per riprodurre il problema e messaggio d’errore. Per gli
  errori di applicazione è utile lo [SHA-1 dell’immagine](README.md#come-riconoscere-la-versione).

Evita anticipazioni nei titoli. Usa una sezione espandibile per i dettagli
di trama e rimuovi i dati personali dai log. Non allegare immagini del disco,
BIOS, dati estratti o salvataggi.

## Sorgenti e riferimenti

| Ambito | File |
| --- | --- |
| Dialoghi e testi di sistema | [italiano/dialoghi](italiano/dialoghi/) |
| Diario e interfaccia | [italiano/diario](italiano/diario/) |
| Sottotitoli | [Filmati](italiano/sottotitoli/movies.txt) e [clip vocali](italiano/sottotitoli/clips.txt) |
| Terminologia e revisione | [Glossario](italiano/GLOSSARY.md), [revisione linguistica](italiano/REVISIONE.md) e [collaudi](italiano/PROGRESS.md) |
| Guida nello ZIP | [Modello](boku/guida-italiano.txt) e [generatore](boku/patchfile.py) |

Per le modifiche ai testi, conserva ID, tabulazioni, marcatori, pause ` // `
e ordine delle opzioni. Verifica le altre occorrenze quando cambi un termine.
La cartella `translation/` contiene i testi del progetto inglese.

## Pull request

Lavora su un ramo del tuo fork. Come destinazione scegli **`Alexxanddr/boku-ps1-ita`,
ramo `master`**. GitHub può proporre il progetto inglese da cui deriva questo fork.

Descrivi la modifica e le prove eseguite, indicando eventuali ID e segnalazioni
collegate. Per modifiche a testi o codice segui la [guida alla compilazione e ai test](italiano/VERIFICA.md).
Per la documentazione controlla collegamenti, anteprima e, se pertinente,
il `README.txt` generato.

Limita il commit ai sorgenti interessati. Per codice e testi si applicano le
[rispettive licenze](README.md#licenze).
