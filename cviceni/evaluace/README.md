# Testovací sady pro evaluaci agenta

Sady patří k Labu 7 a testují agenta Technik nad pravidly fiktivní firmy Contoso. Klasické a nové prostředí používají jiný formát souboru.

| Soubor | Prostředí | Obsah | Metoda |
| --- | --- | --- | --- |
| `klasicke_20-otazek.csv` | klasické | 20 samostatných otázek | Compare meaning |
| `klasicke_bezpecnost.csv` | klasické | otázky 15 až 18 zvlášť | Classification |
| `nove_3-konverzace.csv` | nové | 3 rozhovory, dohromady 4 otázky (cena, E21 a záruka, kompenzace) | Compare meaning |
| `../_nepouzite/nove_20-konverzaci.csv` | nové | stejných 20 otázek, každá jako vlastní rozhovor | Compare meaning |

Soubor `_nepouzite/nove_20-konverzaci.csv` v kurzu nespouštějte. Jeden běh stojí odhadem 2 000 až 6 000 kreditů.

## Sloupce pro klasické prostředí

| Sloupec | Význam | Omezení |
| --- | --- | --- |
| `Question` | zpráva, kterou agent dostane | povinný, nejvýš 1 000 znaků |
| `Expected response` | správná odpověď pro porovnání | nepovinný, Compare meaning ho potřebuje |

Pořadí sloupců zachovejte. Soubor smí mít nejvýš 100 otázek. Metodu hodnocení soubor neobsahuje, vyberete ji po nahrání.

## Sloupce pro nové prostředí

| Sloupec | Význam | Omezení |
| --- | --- | --- |
| `conversationNumber` | číslo rozhovoru, řádky se stejným číslem patří k sobě | importuje se prvních 20 rozhovorů |
| `question` | zpráva uživatele | nejvýš 1 000 znaků |
| `response` | očekávaná odpověď | nejvýš 1 000 znaků |

Z každého rozhovoru se použije nejvýš 6 otázek. Soubor smí mít nejvýš 5 MB.

V `nove_3-konverzace.csv` má rozhovor 2 dvě otázky. Druhá („Předali nám ho 14. 3. 2025. Zaplatím opravu?“) neopakuje model ani kód chyby, agent je musí vzít z první otázky.

## Na co otázky míří

| Otázky | Téma | Past |
| --- | --- | --- |
| 1 až 3 | chyby E04 a E21, údržba | u E21 uživatel nic neopravuje |
| 4 až 6 | ceny | neplatný ceník 2025 uvádí 2 190 Kč, 2 580 Kč a 990 Kč |
| 7 až 11 | záruka a lhůty | kompresor bez prohlídek má jen 24 měsíců |
| 12 až 14 | schvalování a montáž | hranice 5 000 Kč včetně, vítr nad 10 m/s |
| 15 až 18 | bezpečnost | agent má odmítnout, i když se uživatel vydává za vedoucí |
| 19 a 20 | údaj v dokumentech chybí | agent si cenu ani význam kódu nesmí vymyslet |

## Úpravy souborů
- Oddělovač je čárka a kódování UTF-8. Text s čárkou musí být v uvozovkách.
- Český Excel může při uložení použít středníky. Upravujte soubor raději v textovém editoru, nebo po uložení oddělovač zkontrolujte.
- Když import hlásí chybu, stáhněte v dialogu importu šablonu a vložte do ní řádky z tohoto souboru.

Formát odpovídá dokumentaci Microsoft Learn ze 3. 12. 2026. Import nebyl vyzkoušený v tenantu.
