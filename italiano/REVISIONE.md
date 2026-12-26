# Revisione contestuale italiana

Rispetto alla base `1e0fcb26b4c1c6c6b4868f745245f8ce2ba16432`, sono cambiate
**287 righe in 40 file**, di cui 218 in 135 scene. Le due letture coprono
**3.405 su 3.405 righe di testo** e tutti i 43 file. Su 557 eventi distinti,
540 hanno testo italiano e 17 hanno esclusivamente riferimenti vocali privi
di testo. Le 99 righe senza testo sono state controllate nell'inventario.
Le 16 righe di dialogo che aggiungono un sottotitolo a una voce originale
sono comprese nelle 3.405.

I conteggi si riferiscono alla revisione conclusa con `1277a74`. Il
[collaudo delle scritte di avvio](PROGRESS.md#scritte-di-avvio) documenta
i tre ID aggiunti in seguito per tradurre le scritte già in inglese sul
disco giapponese.

## Criteri e copertura

Per ogni file della tabella, entrambe le letture comprendono **tutti gli ID**
dal primo all'ultimo, nell'ordine del file italiano collegato, inclusi rami,
ripetizioni e varianti. Il confronto con l'inglese segue gli ID, anche per
`diary.txt`, che ha un ordine diverso. Per i filmati la chiave è il codice
del filmato seguito da `@` e dal fotogramma iniziale.

Una riga corrisponde a un ID, anche se comprende più pagine o più opzioni.
Il conteggio registra una sola volta ogni ID che differisce dalla base,
anche se rielaborato più volte. Gli eventi sono raggruppati per file di
appartenenza. Una diramazione dello stesso evento non aggiunge una scena.
I testi condivisi restano separati dai giorni in cui possono comparire.

Per ogni modifica è indicato il motivo principale.

- **I** — italiano, sintassi, concordanze, espressioni idiomatiche e ritmo.
- **S** — significato, soggetto, referente, negazione, aggiunte e omissioni.
- **C** — coerenza di termini, appellativi e riferimenti tra testi o varianti.
- **V** — voce del personaggio, età, tono e registro.

| File | Testi | Solo voce senza testo | Scene con testo | Correzioni | I | S | C | V |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| [day01.txt](dialoghi/day01.txt) | 85 | 1 | 25 | 10 | 1 | 4 | 3 | 2 |
| [day02.txt](dialoghi/day02.txt) | 60 | 1 | 12 | 5 | 2 | 2 | 0 | 1 |
| [day03.txt](dialoghi/day03.txt) | 76 | 2 | 15 | 8 | 4 | 3 | 1 | 0 |
| [day04.txt](dialoghi/day04.txt) | 116 | 9 | 17 | 5 | 2 | 1 | 0 | 2 |
| [day05.txt](dialoghi/day05.txt) | 74 | 1 | 9 | 8 | 4 | 3 | 1 | 0 |
| [day06.txt](dialoghi/day06.txt) | 99 | 2 | 16 | 4 | 3 | 1 | 0 | 0 |
| [day07.txt](dialoghi/day07.txt) | 132 | 0 | 21 | 15 | 10 | 5 | 0 | 0 |
| [day08.txt](dialoghi/day08.txt) | 27 | 0 | 9 | 2 | 2 | 0 | 0 | 0 |
| [day09.txt](dialoghi/day09.txt) | 25 | 1 | 8 | 2 | 0 | 0 | 0 | 2 |
| [day10.txt](dialoghi/day10.txt) | 24 | 0 | 7 | 3 | 3 | 0 | 0 | 0 |
| [day11.txt](dialoghi/day11.txt) | 48 | 0 | 13 | 1 | 0 | 1 | 0 | 0 |
| [day12.txt](dialoghi/day12.txt) | 37 | 4 | 10 | 5 | 2 | 0 | 0 | 3 |
| [day13.txt](dialoghi/day13.txt) | 37 | 0 | 7 | 6 | 3 | 3 | 0 | 0 |
| [day14.txt](dialoghi/day14.txt) | 86 | 0 | 11 | 5 | 2 | 0 | 1 | 2 |
| [day15.txt](dialoghi/day15.txt) | 34 | 1 | 8 | 4 | 3 | 1 | 0 | 0 |
| [day16.txt](dialoghi/day16.txt) | 44 | 1 | 8 | 0 | 0 | 0 | 0 | 0 |
| [day17.txt](dialoghi/day17.txt) | 37 | 0 | 7 | 3 | 1 | 0 | 2 | 0 |
| [day18.txt](dialoghi/day18.txt) | 56 | 0 | 10 | 1 | 0 | 0 | 1 | 0 |
| [day19.txt](dialoghi/day19.txt) | 62 | 2 | 12 | 3 | 2 | 0 | 0 | 1 |
| [day20.txt](dialoghi/day20.txt) | 62 | 1 | 11 | 5 | 1 | 3 | 0 | 1 |
| [day21.txt](dialoghi/day21.txt) | 72 | 1 | 14 | 6 | 1 | 2 | 1 | 2 |
| [day22.txt](dialoghi/day22.txt) | 71 | 2 | 11 | 3 | 0 | 1 | 1 | 1 |
| [day23.txt](dialoghi/day23.txt) | 53 | 1 | 7 | 3 | 1 | 0 | 1 | 1 |
| [day24.txt](dialoghi/day24.txt) | 62 | 3 | 7 | 10 | 0 | 0 | 9 | 1 |
| [day25.txt](dialoghi/day25.txt) | 90 | 1 | 11 | 5 | 4 | 0 | 0 | 1 |
| [day26.txt](dialoghi/day26.txt) | 75 | 1 | 12 | 6 | 1 | 4 | 0 | 1 |
| [day27.txt](dialoghi/day27.txt) | 73 | 1 | 9 | 6 | 3 | 0 | 1 | 2 |
| [day28.txt](dialoghi/day28.txt) | 58 | 0 | 10 | 3 | 2 | 0 | 1 | 0 |
| [day29.txt](dialoghi/day29.txt) | 91 | 1 | 17 | 4 | 2 | 0 | 1 | 1 |
| [day30.txt](dialoghi/day30.txt) | 135 | 0 | 19 | 7 | 5 | 0 | 0 | 2 |
| [day31.txt](dialoghi/day31.txt) | 12 | 1 | 2 | 1 | 1 | 0 | 0 | 0 |
| [shared.txt](dialoghi/shared.txt) | 689 | 61 | 185 | 69 | 39 | 5 | 19 | 6 |
| [arrays.txt](dialoghi/arrays.txt) | 314 | 0 | 0 | 28 | 15 | 7 | 4 | 2 |
| [diary.txt](diario/diary.txt) | 93 | 0 | 0 | 10 | 4 | 1 | 1 | 4 |
| [books.txt](diario/books.txt) | 69 | 0 | 0 | 8 | 4 | 3 | 1 | 0 |
| [buttons.txt](diario/buttons.txt) | 52 | 0 | 0 | 1 | 0 | 0 | 1 | 0 |
| [kite.txt](diario/kite.txt) | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| [records.txt](diario/records.txt) | 13 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| [signs.txt](diario/signs.txt) | 10 | 0 | 0 | 3 | 0 | 3 | 0 | 0 |
| [sumo.txt](diario/sumo.txt) | 42 | 0 | 0 | 4 | 3 | 1 | 0 | 0 |
| [ui.txt](diario/ui.txt) | 18 | 0 | 0 | 1 | 1 | 0 | 0 | 0 |
| [clips.txt](sottotitoli/clips.txt) | 46 | 0 | 0 | 3 | 1 | 2 | 0 | 0 |
| [movies.txt](sottotitoli/movies.txt) | 43 | 0 | 0 | 11 | 7 | 4 | 0 | 0 |
| **Totale** | 3405 | 99 | 540 | 287 | 139 | 60 | 50 | 38 |

Nei file giornalieri ci sono 149 modifiche, in `shared.txt` 69,
in `arrays.txt` 28, nelle otto fonti grafiche 27 e nei due file dei
sottotitoli 14. Le 33 stringhe irraggiungibili segnalate dal lint sono
state lette. Nessuna è cambiata.

<details>
<summary>Inventario dei 3.504 ID esaminati nei due passaggi</summary>

Gli intervalli comprendono entrambi gli estremi e si riferiscono soltanto
al suffisso numerico. Per esempio, `E0171.0–3` indica le quattro righe
da `E0171.0` a `E0171.3`. L'elenco segue l'ordine del file italiano.

**dialoghi/day01.txt** · 86 ID

`E0171.0–3`, `E0173.0`, `E0174.0–1`, `E0175.0`, `E0176.0`, `E0177.0–2`, `E0179.0–1`,
`E0180.0`, `E0181.0`, `E0182.0`, `E0183.0`, `E0184.0–3`, `E0185.0`, `E0112.0–5`,
`E0114.0–9`, `E0121.0–7`, `E0140.0–11`, `E0001.0`, `E0190.0`, `E0103.0–2`, `E0104.0–5`,
`E0107.0–2`, `E0113.0–7`, `E0122.0`, `E0141.0–3`

**dialoghi/day02.txt** · 61 ID

`E0202.0–8`, `E0220.0–9`, `E0210.0–7`, `E0254.0`, `E0255.0–1`, `E0206.0–1`, `E0205.0–2`,
`E0212.0–1`, `E0240.0–6`, `E0204.0–4`, `E0213.0–7`, `E0241.0–3`

**dialoghi/day03.txt** · 78 ID

`E0301.0–6`, `E0302.0–7`, `E0307.0`, `E0306.0–5`, `E0391.0–1`, `E0392.0–1`, `E0384.0–1`,
`E0340.0–11`, `E0305.0–4`, `E0312.0–1`, `E0303.0–8`, `E0304.0–1`, `E0313.0–3`, `E0332.0–7`,
`E0341.0–7`

**dialoghi/day04.txt** · 125 ID

`E0401.0–6`, `E0402.0–13`, `E0471.0–5`, `E0442.0–15`, `E0443.0–8`, `E0444.0–10`,
`E0445.0–16`, `E0423.0`, `E0433.0–1`, `E0410.0–1`, `E0412.0–1`, `E0405.0–7`, `E0404.0–8`,
`E0406.0–14`, `E0434.0–1`, `E0441.0–2`, `E0446.0`

**dialoghi/day05.txt** · 75 ID

`E0502.0–7`, `E0520.0–11`, `E0510.0–5`, `E0540.0–3`, `E0551.0–25`, `E0570.0`, `E0512.0–2`,
`E0504.0–6`, `E0541.0–7`

**dialoghi/day06.txt** · 101 ID

`E0605.0–4`, `E0620.0–14`, `E0606.0`, `E0640.0–9`, `E0614.0–1`, `E0650.0–18`, `E0651.0–10`,
`E0652.0–10`, `E0653.0–3`, `E0607.0–2`, `E0608.0`, `E0609.0`, `E0612.0–2`, `E0604.0–8`,
`E0641.0–3`, `E0670.0–1`

**dialoghi/day07.txt** · 132 ID

`E0701.0–8`, `E0720.0–5`, `E0740.0–3`, `E0710.0–38`, `E0733.0–5`, `E0780.0–3`, `E0786.0–6`,
`E0750.0–1`, `E0751.0–2`, `E0752.0–3`, `E0753.0–4`, `E0761.0–2`, `E0762.0–3`, `E0763.0–4`,
`E0771.0–2`, `E0772.0–3`, `E0773.0–4`, `E0712.0–5`, `E0705.0–5`, `E0704.0–3`, `E0741.0–2`

**dialoghi/day08.txt** · 27 ID

`E0811.0–1`, `E0821.0`, `E0814.0–1`, `E0820.0–1`, `E0812.0–1`, `E0831.0`, `E0832.0–9`,
`E0840.0–4`, `E0841.0–1`

**dialoghi/day09.txt** · 26 ID

`E0920.0–2`, `E0910.0`, `E0912.0–1`, `E0905.0–1`, `E0930.0–6`, `E0931.0–2`, `E0940.0–4`,
`E0941.0–2`

**dialoghi/day10.txt** · 24 ID

`E1021.0`, `E1020.0–2`, `E1012.0–3`, `E1013.0–5`, `E1031.0–1`, `E1040.0–2`, `E1041.0–4`

**dialoghi/day11.txt** · 48 ID

`E1121.0`, `E1130.0–3`, `E1172.0`, `E1101.0–6`, `E1102.0–4`, `E1120.0–3`, `E1112.0–2`,
`E1131.0–5`, `E1140.0–3`, `E1141.0–1`, `E1104.0–7`, `E1105.0–1`, `E1171.0`

**dialoghi/day12.txt** · 41 ID

`E1202.0–2`, `E1220.0–6`, `E1210.0–2`, `E1212.0–4`, `E1203.0–11`, `E1230.0–1`, `E1232.0–1`,
`E1240.0–2`, `E1241.0–2`, `E1204.0`

**dialoghi/day13.txt** · 37 ID

`E1302.0–5`, `E1320.0–5`, `E1312.0–3`, `E1331.0–1`, `E1340.0–2`, `E1341.0–1`, `E1304.0–13`

**dialoghi/day14.txt** · 86 ID

`E1405.0–8`, `E1406.0–14`, `E1402.0–7`, `E1420.0–5`, `E1412.0–1`, `E1403.0–5`, `E1430.0–3`,
`E1431.0–5`, `E1440.0–3`, `E1441.0–8`, `E1404.0–16`

**dialoghi/day15.txt** · 35 ID

`E1505.0`, `E1501.0–5`, `E1502.0–7`, `E1503.0–10`, `E1513.0–1`, `E1522.0`, `E1531.0–1`,
`E1541.0–3`

**dialoghi/day16.txt** · 45 ID

`E1602.0–4`, `E1623.0–1`, `E1612.0–6`, `E1610.0–3`, `E1630.0–5`, `E1632.0–15`, `E1641.0–1`,
`E1642.0–2`

**dialoghi/day17.txt** · 37 ID

`E1701.0–11`, `E1720.0–5`, `E1712.0–1`, `E1710.0–4`, `E1705.0–4`, `E1730.0–3`, `E1740.0–2`

**dialoghi/day18.txt** · 56 ID

`E1821.0–11`, `E1802.0–6`, `E1820.0–11`, `E1812.0–1`, `E1803.0–4`, `E1830.0–6`, `E1831.0–1`,
`E1840.0–3`, `E1841.0–2`, `E1804.0–1`

**dialoghi/day19.txt** · 64 ID

`E1905.0–1`, `E1921.0`, `E1901.0–5`, `E1902.0–1`, `E1920.0–5`, `E1912.0–5`, `E1910.0–3`,
`E1903.0–3`, `E1930.0–7`, `E1931.0–1`, `E1940.0–7`, `E1941.0–2`, `E1904.0–11`

**dialoghi/day20.txt** · 63 ID

`E2006.0–13`, `E2060.0–6`, `E2002.0`, `E2020.0–1`, `E2012.0–7`, `E2010.0–1`, `E2031.0–3`,
`E2040.0–4`, `E2041.0–2`, `E2004.0–14`, `E2061.0–1`

**dialoghi/day21.txt** · 73 ID

`E2160.0–1`, `E2101.0–8`, `E2120.0–3`, `E2112.0–1`, `E2105.0–10`, `E2109.0–3`, `E2113.0–3`,
`E2122.0–3`, `E2130.0–2`, `E2140.0–4`, `E2141.0–2`, `E2104.0–7`, `E2106.0–9`, `E2108.0–3`

**dialoghi/day22.txt** · 73 ID

`E2221.0–1`, `E2260.0–1`, `E2202.0–7`, `E2220.0–1`, `E2212.0–2`, `E2210.0–6`, `E2203.0–21`,
`E2205.0–5`, `E2231.0–6`, `E2241.0–1`, `E2204.0–11`

**dialoghi/day23.txt** · 54 ID

`E2360.0–7`, `E2320.0–1`, `E2312.0–3`, `E2330.0–19`, `E2331.0–10`, `E2340.0–4`, `E2341.0–3`

**dialoghi/day24.txt** · 65 ID

`E2460.0–5`, `E2420.0–1`, `E2412.0–3`, `E2430.0–21`, `E2432.0–23`, `E2440.0–2`, `E2441.0–3`

**dialoghi/day25.txt** · 91 ID

`E2560.0–7`, `E2502.0–3`, `E2507.0–7`, `E2520.0–2`, `E2510.0–1`, `E2514.0–11`, `E2515.0–5`,
`E2530.0–21`, `E2532.0–16`, `E2540.0–6`, `E2541.0–1`

**dialoghi/day26.txt** · 76 ID

`E2615.0–3`, `E2616.0–2`, `E2617.0–3`, `E2624.0–1`, `E2660.0–5`, `E2614.0–4`, `E2623.0–1`,
`E2613.0`, `E2630.0–23`, `E2632.0–15`, `E2640.0–3`, `E2641.0–4`

**dialoghi/day27.txt** · 74 ID

`E2760.0–19`, `E2720.0–2`, `E2710.0–6`, `E2712.0–1`, `E2714.0–1`, `E2730.0–19`,
`E2732.0–13`, `E2740.0–1`, `E2741.0–3`

**dialoghi/day28.txt** · 58 ID

`E2820.0–4`, `E2812.0–1`, `E2803.0–6`, `E2830.0–6`, `E2840.0–4`, `E2850.0–4`, `E2851.0–4`,
`E2852.0–1`, `E2853.0–1`, `E2805.0–17`

**dialoghi/day29.txt** · 92 ID

`E2901.0–9`, `E2902.0–16`, `E2920.0–4`, `E2912.0–1`, `E2913.0–5`, `E2922.0`, `E2930.0–5`,
`E2932.0–2`, `E2940.0–9`, `E2950.0–6`, `E2951.0–3`, `E2952.0–2`, `E2953.0–1`, `E2904.0–2`,
`E2906.0–2`, `E2907.0–3`, `E2941.0–5`

**dialoghi/day30.txt** · 135 ID

`E3006.0`, `E3007.0`, `E3023.0–33`, `E3024.0–9`, `E3034.0–2`, `E3050.0–1`, `E3001.0–12`,
`E3002.0–2`, `E3014.0–6`, `E3033.0–1`, `E3030.0–2`, `E3042.0–15`, `E3003.0–1`, `E3005.0–10`,
`E3013.0`, `E3022.0`, `E3031.0–8`, `E3043.0–1`, `E3004.0–13`

**dialoghi/day31.txt** · 13 ID

`E3101.0–8`, `E3102.0–3`

**dialoghi/shared.txt** · 750 ID

`E0022.0`, `E0221.0–31`, `E4029.0–4`, `E8051.0`, `E0835.0–1`, `E8014.0`, `E4014.0`,
`E4041.0–1`, `E1006.0–3`, `E0003.0–2`, `E8054.0`, `E4054.0`, `E0004.0`, `E4017.0`,
`E4019.0`, `E4020.0`, `E4022.0–4`, `E4023.0–4`, `E4024.0–4`, `E8056.0`, `E8063.0`,
`E4026.0`, `E4027.0`, `E4033.0–3`, `E4034.0–3`, `E4035.0–3`, `E4036.0–3`, `E4038.0`,
`E4039.0`, `E4042.0–3`, `E4046.0`, `E4047.0`, `E4052.0–7`, `E5047.0`, `E5048.0`, `E5049.0`,
`E5050.0`, `E6000.0–11`, `E6002.0–1`, `E6003.0`, `E6004.0–40`, `E6005.0–3`, `E8000.0`,
`E8001.0`, `E8002.0`, `E8003.0`, `E8004.0`, `E8005.0`, `E8006.0`, `E8007.0`, `E8009.0`,
`E8010.0`, `E8011.0`, `E8012.0`, `E8013.0`, `E8015.0`, `E8016.0`, `E8017.0`, `E8018.0`,
`E8019.0`, `E8020.0`, `E8021.0`, `E8022.0`, `E8023.0`, `E8024.0`, `E8025.0`, `E8027.0–1`,
`E8050.0`, `E8052.0`, `E8053.0`, `E8055.0–1`, `E8057.0`, `E8058.0`, `E8059.0`, `E8060.0`,
`E8061.0`, `E8062.0`, `E8064.0`, `E8065.0`, `E8066.0`, `E0006.0–1`, `E0007.0–1`,
`E0009.0–1`, `E4028.0–17`, `E0020.0–1`, `E0002.0–3`, `E0010.0–1`, `E0023.0–1`, `E8026.0–1`,
`E8028.0–1`, `E8029.0–1`, `E0807.0–5`, `E0830.0–9`, `E0833.0`, `E0808.0`, `E0851.0–2`,
`E0852.0`, `E0853.0`, `E4001.0`, `E0906.0–1`, `E0923.0–9`, `E0950.0–1`, `E0904.0–11`,
`E1008.0–1`, `E1050.0–2`, `E1005.0–3`, `E1010.0–2`, `E1007.0`, `E1051.0`, `E1052.0–5`,
`E1053.0`, `E1150.0–1`, `E1205.0–2`, `E1214.0–1`, `E1251.0–1`, `E1252.0–1`, `E1253.0`,
`E1305.0`, `E1306.0–1`, `E1451.0–1`, `E1452.0–3`, `E1453.0–2`, `E1506.0`, `E4058.0–2`,
`E4059.0–2`, `E4060.0–2`, `E1504.0–16`, `E1605.0–2`, `E1606.0–3`, `E1650.0–4`, `E1651.0`,
`E1652.0`, `E1653.0`, `E1604.0–3`, `E1707.0`, `E1761.0–1`, `E1762.0`, `E1763.0`,
`E1706.0–4`, `E1750.0`, `E1751.0`, `E1754.0–11`, `E1805.0–1`, `E1861.0–34`, `E1850.0–1`,
`E1909.0`, `E1960.0–11`, `E1961.0`, `E1962.0–6`, `E1970.0–4`, `E1907.0`, `E1908.0–1`,
`E1951.0`, `E1952.0`, `E1953.0`, `E2005.0–2`, `E2003.0–6`, `E2050.0–1`, `E2107.0`,
`E2161.0`, `E6001.0–19`, `E2206.0–7`, `E2207.0–1`, `E2261.0`, `E6100.0–10`, `E6101.0–19`,
`E6102.0–1`, `E6103.0`, `E6104.0–40`, `E6105.0–3`, `E2251.0`, `E2252.0–3`, `E2253.0`,
`E2306.0–10`, `E2302.0–3`, `E2303.0–11`, `E2305.0–1`, `E2304.0–3`, `E2405.0`, `E2401.0–18`,
`E2451.0`, `E2452.0`, `E2453.0`, `E2505.0–3`, `E2506.0`, `E2504.0–14`, `E2605.0`,
`E2651.0–2`, `E2652.0`, `E2653.0`, `E4064.0–17`, `E3171.0–1`, `E3172.0`, `E3173.0`,
`E3174.0–6`, `E3175.0`, `E3176.0–2`, `E3177.0–5`, `E3178.0`, `E3179.0–7`, `E3180.0`

**dialoghi/arrays.txt** · 314 ID

`exe@80029920.0`, `exe@80029AFC.0`, `exe@80029B20.0–21`, `exe@80036750.0–3`,
`exe@8003D2E0.0–56`, `exe@8003D2E0.23@exchange`, `exe@8003D2E0.24@exchange`,
`exe@8003D2E0.26@exchange`, `exe@8003D2E0.27@exchange`, `exe@8003D2E0.28@exchange`,
`exe@8003D2E0.30@exchange`, `exe@8003D5F0.0–31`, `exe@8003D9BC.0–4`, `exe@8003DA00.0–5`,
`exe@8003DA4C.0–2`, `exe@80046158`, `exe@80046178`, `exe@800461BC`, `exe@800461CC.0–7`,
`exe@80046214.0–14`, `exe@800462C8.0`, `exe@800462E4.0`, `exe@80046314.0`, `exe@80046334.0`,
`exe@80046364.0`, `exe@8004636C.0`, `exe@8004637C.0`, `exe@80046384.0`, `exe@80046390.0`,
`exe@80046398.0–12`, `exe@80046614.0–18`, `hhon@5328.0–60`, `hhon@6874`, `musi@2C.0–31`,
`musi@348.0`, `musi@358.0–2`, `musi@4`, `tako@4`, `tako@440.0`, `title@7A78.0`,
`zukan@32E8`, `exe@code:80037544`, `exe@code:80037698`, `exe@code:800377F8`,
`title@code:8007BB60`, `title@code:8007C8EC`, `title@code:80080484`, `title@sjis:188`

**diario/diary.txt** · 93 ID

`nikki@NIKKI_001`, `nikki@NIKKI_004–006`, `nikki@NIKKI_030–031`, `nikki@NIKKI_034`,
`nikki@NIKKI_038–039`, `nikki@NIKKI_017–018`, `nikki@NIKKI_020`, `nikki@NIKKI_023`,
`nikki@NIKKI_044–047`, `nikki@NIKKI_022`, `nikki@NIKKI_049`, `nikki@NIKKI_051–052`,
`nikki@NIKKI_050`, `nikki@NIKKI_055`, `nikki@NIKKI_057`, `nikki@NIKKI_053–054`,
`nikki@NIKKI_056`, `nikki@NIKKI_058`, `nikki@NIKKI_060`, `nikki@NIKKI_065`,
`nikki@NIKKI_059`, `nikki@NIKKI_061`, `nikki@NIKKI_063–064`, `nikki@NIKKI_066–067`,
`nikki@NIKKI_069–071`, `nikki@NIKKI_100`, `nikki@NIKKI_002–003`, `nikki@NIKKI_007–008`,
`nikki@NIKKI_010–013`, `nikki@NIKKI_016`, `nikki@NIKKI_021`, `nikki@NIKKI_024–029`,
`nikki@NIKKI_033`, `nikki@NIKKI_035–037`, `nikki@NIKKI_040–042`, `nikki@NIKKI_048`,
`nikki@NIKKI_068`, `nikki@NIKKI_072–099`

**diario/books.txt** · 69 ID

`mzkan@0.name`, `mzkan@0.family`, `mzkan@0.size`, `mzkan@0.food`, `mzkan@0.body`,
`mzkan@1.name`, `mzkan@1.family`, `mzkan@1.size`, `mzkan@1.food`, `mzkan@1.body`,
`mzkan@2.name`, `mzkan@2.family`, `mzkan@2.size`, `mzkan@2.food`, `mzkan@2.body`,
`mzkan@3.name`, `mzkan@3.family`, `mzkan@3.size`, `mzkan@3.food`, `mzkan@3.body`,
`mzkan@4.name`, `mzkan@4.family`, `mzkan@4.size`, `mzkan@4.food`, `mzkan@4.body`,
`mzkan@5.name`, `mzkan@5.family`, `mzkan@5.size`, `mzkan@5.food`, `mzkan@5.body`,
`mzkan@6.name`, `mzkan@6.family`, `mzkan@6.size`, `mzkan@6.food`, `mzkan@6.body`,
`mzkan@7.name`, `mzkan@7.family`, `mzkan@7.size`, `mzkan@7.food`, `mzkan@7.body`,
`mzkan@8.name`, `mzkan@8.family`, `mzkan@8.size`, `mzkan@8.food`, `mzkan@8.body`,
`tzkan@0.name`, `tzkan@0.level`, `tzkan@0.body`, `tzkan@1.name`, `tzkan@1.level`,
`tzkan@1.body`, `tzkan@2.name`, `tzkan@2.level`, `tzkan@2.body`, `tzkan@3.name`,
`tzkan@3.level`, `tzkan@3.body`, `tzkan@4.name`, `tzkan@4.level`, `tzkan@4.body`,
`tzkan@5.name`, `tzkan@5.level`, `tzkan@5.body`, `tzkan@6.name`, `tzkan@6.level`,
`tzkan@6.body`, `tzkan@7.name`, `tzkan@7.level`, `tzkan@7.body`

**diario/buttons.txt** · 52 ID

`btn@T_CONFIG.back`, `btn@M_S01001.back`, `btn@T_MEMORY.back`, `btn@NIKKI_W.back`,
`btn@M_S01100.back`, `btn@TK_WAL.back`, `btn@TZICON.back`, `btn@PK_WAL.back`,
`btn@MZ00.back`, `btn@SAMP.back`, `btn@MZKAN.back`, `btn@FS_WAL.back`,
`btn@NIKKI_W.good_night`, `btn@SUB.belongings`, `btn@SUB.kite`, `btn@SUB.tackle`,
`btn@SUB.cage`, `btn@SUB.empty_handed`, `btn@SUB.net`, `btn@SUB.back`,
`btn@PK_WAL.belongings`, `btn@PK_WAL.prev_page`, `btn@PK_WAL.next_page`, `btn@TK_WAL.kite`,
`btn@TZICON.make_this_kite`, `btn@M_S01100.release`, `btn@M_S01100.swap`,
`btn@M_S01100.cage`, `btn@M_S01100.rank`, `btn@M_S01100.me`, `btn@M_S01100.gong`,
`btn@M_S01100.place`, `btn@M_S01100.trade_plate`, `btn@M_S01100.close`, `btn@MZ02.cage`,
`btn@MZ02.release`, `btn@MZ02.magnifier`, `btn@MZ02.medicine`, `btn@MZ02.syringe`,
`btn@MZ02.collecting_box`, `btn@MZ02.remove_specimen`, `btn@MZ02.prev_page`,
`btn@MZ02.next_page`, `btn@SAMP.species_list`, `btn@SAMP.medicine`, `btn@SAMP.syringe`,
`btn@PK_ITM.title`, `btn@PK_ITM.footer`, `btn@FS_WAL.tackle`, `btn@MITIM.take_out`,
`btn@MITIM.back`, `btn@MITIM.rare`

**diario/kite.txt** · 3 ID

`kite@hud.direction`, `kite@hud.speed`, `kite@hud.altitude`

**diario/records.txt** · 13 ID

`rec@FS_WAL.fish`, `rec@FS_WAL.size`, `rec@FS_WAL.average`, `rec@FS_WAL.largest`,
`rec@FS_WAL.bait`, `rec@FS_WAL.bait_float`, `rec@FS_WAL.tenkara_small`,
`rec@FS_WAL.tenkara_large`, `rec@M_S01100.caught`, `rec@M_S01100.won`, `rec@M_S01100.lost`,
`rec@M_S01100.value`, `rec@M_S01100.value_unit`

**diario/signs.txt** · 10 ID

`tex@M_C15.0–1`, `tex@M_I14000.note`, `tex@M_I14000.signature`, `tex@M_I18.0`,
`tex@M_S01000.0`, `tex@M_I23000.danger`, `tex@M_I23000.houses`, `tex@M_I23000.shoot`,
`tex@M_I23000.association`

**diario/sumo.txt** · 42 ID

`sumo@plate.stamina`, `sumo@rank.weak`, `sumo@rank.strong`, `sumo@rank.king`,
`sumo@move.heading`, `sumo@move.0–21`, `sumo@move.gloss-0–4`, `sumo@move.gloss-6`,
`sumo@move.gloss-8–12`, `sumo@move.gloss-14–17`

**diario/ui.txt** · 18 ID

`tex@T_TITLE.0–3`, `tex@T_CONFIG.heading`, `tex@T_CONFIG.voice_text`,
`tex@T_CONFIG.voice_text_note`, `tex@T_CONFIG.voice_only`, `tex@T_CONFIG.voice_only_note`,
`tex@T_CONFIG.stereo`, `tex@T_CONFIG.mono`, `tex@T_CONFIG.action`, `tex@T_CONFIG.cancel`,
`tex@T_CONFIG.run`, `tex@T_CONFIG.sub_screen`, `tex@T_MEMORY.heading`, `tex@OTI.production`,
`tex@OTI.company`

**sottotitoli/clips.txt** · 46 ID

`XCH.34`, `XCH.41–45`, `XCH.00–33`, `XCH.35–40`

**sottotitoli/movies.txt** · 43 ID

`M27@619`, `M27@1050`, `M27@1105`, `M27@1214`, `M27@1289`, `M27@1325`, `M27@1403`,
`M27@1461`, `M27@1593`, `M27@1626`, `M27@1671`, `M27@1739`, `M27@2080`, `M27@2152`,
`M27@2218`, `M27@2436`, `M27@2545`, `M27@2632`, `M28@961`, `M60@133`, `M60@219`, `M120@21`,
`M120@91`, `M260@79`, `M260@166`, `M260@235`, `M260@294`, `M27@3034`, `M27@3259`,
`M27@3394`, `M27@3604`, `M27@3717`, `M27@3799`, `M28@1044`, `M28@1159`, `M28@1285`,
`M28@1525`, `M28@1630`, `M28@1753`, `M28@2299`, `M28@2389`, `M28@2514`, `M28@2703`

</details>

## Prima lettura

- `dialoghi/day01.txt`–`day03.txt` interi. Ripristinata la risposta di E0140.7, conservato il richiamo tra E0185 ed E3180 e distinto l'appellativo dal termine di parentela in E0121. Evitata un'anticipazione in E0213.1. Allineati i termini fra la prima occorrenza e la ripresa in E0305.2 e .4. La prima ipotesi sui nomi in E0305.0 e .4 seguiva VO-05. L'ascolto successivo ha portato a correggerla.
- `dialoghi/day04.txt`–`day07.txt` interi. Ripristinata l'intenzione di E0620.0 nel ramo senza E0620.1. Raccordati E0551.12 ed E0651.3. In E0740.2 resta l'equivoco senza la spiegazione aggiunta. Controllate le varianti di E0710 ed E0751–E0773.
- `dialoghi/day08.txt`–`day15.txt` interi, incluso E0811. Raccordati E0821 ed E1020, ripristinata la progressione fra le tre pagine di E1101.2, verificati E1220 ed E1503.5 senza normalizzare i giochi linguistici. Chiarito il senso della negazione in E1531.1.
- `dialoghi/day16.txt`–`day21.txt` interi. Ripresa di E1120 in E1802, E2006 verificato anche nell'ordine alternato fra le due mappe, corretto il genere implicito in E2060.3 e allineati E2101.2 ed E2140.0.
- `dialoghi/day22.txt`–`day27.txt` interi. Riscontrate sul giapponese le cinque versioni di E2330 ed E2331. Distinti i rami di E2641, recuperata la negazione di E2630.5 e rivisto E2760.7. Segnati per la seconda lettura E2231.3 ed E2712.0.
- `dialoghi/day28.txt`–`day31.txt` interi ed E3171–E3180 di `shared.txt`. Rilette le due alternative di E3031, la scelta E3004.7 e le varianti di E3174. Prima lettura dei 31 file giornalieri conclusa.
- Completato `dialoghi/shared.txt` (E0022–E4064 in ordine di file, oltre al gruppo finale). Verificati i doppioni E60xx/E61xx ed E4028/E4064 e il collegamento fra E2305.0 ed E2204.6. Segnati per il riesame E0904.9, E1861.3–5 ed E2303.7.
- Completati `dialoghi/arrays.txt` e gli otto file di `diario/` per intero. Confrontati nomi, schede, richiami e varianti brevi. Verificate le pagine disegnate dal disco per le discrepanze con le note inglesi, in particolare `mzkan@0/2/3`, `tzkan@5/7` e il gruppo `NIKKI`. Il nome abbreviato di `exe@800461CC.5` coincide con `tzkan@5.name`. La forma estesa di E0710 supera il riquadro di 18 px.
- Completati `sottotitoli/clips.txt` e `movies.txt` interi. Riscontro diretto su audio originale per E0305.0/.4 (due pronunce distinte dalle note VO-05, ora concordi fra le due registrazioni), XCH.41/.43/.45 e M27. In XCH.43 mantenuta la lettura italiana della terza pagina. Prima lettura terminata su tutti i 43 file.

## Seconda lettura

Ripresa dal primo evento di `day01.txt` con l'intera sequenza a disposizione.

- Giorni 1–12 interi. Tolti un soggetto presunto in E0113.1 e un'indicazione di genere in E0510.1. Riconsiderati E0255, i cinque rami di E0305, E0443.2 con la serie 80036750, E0740, E0771–73, E0821/E1020, E1101 e il registro in E1202.
- Giorni 13–19 interi. Ricollegate domanda e replica di E1320, verificati i rimandi E1404/E1501, resa più coerente la voce in E1420, mantenuta la forma alterata in E1705 e nella ripresa E2205.
- Giorni 20–31 interi. In E2012.4 ripristinata la relazione esplicita, in E2106.2 il tono familiare. In E2231.3 distinta la parentela nel plurale generico. Riconfermate sul giapponese le parti identiche delle varianti dei giorni 23–27. E2712.0 mantiene i cinque versi di E2515 e la doppia lettura. Rilette le ramificazioni E2940, E3031 ed E3004.
- Completati tutti i 750 riferimenti di `shared.txt`. Rivisti E0904.9 con E1010, il fraintendimento in E1861.3–5, i passaggi in prima persona di E2303.7 ed E2505, la ripresa fra E3177.2 e .3. Corrette le due serie parallele E4028/E4064 per la concordanza con gli elenchi.
- Completati `arrays.txt`, tutti gli otto file grafici e i due file dei sottotitoli. Verificate le descrizioni delle due serie di schede e il raccordo con i nomi brevi. Mantenuta la differenza di registro fra le pagine del diario e le schede. Ricontrollati i rimandi E0710/XCH.42 e M120/E1008. Confermata la traduzione di [M27@2632](#m272632).

Durante il collaudo di E0305 ho confrontato i tempi effettivi con quelli
della base. Il motore calcola le attese dalla lunghezza delle pagine.
Ho quindi riformulato E0305.0, .1, .2 e .4 conservando anche la lunghezza
di ciascuna pagina. Il testo e le pause sono stati ricontrollati insieme.

## ID modificati per categoria

Ogni riga elenca gli ID nell'ordine in cui compaiono nel rispettivo file.
Gli ID esaminati e lasciati invariati sono tutti gli altri ID dei 43 file.

| File | Categoria | ID modificati |
| --- | --- | --- |
| `day01.txt` | I | `E0113.4` |
| `day01.txt` | S | `E0177.1`, `E0179.0`, `E0140.7`, `E0113.1` |
| `day01.txt` | C | `E0185.0`, `E0121.5`, `E0121.6` |
| `day01.txt` | V | `E0171.1`, `E0176.0` |
| `day02.txt` | I | `E0210.5`, `E0210.6` |
| `day02.txt` | S | `E0255.1`, `E0213.1` |
| `day02.txt` | V | `E0202.8` |
| `day03.txt` | I | `E0384.0`, `E0305.1`, `E0312.0`, `E0303.5` |
| `day03.txt` | S | `E0305.0`, `E0305.2`, `E0305.4` |
| `day03.txt` | C | `E0303.3` |
| `day04.txt` | I | `E0442.7`, `E0444.0` |
| `day04.txt` | S | `E0471.4` |
| `day04.txt` | V | `E0443.2`, `E0405.7` |
| `day05.txt` | I | `E0520.0`, `E0551.7`, `E0504.1`, `E0541.3` |
| `day05.txt` | S | `E0510.1`, `E0504.2`, `E0541.7` |
| `day05.txt` | C | `E0551.12` |
| `day06.txt` | I | `E0650.1`, `E0607.1`, `E0604.7` |
| `day06.txt` | S | `E0620.0` |
| `day07.txt` | I | `E0710.3`, `E0710.10`, `E0710.13`, `E0786.2`, `E0771.0`, `E0771.2`, `E0772.1`, `E0772.3`, `E0773.2`, `E0773.4` |
| `day07.txt` | S | `E0701.3`, `E0740.2`, `E0771.1`, `E0772.2`, `E0773.3` |
| `day08.txt` | I | `E0821.0`, `E0832.2` |
| `day09.txt` | V | `E0930.5`, `E0940.4` |
| `day10.txt` | I | `E1020.0`, `E1013.4`, `E1013.5` |
| `day11.txt` | S | `E1101.2` |
| `day12.txt` | I | `E1202.1`, `E1212.2` |
| `day12.txt` | V | `E1202.2`, `E1203.11`, `E1230.0` |
| `day13.txt` | I | `E1320.3`, `E1340.0`, `E1304.2` |
| `day13.txt` | S | `E1320.0`, `E1320.1`, `E1320.4` |
| `day14.txt` | I | `E1402.5`, `E1403.3` |
| `day14.txt` | C | `E1404.16` |
| `day14.txt` | V | `E1420.1`, `E1420.2` |
| `day15.txt` | I | `E1501.0`, `E1513.0`, `E1541.0` |
| `day15.txt` | S | `E1531.1` |
| `day17.txt` | I | `E1720.1` |
| `day17.txt` | C | `E1705.2`, `E1705.4` |
| `day18.txt` | C | `E1802.6` |
| `day19.txt` | I | `E1912.2`, `E1930.5` |
| `day19.txt` | V | `E1904.5` |
| `day20.txt` | I | `E2006.7` |
| `day20.txt` | S | `E2006.2`, `E2060.3`, `E2012.4` |
| `day20.txt` | V | `E2006.4` |
| `day21.txt` | I | `E2109.2` |
| `day21.txt` | S | `E2101.2`, `E2140.0` |
| `day21.txt` | C | `E2160.1` |
| `day21.txt` | V | `E2106.2`, `E2106.9` |
| `day22.txt` | S | `E2231.3` |
| `day22.txt` | C | `E2205.0` |
| `day22.txt` | V | `E2210.1` |
| `day23.txt` | I | `E2331.3` |
| `day23.txt` | C | `E2320.0` |
| `day23.txt` | V | `E2331.5` |
| `day24.txt` | C | `E2430.6`, `E2430.10`, `E2430.14`, `E2430.16`, `E2430.18`, `E2430.21`, `E2432.16`, `E2432.17`, `E2432.23` |
| `day24.txt` | V | `E2432.18` |
| `day25.txt` | I | `E2514.1`, `E2514.4`, `E2514.5`, `E2541.0` |
| `day25.txt` | V | `E2532.11` |
| `day26.txt` | I | `E2632.5` |
| `day26.txt` | S | `E2630.2`, `E2630.5`, `E2641.2`, `E2641.3` |
| `day26.txt` | V | `E2632.10` |
| `day27.txt` | I | `E2760.7`, `E2732.6`, `E2741.3` |
| `day27.txt` | C | `E2732.13` |
| `day27.txt` | V | `E2712.0`, `E2732.8` |
| `day28.txt` | I | `E2805.0`, `E2805.12` |
| `day28.txt` | C | `E2852.0` |
| `day29.txt` | I | `E2901.3`, `E2940.6` |
| `day29.txt` | C | `E2930.2` |
| `day29.txt` | V | `E2941.4` |
| `day30.txt` | I | `E3001.1`, `E3022.0`, `E3031.0`, `E3031.4`, `E3004.4` |
| `day30.txt` | V | `E3050.1`, `E3042.1` |
| `day31.txt` | I | `E3101.0` |
| `shared.txt` | I | `E8014.0`, `E6004.23`, `E4028.7`, `E4028.8`, `E4028.9`, `E4028.10`, `E4028.11`, `E4028.12`, `E4028.13`, `E4028.14`, `E4028.15`, `E4028.16`, `E4028.17`, `E0830.0`, `E0830.8`, `E0904.9`, `E1850.0`, `E6001.10`, `E6001.19`, `E6101.10`, `E6101.19`, `E6104.23`, `E2451.0`, `E2505.1`, `E2505.3`, `E2504.3`, `E2651.0`, `E4064.7`, `E4064.8`, `E4064.9`, `E4064.10`, `E4064.11`, `E4064.12`, `E4064.13`, `E4064.14`, `E4064.15`, `E4064.16`, `E4064.17`, `E3177.3` |
| `shared.txt` | S | `E6000.9`, `E1861.3`, `E1961.0`, `E6100.9`, `E2303.7` |
| `shared.txt` | C | `E4033.2`, `E4034.2`, `E4035.2`, `E4036.2`, `E6000.4`, `E8022.0`, `E0830.3`, `E0923.6`, `E1506.0`, `E1604.2`, `E1604.3`, `E1762.0`, `E1861.22`, `E1850.1`, `E2005.0`, `E2261.0`, `E6100.4`, `E2304.2`, `E2304.3` |
| `shared.txt` | V | `E1861.4`, `E1861.5`, `E1861.7`, `E2505.2`, `E2504.8`, `E3177.2` |
| `arrays.txt` | I | `exe@80029B20.6`, `exe@80046214.1`, `exe@80046398.0`, `exe@80046398.5`, `exe@80046398.9`, `exe@80046614.2`, `exe@80046614.8`, `hhon@5328.5`, `hhon@5328.14`, `hhon@5328.15`, `hhon@5328.36`, `hhon@5328.52`, `hhon@5328.53`, `hhon@5328.57`, `tako@4` |
| `arrays.txt` | S | `exe@80046614.5`, `hhon@5328.16`, `hhon@5328.21`, `hhon@5328.23`, `hhon@5328.33`, `hhon@5328.46`, `hhon@5328.56` |
| `arrays.txt` | C | `exe@80029B20.12`, `exe@800461CC.5`, `exe@80046214.4`, `exe@80046398.3` |
| `arrays.txt` | V | `hhon@5328.44`, `hhon@5328.51` |
| `diary.txt` | I | `nikki@NIKKI_045`, `nikki@NIKKI_022`, `nikki@NIKKI_049`, `nikki@NIKKI_058` |
| `diary.txt` | S | `nikki@NIKKI_060` |
| `diary.txt` | C | `nikki@NIKKI_024` |
| `diary.txt` | V | `nikki@NIKKI_039`, `nikki@NIKKI_047`, `nikki@NIKKI_067`, `nikki@NIKKI_040` |
| `books.txt` | I | `mzkan@1.body`, `mzkan@5.body`, `mzkan@6.body`, `tzkan@5.body` |
| `books.txt` | S | `mzkan@0.body`, `mzkan@2.body`, `mzkan@3.food` |
| `books.txt` | C | `tzkan@5.name` |
| `buttons.txt` | C | `btn@PK_ITM.title` |
| `signs.txt` | S | `tex@M_I23000.danger`, `tex@M_I23000.houses`, `tex@M_I23000.shoot` |
| `sumo.txt` | I | `sumo@move.gloss-2`, `sumo@move.gloss-9`, `sumo@move.gloss-17` |
| `sumo.txt` | S | `sumo@move.21` |
| `ui.txt` | I | `tex@T_CONFIG.voice_only_note` |
| `clips.txt` | I | `XCH.43` |
| `clips.txt` | S | `XCH.41`, `XCH.45` |
| `movies.txt` | I | `M27@1105`, `M27@1214`, `M27@1289`, `M27@2080`, `M27@2152`, `M60@219`, `M260@79` |
| `movies.txt` | S | `M27@1050`, `M27@1325`, `M27@3799`, `M28@1753` |

## Esito della revisione

Entrambe le letture sono concluse. Non restano ID da leggere né dubbi
linguistici aperti.

### M27@2632

**Risolto.** Confermata la resa «puntini di luce» nel
[sottotitolo italiano](sottotitoli/movies.txt#L18). Testo e intervallo
dei fotogrammi (2632–2735) restano invariati.

Le [note della traduzione inglese](../translation/movies.txt#L34-L38)
motivano la scelta di «specks of light» con la difficoltà di distinguere
il sostantivo dopo `光の` all'ascolto. Due fonti sulla versione PS1
confermano il significato scelto per l'italiano.

- Nel [video di いなはるゲーム実況 a 2:59](https://www.youtube.com/watch?v=RUXj4xhrdoA&t=179s)
  del 27 luglio 2024 si legge `光の点` («punti di luce»). La scritta è
  impressa nel video e resta visibile disattivando i sottotitoli
  automatici di YouTube.
- Nella [traduzione di efhunter a 3:00](https://www.youtube.com/watch?v=EY_5g3QuG2k&t=180s)
  del 7 aprile 2019 compare l'espressione «light spots».

Entrambi i video sono amatoriali. Senza il copione ufficiale, che non
ho trovato, la grafia `光の点` va attribuita all'autore dei sottotitoli
giapponesi.

## Collaudo

I [risultati tecnici](PROGRESS.md) e gli [ID provati in emulatore](PROGRESS.md#prove-in-emulatore)
sono registrati nella sezione del 26 dicembre 2026. La copertura del 100%
riguarda le due letture del testo. Le prove in emulatore sono mirate.
