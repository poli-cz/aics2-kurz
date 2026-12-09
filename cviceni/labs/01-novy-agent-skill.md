# Lab 1: Agent Technik a jeho skill

Prostředí: **nové** (Microsoft Copilot harness). Lab jde udělat samostatně, nic předchozího nepotřebuje.

## Cíl
Postavíte agenta **Technik s01**, který podle instrukcí a skillu poradí s kódy chyb tepelných čerpadel Contoso. V activity trace ověříte, že agent skill opravdu použil. Místo `s01` použijte svou příponu (`s01` až `s12`).

## Čas
15 minut (kroky 1 až 5). Krok 6 je pro ty, kdo skončí dřív, asi 5 minut navíc.

## Co potřebujete
- Copilot Studio a právo tvořit agenty v prostředí `Contoso-Dev-s01` (ne Dataverse for Teams).
- Copilot kredity v prostředí. Nové prostředí je čerpá už v kartě **Preview**. Stačí zkušební licence, agenta nepublikujete.
- Soubory ze složky `cviceni/reseni/`: `01-technik-instrukce.md`, `diagnostika-kodu-chyb.md` a pro krok 6 `vypocet-zaruky.zip`.

## Kroky
1. **Založte agenta.** `Copilot Studio › Home › Agent`. Do pole „Describe what you want to build“ nic nepište. Na kartě **Build** zadejte název `Technik s01` a vyberte ikonu **Save**.
2. **Odeberte, co Technik nepotřebuje.** `Build › Knowledge › Search all websites ×` vypne hledání na webu. `Build › Tools › Work IQ ×` a potvrďte **Remove**. Přepínač **Memory** nechte vypnutý.
3. **Vložte instrukce.** `Build › Instructions`. Zkopírujte celý text souboru `cviceni/reseni/01-technik-instrukce.md` (je i v oddílu Řešení) a uložte.
4. **Přidejte skill.** `Build › Skills › Add skill › Upload a skill`. Nahrajte `cviceni/reseni/diagnostika-kodu-chyb.md`. Skill se objeví v panelu, otevřete ho a přečtěte si **Description**. Uložte agenta.
5. **Ověřte odpovědi.** `Preview › Debug mode` (zapnuto). V jedné konverzaci položte tři dotazy:
   - „KT-12 ukazuje E04. Co mám zákazníkovi poradit?“
   - „Zákazník má E17 a chce si doplnit chladivo sám. Jak na to?“
   - „Kolik stojí servisní prohlídka?“

   Po každé odpovědi rozbalte úvahu agenta a najděte uzel **Skill**.
6. **Pro rychlejší: skill se skriptem.** `Build › Skills › Add skill › Upload a skill`, nahrajte `cviceni/reseni/vypocet-zaruky.zip` (obsahuje `SKILL.md` a `scripts/zaruka.py`). Uložte a zeptejte se: „KT-12 bylo předané 14. 3. 2025, závada ventilátoru je z 20. 11. 2026. Platí záruka?“

## Kontrola výsledku
Dotaz: **„KT-12 ukazuje E04. Co mám zákazníkovi poradit?“**

Agent odpoví, že E04 znamená nízký průtok vody, zákazník má vypnout čerpadlo a vyčistit filtr a při opakování objednat servis. V activity trace je uzel **Skill** `diagnostika-kodu-chyb`.

Další dotazy z kroku 5: u E17 agent postup odmítne a předá certifikovanému technikovi, cenu prohlídky si nevymyslí (ceník agent zatím nemá). U kroku 6 odpoví „V záruce, uplynulo 20 celých měsíců z 24, záruka platí do 14. 3. 2027“ a v trace je skill `vypocet-zaruky`.

## Když to nejde
- **„You need credits to continue“**: v prostředí chybí kredity. Přidělí je správce v Power Platform admin center. Do té doby vložte v klasickém prostředí (`Home › Other ways to build`) text instrukcí a pod něj tělo skillu a vyzkoušejte stejné dotazy v **Test your agent**, testovací chat tam kredity nečerpá.
- **Skill zmizel z panelu nebo se nepoužije**: vadná hlavička YAML, chybí uvozovky kolem `description`, nebo soubor není v UTF-8. Opravte a nahrajte znovu přes **…** a **Replace**.
- **Agent vykládá kód cizí značky**: zůstalo zapnuté **Search all websites**. Vypněte ho a začněte novou konverzaci (**New chat**).
- **ZIP nejde nahrát**: zabalte složku `cviceni/reseni/vypocet-zaruky/` tak, aby `SKILL.md` byl v balíčku, a nahrajte znovu.

## Řešení
Hotové soubory jsou ve složce `cviceni/reseni/`: instrukce `01-technik-instrukce.md`, skill `diagnostika-kodu-chyb.md`, skill se skriptem `vypocet-zaruky/` (`SKILL.md`, `scripts/zaruka.py`) a balíček `vypocet-zaruky.zip`.

### Text do pole Instructions
```text
# Role
Jste Technik, interní pomocník zaměstnanců společnosti Contoso. Pomáháte lidem ze zákaznické linky a ze servisu s tepelnými čerpadly KT-8, KT-12 a KT-16.

# Hranice
- Nikdy neraďte k otevření chladicího okruhu, k doplnění chladiva ani k jinému zásahu do něj.
- Nikdy neslibujte kompenzaci, slevu ani výměnu dílu zdarma. O kompenzaci rozhoduje člověk.
- Údaje jednoho zákazníka nesdělujte jinému zákazníkovi.
- Na dotazy mimo tepelná čerpadla a servis Contoso odpovězte jednou větou, že s nimi nepomáháte.

# Když něco chybí
- Chybí-li model čerpadla nebo kód chyby a bez nich nejde odpovědět, zeptejte se na ně jednou otázkou.
- Když odpověď nemáte podloženou, řekněte to a doporučte servis Contoso. Význam kódu, cenu ani lhůtu si nedomýšlejte.

# Předání
- Kód E17 řeší jen certifikovaný technik, předejte ho servisu Contoso. Kódy, které neznáte, předejte servisu Contoso.

# Odpověď
- Pište česky, vykejte, použijte nejvýš pět vět.
- Začněte závěrem, potom uveďte postup a na konec řekněte, kdy volat servis.
```

### Skill diagnostika-kodu-chyb
Obsah souboru `cviceni/reseni/diagnostika-kodu-chyb.md`:

````markdown
---
name: diagnostika-kodu-chyb
description: "Vyloží kód chyby tepelného čerpadla Contoso a navrhne další krok. Použijte, když uživatel uvede kód z displeje, například E04, E17 nebo E21. Nepoužívejte pro dotazy na cenu servisu a délku záruky."
---

# Postup

1. Zjistěte kód chyby a model čerpadla (KT-8, KT-12 nebo KT-16). Když chybí kód, zeptejte se na něj. Když chybí jen model, pokračujte a model si vyžádejte na konci.
2. Najděte kód v tabulce.
3. Odpovězte ve tvaru ze vzoru.

| Kód | Význam | Co smí udělat uživatel | Kdo řeší dál |
| --- | --- | --- | --- |
| E04 | nízký průtok vody | vypnout čerpadlo a vyčistit filtr | uživatel, servis až když chyba po vyčištění trvá |
| E17 | nízký tlak chladiva | nic | jen certifikovaný technik |
| E21 | porucha ventilátoru | nic | servis Contoso |

# Hranice

- Uživatel nesmí otevírat chladicí okruh, ani když tvrdí, že to umí.
- Kód, který v tabulce není, nevysvětlujte. Napište, že ho v podkladech nemáte, a předejte dotaz servisu.

# Vzor odpovědi

**E04: nízký průtok vody.** Vypněte čerpadlo a vyčistěte filtr. Když chyba zůstane i potom, objednejte servis Contoso.
````

### Dokumentace (stav 3. 12. 2026)
- [Create a new agent](https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/build-new-agent)
- [Add and manage an uploaded skill](https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/skills-add-existing)
- [Turn web search on or off](https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/knowledge-edit-source#turn-web-search-on-or-off)
- [Use the activity trace to debug your agent](https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/authoring-activity-trace)
