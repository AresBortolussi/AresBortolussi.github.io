# Ares Bortolussi · Portfolio

[Italiano](https://aresbortolussi.github.io/) · [English](https://aresbortolussi.github.io/en/)

Sito statico pubblicato con GitHub Pages, senza framework, librerie esterne o tracciamento. Il contenuto resta leggibile senza JavaScript.

Terminali, grafici e tabelle mostrano dati ottenuti eseguendo i progetti, non testi scritti a mano. Le sessioni Z80 sono registrate con l'emulatore di [Z80 MiniOS](https://github.com/AresBortolussi/z80-minios).

| Percorso | Contenuto |
|---|---|
| `index.html`, `en/` | Home in italiano e in inglese. |
| `progetti/`, `note/` | Casi tecnici e scelte di progetto, in italiano. |
| `assets/examples/` | Dati e risultati citati nelle pagine, con [provenienza e rigenerazione](assets/examples/README.md). |
| `assets/modern/` | Stili, script, immagini e il carattere Barlow con la sua licenza. |
| `scripts/` | Rigenera gli esempi dai progetti. |
| `tests/` | Controlla link, struttura delle pagine e metadati. |

```sh
python3 -m http.server 8000
python3 -m unittest discover -s tests -v
```
