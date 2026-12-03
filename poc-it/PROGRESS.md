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

## Prossimo lotto · Arrivo del giorno 1

Apri `translation/days/day01.txt` a partire da `E0173`. Traduci nell'ordine
`E0173`, `E0174`, `E0175` ed `E0176`. Tra `E0174` ed `E0175` c'è
`E0172`, un primo piano senza testo. Confronta la presentazione ripetuta di
`E0173` ed `E0174`. Per le forme di appellativo in `E0174–E0176`, consulta
il giapponese se serve. Dopo il lotto, riparti da `E0177`.
