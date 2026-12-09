---
name: vypocet-zaruky
description: "Spočítá, zda je tepelné čerpadlo Contoso v záruce k určitému datu. Použijte, když se uživatel ptá na záruku a zná datum předání. Nepoužívejte pro výklad kódů chyb ani pro výši kompenzace."
---

# Postup

1. Zjistěte datum předání, datum závady a to, zda jde o kompresor, nebo o jiný díl.
2. U kompresoru se zeptejte, zda každý rok proběhla servisní prohlídka.
3. Spusťte skript a výsledek nepočítejte sám:

```
python3 scripts/zaruka.py --predani 2025-03-14 --zavada 2026-11-20 --dil jiny
python3 scripts/zaruka.py --predani 2023-03-14 --zavada 2026-11-20 --dil kompresor --prohlidky ano
```

4. Do odpovědi převezměte větu, kterou skript vypíše. Když skript skončí chybou, chybu oznamte a nezkoušejte jiný výpočet.

# Hranice

- Výsledek říká jen to, zda běží záruční doba. O uznání reklamace rozhoduje servis Contoso.
