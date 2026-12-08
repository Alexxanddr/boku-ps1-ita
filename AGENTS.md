# Istruzioni per lavorare su boku-ps1-ita

## Comunicazioni senza spoiler

Negli aggiornamenti, nelle risposte e nei messaggi di commit usa giorni,
ID, conteggi ed esiti tecnici. Ometti azioni, scene, dialoghi ed eventi del
gioco.

## Riprendere un lotto

1. Quando l'utente scrive «prossimo lotto», leggi
   [PROGRESS.md](italiano/PROGRESS.md). Riparti dalla scena indicata e punta a
   80–100 righe, rispettando i confini delle scene. Se il resto del giorno
   rientra in un lotto, chiudilo nello stesso passaggio.
2. Leggi solo le righe inglesi pertinenti in `translation/days/`, il contesto
   della scena e le voci utili in [GLOSSARY.md](italiano/GLOSSARY.md). Consulta il
   giapponese in `disc/script/` per risolvere ambiguità, battute, giochi di
   parole o dubbi di registro.
3. Scrivi in italiano naturale, secondo il personaggio e la situazione. Salva i
   dialoghi in `italiano/dialoghi/` e le pagine del diario in `italiano/diario/`.
   Conserva ID, ordine delle opzioni, diramazioni e pause ` // `.
4. Esegui i controlli in [VERIFICA.md](italiano/VERIFICA.md). Prova in emulatore i
   passaggi nuovi o delicati quando possibile. Registra nel file di avanzamento
   gli ID completati, i controlli eseguiti, i dubbi aperti e la prossima scena.
5. A fine lotto verifica i file che entrano nel commit, poi fai commit e push
   su `origin` e fermati per la revisione. Usa
   `Alessandro Sottile <sottile.alessandro10@gmail.com>` come autore dei commit.

## File e riferimenti

La documentazione del fork è in italiano. `TECHNICAL.md`, `PLAN.md`,
`research/` e le guide in `translation/` documentano la base inglese.
Consulta quei riferimenti quando serve capire un formato, il contesto di una
scena o il funzionamento di uno strumento.

Tieni dump, BIOS, dati estratti e immagini generate in percorsi esclusi da Git.
In Git entrano i sorgenti, i testi adattati, la documentazione e i test.
Gli artefatti per chi gioca sono le patch per il disco originale con i relativi
hash, le istruzioni e le attribuzioni.
