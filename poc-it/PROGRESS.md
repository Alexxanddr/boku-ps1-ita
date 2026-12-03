# Avanzamento della traduzione italiana

## 3 dicembre 2026 · PoC del giorno 1

| ID completati | Scena |
| --- | --- |
| `E0171.0–E0171.3` | Arrivo al cancello (H02). |
| `E0112.0–E0112.5` | Conversazione in soggiorno (G01), con la scelta «Sì / No» in `E0112.1`. |
| `nikki@NIKKI_001` | Prima pagina del diario. |

- La build sul dump verificato SCPS-10088 ha accettato tutte e dieci le righe e
  impaginato la pagina del diario. Il lint ha riportato zero errori e zero
  avvisi. L'anteprima ha disegnato entrambe le scene, con le opzioni nell'ordine
  originale, senza sforamenti né caratteri mancanti. Gli ID, il loro ordine e il
  numero di pause per riga corrispondono alla base inglese.
- PPF e xdelta riapplicate al BIN originale hanno riprodotto il risultato della
  build byte per byte. Anche la PPF e l'immagine della PoC precedente hanno
  prodotto lo stesso risultato.
- SHA-1 del BIN originale `5959bf7d9835d0a60aeb0143e2d0fc564bfea9fa`.
  SHA-1 dell'immagine patchata `f800ae8de8db00423cc48ac40b3b89ba8bb4af2b`.
- Il dialogo d'arrivo è stato ricontrollato in Beetle PSX con BIOS HLE e uno
  stato salvato della PoC. La prima verifica in Beetle PSX aveva già coperto il
  diario sulla stessa immagine. Resta da provare in emulatore l'esito delle
  due risposte alla scelta in soggiorno.

## 3 dicembre 2026 · Presentazioni del giorno 1

| ID completati | Scena |
| --- | --- |
| `E0173.0`, `E0174.0–E0174.1` | Presentazione di Boku e saluto dello zio al cancello. |
| `E0175.0`, `E0176.0` | Lo zio si presenta e dà la parola alla figlia maggiore. |

- Il confronto con il giapponese ha confermato che Boku ripete la stessa
  battuta in `E0173.0` e `E0174.0`. Lo zio lo chiama «Boku», come nelle scene
  già tradotte, e dice «la sorella maggiore» prima che Moe si presenti.
- Verificati ID, ordine e pause. Il lint ha riportato zero errori e zero
  avvisi e l'anteprima mostra tutte e otto le pagine senza sforamenti.
  La build ha accettato tutte le 15 righe della PoC e la pagina del diario.
- I test mirati per documentazione, patch e font hanno dato 74 successi e
  5 salti per l'assenza di `armips`. Ruff 0.17.1 ha superato il controllo.
- PPF e xdelta, riapplicate al dump verificato, riproducono l'immagine
  byte per byte. SHA-1 dell'immagine patchata
  `e1d9286fe8e6b4fa32b72760fd647bd43286da43`.
- In PCSX-ReARMed r26 con BIOS HLE sono state viste `E0174`, `E0175` ed
  `E0176` fino al passaggio a `E0177`. Il percorso provato passa da `E0172`
  a `E0174`, quindi `E0173` è stata verificata in anteprima. Restano da
  provare le due risposte alla scelta in soggiorno (`E0112`).

## Prossimo lotto · Moe, Shirabe e il narratore

Riparti da `E0177` in `translation/days/day01.txt`. Prosegui con `E0179` e
`E0180`, passando per `E0178` senza testo. Consulta il giapponese per la
spiegazione del nome di Shirabe e per come scandisce il mestiere del padre.
