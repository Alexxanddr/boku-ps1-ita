# Come contribuire alla versione italiana

Puoi aiutare anche senza conoscere Git o Python. Se un passaggio della
[guida](README.md) ti ha messo in difficoltà, indica dove ti sei fermato
e che cosa ti aspettavi di vedere.

## Segnalare un problema o proporre una correzione

1. Controlla le [domande frequenti](README.md#domande-frequenti), le
   [novità](CHANGELOG.md) e le [segnalazioni già aperte](https://github.com/Alexxanddr/boku-ps1-ita/issues).
   Se trovi lo stesso problema, aggiungi le tue informazioni alla discussione.
2. Altrimenti, accedi a GitHub e [scegli il modulo più adatto](https://github.com/Alexxanddr/boku-ps1-ita/issues/new/choose).
   Apri una segnalazione per ciascun problema. Puoi scrivere in italiano.
3. Usa un titolo breve senza anticipazioni, per esempio «1.1.0 · Il CUE non
   trova l’immagine» o «Giorno 12 · Testo fuori dal riquadro». Se un dettaglio
   della storia è indispensabile, segnalalo e racchiudilo in una sezione espandibile.

| Cosa hai notato | Informazioni utili |
| --- | --- |
| Problema tecnico | Versione della patch, sistema operativo, emulatore e versione, formato del disco, passaggi e messaggio di errore |
| Testo o impaginazione | Versione, giorno, schermata o ID se lo conosci, breve estratto e correzione proposta |
| Guida poco chiara | Pagina o file, titolo del passaggio e punto in cui ti sei fermato |

Se conosci lo [SHA-1 del BIN o IMG](README.md#come-riconoscere-la-versione), puoi
incollarlo nella segnalazione. **Lascia sul tuo computer gioco, BIOS, dati estratti,
salvataggi e stati rapidi.** Rimuovi nomi personali e percorsi privati dai messaggi
di errore prima di pubblicarli.

## Dove intervenire

I materiali di lavoro possono contenere anticipazioni.

| Obiettivo | File di partenza |
| --- | --- |
| Migliorare le istruzioni | [README del progetto](README.md), [guida nello ZIP](boku/guida-italiano.txt) e [generatore](boku/patchfile.py) |
| Correggere una battuta o un menu | [Dialoghi e testi di sistema](italiano/dialoghi/) |
| Correggere un testo grafico | [Diario e interfaccia](italiano/diario/) |
| Correggere i sottotitoli | [Filmati](italiano/sottotitoli/movies.txt) e [clip vocali](italiano/sottotitoli/clips.txt) |
| Verificare una scelta o una prova precedente | [Glossario](italiano/GLOSSARY.md) e [registro delle verifiche](italiano/PROGRESS.md) |

Per i testi, leggi le righe vicine e conserva gli identificatori, le tabulazioni,
i marcatori, le pause ` // ` e l’ordine delle opzioni. Se proponi un cambio di
terminologia, spiega il motivo e controlla le altre occorrenze. I testi di
`translation/` e i documenti tecnici in inglese appartengono al progetto di partenza.

## Inviare una modifica su GitHub

Per una piccola correzione puoi aprire il file su GitHub e scegliere l’icona
della matita. GitHub può chiederti di creare un *fork*, una copia del progetto
nel tuo account. Salva la modifica su un ramo dedicato e proponila con una
*pull request*, cioè una richiesta di integrare le tue modifiche.

Per lavorare in locale, crea prima il fork. Nei comandi seguenti sostituisci
`TUO-UTENTE` con il tuo nome utente GitHub e scegli un nome per il ramo.

```bash
git clone https://github.com/TUO-UTENTE/boku-ps1-ita.git
cd boku-ps1-ita
git switch -c correzione-guida
```

Prima di inviare la modifica, controlla il risultato.

- **Documentazione** — Rileggi l’anteprima su GitHub e prova i collegamenti.
  Se cambi la guida dello ZIP, verifica anche il `README.txt` generato.
- **Testi o codice** — Segui la [guida alla compilazione e alle prove](italiano/VERIFICA.md).
  Controlla i riquadri, le opzioni e le pause interessate. Indica quali prove
  hai eseguito e quali restano da fare.

Per esempio, per una correzione al solo README puoi usare questi comandi.

```bash
git status --short
git add README.md
git diff --cached --check
git diff --cached
git commit -m "Chiarisci come riconoscere il file CUE"
git push -u origin correzione-guida
```

Nella pagina del fork scegli **Compare & pull request**. Il progetto italiano
deriva da quello inglese, quindi controlla con attenzione la destinazione.

- **Base repository** — `Alexxanddr/boku-ps1-ita`
- **Base** — `master`
- **Compare** — il ramo appena pubblicato sul tuo fork

Descrivi il problema, la soluzione e le verifiche. Collega l’eventuale segnalazione
e usa titoli e messaggi di commit senza spoiler. Includi solo i file pertinenti.
Le [licenze del progetto](README.md#licenze) distinguono codice e testi italiani.
