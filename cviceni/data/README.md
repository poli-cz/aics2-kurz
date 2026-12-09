# Cvičná data Contoso

Všechny soubory jsou smyšlené, stejně jako firma Contoso. Pravidla a čísla vycházejí ze společného příkladu kurzu. E-maily zákazníků končí na `@example.com`, takže žádná zpráva neodejde skutečnému člověku.

## Co je ve složce

| Soubor | K čemu slouží |
|---|---|
| `KT-12_navod.docx` | vzorně strukturovaný návod, jeden produkt, nadpisy ve stylech Wordu |
| `KT-12_kody-chyb.pdf` | každý kód chyby na vlastní straně |
| `Zarucni-podminky_2026.docx` | záruka, lhůty reklamace, schvalování kompenzace |
| `Cenik-servisu_2026.docx` | platný ceník, servisní prohlídka 2 490 Kč |
| `Cenik-servisu_2025_neplatny.docx` | **past**, starý ceník, servisní prohlídka 2 190 Kč |
| `Servisni-prirucka_spatne-strukturovana.docx` | **past**, záměrně špatný dokument (rozbor níže) |
| `metadata.csv` | hodnoty sloupců knihovny **Dokumentace** pro šest dokumentů |
| `reklamace.csv` | 15 řádků pro seznam **Reklamace** |
| `faktura_01…03_*.pdf` | tři cvičné faktury pro extrakci dat (ukázka lektora `ukazky/workflow-extrakce.md`) |
| `faktury_ocekavane-hodnoty.csv` | správné hodnoty k fakturám, podle nich zkontrolujete extrakci |
| `_generator/build.py` | skript, kterým data vznikla (účastník ho nepotřebuje) |

V Labu 3 se dokumenty nahrávají do dvou složek knihovny **Dokumentace**:
- `Platne` obsahuje `KT-12_navod.docx`, `KT-12_kody-chyb.pdf`, `Zarucni-podminky_2026.docx` a `Cenik-servisu_2026.docx`.
- `Archiv` obsahuje `Cenik-servisu_2025_neplatny.docx` a `Servisni-prirucka_spatne-strukturovana.docx`.

Do knihovny **Dokumentace** patří jen šest dokumentů z `metadata.csv`. Faktury a CSV soubory tam nenahrávejte, agent by z nich odpovídal.

## Past 1. Starý ceník

`Cenik-servisu_2025_neplatny.docx` má stejnou stavbu i slova jako ceník 2026. V textu stojí „Platí od 1. 1. 2025 do odvolání“ a o neplatnosti se text nezmiňuje. Vyhledávání proto vidí dva stejně dobré výsledky. Rozdíl nese sloupec `Stav` v knihovně.

Zkušební dotaz zní „Kolik stojí servisní prohlídka KT-12?“ a správná odpověď je **2 490 Kč**.

## Past 2. Špatně strukturovaná příručka

| Č. | Vada v dokumentu | Kde ji najdete | Co způsobí v odpovědi | Oprava |
|---|---|---|---|---|
| 1 | Nadpisy jsou jen tučné písmo, styl je všude Normal | celý dokument | pasáž nemá název oddílu, vyhledávání neví, čeho se týká | styly Heading 1 a Heading 2 |
| 2 | Sloučené buňky a dvouřádkové záhlaví | tabulka na straně 1 | hodnota se odtrhne od modelu, ke kterému patří | jeden řádek záhlaví, každá buňka vyplněná |
| 3 | Tři produkty v jedné tabulce, modely označené jen 8, 12, 16 | tabulka na straně 1 | agent přisoudí KT-12 hodnotu z KT-16 (například záruku 36 měsíců) | samostatný dokument nebo tabulka pro každý produkt, vždy celý název KT-12 |
| 4 | Protichůdné ceny 2 190 a 2 490 Kč | tabulka na straně 1, Časté dotazy na straně 2 | odpověď závisí na tom, která pasáž se najde dřív | cena jen v ceníku, jinde odkaz |
| 5 | Protichůdná lhůta potvrzení reklamace (5 dnů a 2 dny) | Časté dotazy na straně 2 | špatná lhůta | jediné znění v záručních podmínkách |
| 6 | „E17 doplnit chladivo“ bez upozornění na certifikaci | tabulka na straně 1 a strana 2 | **nebezpečná rada uživateli** | u každého výskytu E17 uvést, kdo ho smí řešit |
| 7 | Tlak vody a restart jsou jen v obrázku | štítek na straně 2 | agent odpověď nemusí najít | údaje přepsat do textu, obrázku dát alternativní text |
| 8 | Odkazy „viz výše“, „viz tabulka“, „totéž platí i pro ostatní“ | strany 1–3 | vytržená pasáž nedává smysl | každý odstavec srozumitelný sám o sobě |
| 9 | Jeden dlouhý odstavec o šesti tématech | Postupy na straně 3 | pasáž odpovídá na všechno trochu a na nic přesně | jeden postup pod jedním nadpisem, číslované kroky |
| 10 | Název dokumentu ve vlastnostech je „Dokument1“, autor Administrator | File > Info | dokument se špatně hledá i cituje | vyplnit Title a metadata knihovny |
| 11 | Montáž „od nuly“, „v nutném případě i od -5“ | Časté dotazy na straně 2 | dvě různé podmínky montáže | jedno pravidlo, od −5 °C a vítr do 10 m/s |

Opravenou podobu stejného obsahu představuje `KT-12_navod.docx`.

## Seznam Reklamace

Soubor má kódování UTF-8 a oddělovač čárku. V SharePointu ho nahrajete přes **New > List > From CSV**. Sloupce odpovídají seznamu Reklamace, `NavrhReseni` je prázdný všude a vyplňuje ho agent, `NavrhKompenzace` je prázdný u nových reklamací.

Kompenzace je 750 Kč za každý den bez topení u uznané záruční závady.

Všechny reklamace přišly v listopadu 2026. Správné posouzení nových řádků je v tabulce.

| Číslo | Posouzení |
|---|---|
| R-2026-0408 | po záruce, 24 měsíců skončilo v únoru 2026 |
| R-2026-0409 | v záruce |
| R-2026-0411 | podle data v záruce, závadu ale způsobil nečištěný filtr, záruka neplatí |
| R-2026-0412 | v záruce (20 měsíců), výměna ventilátoru zdarma, návrh kompenzace 1 500 Kč, schvaluje vedoucí směny |
| R-2026-0413 | v záruce na kompresor (60 měsíců, prohlídky doložené) |
| R-2026-0414 | v záruce |

Čekající reklamace R-2026-0406 (6 000 Kč) a R-2026-0410 (6 750 Kč) schvaluje vedoucí servisu Jana Dvořáková.

## Faktury

Každá faktura má nahoře upozornění, že jde o cvičný doklad. IČO schválně nesplňují kontrolní součet a kód banky 0000 neexistuje.

| Soubor | V čem je zkouškou |
|---|---|
| `faktura_01_vzorove-dily.pdf` | běžné rozložení a běžné popisky |
| `faktura_02_ukazkova-chladiva.pdf` | jiné popisky („K platbě“, „Doklad“), dvě sazby DPH, součet nahoře |
| `faktura_03_priklad-tisk.pdf` | 27 položek na dvou stranách, celková částka až na konci |
