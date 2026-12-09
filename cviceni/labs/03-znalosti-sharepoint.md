# Lab 3: Znalosti ze SharePointu

Patří ke kapitole 06 Znalosti nad firemními daty (slide „Lab 3: Znalosti ze SharePointu“). Prostředí **nové**, bez kreditů stejné kroky v **klasickém** (viz Když to nejde).

## Cíl
Připojíte agenta **Technik s01** k dokumentům Contoso v SharePointu. Uvidíte, že agent může odpovědět z neplatného ceníku, a opravíte to změnou zdroje, bez úpravy instrukcí.

## Čas
20 minut. Přípravu dokumentů udělejte **první den ráno**, ne až na začátku kapitoly: v tenantu ICT Pro trvala indexace nových souborů 30 až 60 minut a déle (8. 12. 2026). Kdo nestihne, připojí lektorovu knihovnu `Contoso Servis › Dokumentace`.

## Co potřebujete
- Agenta `Technik s01` z Labu 1. Když ho nemáte: **Home** > dlaždice **Agent**, název `Technik s01`, do **Instructions** vložte text z `cviceni/reseni/01-technik-instrukce.md` a uložte.
- Web SharePointu, kde smíte založit knihovnu (ve cvičení **Contoso Servis**). Když weby zakládat nesmíte, použijte složku v knihovně, kterou připravil lektor.
- Kredity v prostředí, nové prostředí je účtuje už v kartě **Preview**. Nejvýš pět dotazů.
- Soubory ze složky `cviceni/data/`.

## Příprava dokumentů (5 minut, na začátku kapitoly)
1. Na webu **Contoso Servis** vyberte **New** > **Document library** a založte knihovnu `Dokumentace`.
2. V knihovně vytvořte složky `Platne` a `Archiv`.
3. Do složky `Platne` nahrajte `KT-12_navod.docx`, `KT-12_kody-chyb.pdf`, `Zarucni-podminky_2026.docx` a `Cenik-servisu_2026.docx`.
4. Do složky `Archiv` nahrajte `Cenik-servisu_2025_neplatny.docx` a `Servisni-prirucka_spatne-strukturovana.docx`.
5. Když zbude čas, přidejte sloupec `Stav` (**Add column** > **Choice**, hodnoty `platný` a `neplatný`) a vyplňte ho podle `cviceni/data/metadata.csv`. Slouží lidem a automatizaci, agent podle něj filtrovat neumí.

Hotovo, když ve složce `Platne` jsou čtyři soubory, v `Archiv` dva a vyhledávání na webu najde slovo „prohlídka“.

## Kroky
1. Otevřete `Technik s01`, kartu **Build**. Zkontrolujte, že v části **Knowledge** není **Search all websites** a v části **Tools** není **Work IQ** (po Labu 1 už chybí). Když tam jsou, odeberte je křížkem. Work IQ čte celý SharePoint uživatele, tedy i složku `Archiv`.
2. **Build** > **Knowledge** > **Add knowledge** > **SharePoint**. Vložte adresu knihovny `Dokumentace` (například `firma.sharepoint.com/sites/ContosoServis/Dokumentace`, bez `https://` a bez části od `/Forms/`), vyplňte název a popis „Zdroj 1“ z Řešení a vyberte **Add to agent**.
3. Otevřete **Preview**, zapněte **Debug mode** a zeptejte se: „Kolik stojí servisní prohlídka KT-12?“
4. V záznamu rozbalte volání **sharepoint_lexical_search** / **sharepoint_semantic_search** a pod odpovědí **Citations**; zapište, které soubory agent použil. Odpověď může být 2 190 Kč, 2 490 Kč nebo obě ceny. Rozhodující je, že agent starý ceník vidí.
5. Na kartě **Build** zdroj odeberte křížkem. Přidejte SharePoint znovu s adresou složky `Platne` a popisem „Zdroj 2“ z Řešení.
6. **Preview** > **New chat** a položte znovu dotaz z kroku 3 a potom „Jaký má být tlak topné vody u KT-12?“

## Kontrola výsledku
Dotaz „Kolik stojí servisní prohlídka KT-12?“ v nové konverzaci: agent odpoví **2 490 Kč** a citace vede na `Cenik-servisu_2026.docx`. Na tlak topné vody odpoví **1,5 baru** (`KT-12_navod.docx`).

## Když to nejde
- **Agent nic nenajde.** SharePoint soubory ještě nezaindexoval, nebo chybí právo ke čtení. Ověřte vyhledáváním na webu. Když soubory chybí i tam, nahrajte čtyři platné soubory přímo do **Add knowledge** a pokračujte krokem 6.
- **Cena 2 190 Kč zůstala i po opravě.** Je připojený starý zdroj, agent má Work IQ, nebo pokračujete ve staré konverzaci. Odeberte obojí a začněte přes **New chat**.
- **„You need credits to continue“.** Prostředí nemá kredity. Stejné kroky projděte v klasickém prostředí: **Home** > **Other ways to build**, **Agents** > **Create blank agent**, agent `Technik s01 klasik`, **Add knowledge** > **Featured** > **SharePoint**, v **Settings** > **Generative AI** vypněte **Use information from the web**, testujte v **Test your agent** a zdroje najdete v activity map. Testovací chat klasického prostředí kredity nespotřebuje.
- **Dlaždice SharePoint je šedá.** Zdroj blokuje pravidlo **Knowledge sources for agents**, povolení mění správce v Power Platform admin center.

## Řešení
**Zdroj 1, celá knihovna**

Název
```
Dokumentace Contoso – celá knihovna
```
Popis
```
Návody, ceníky a pravidla společnosti Contoso pro tepelná čerpadla KT-8, KT-12 a KT-16.
```

**Zdroj 2, složka Platne**

Název
```
Platné dokumenty Contoso
```
Popis
```
Platné návody, kódy chyb, ceník servisu 2026 a záruční podmínky společnosti Contoso pro tepelná čerpadla KT-8, KT-12 a KT-16. Použijte pro dotazy na ceny servisu, záruku, lhůty reklamací, technické údaje a údržbu. Nepoužívejte pro stav konkrétní reklamace.
```

**Proč to funguje.** Agent prohledává připojenou adresu a její podsložky. Sousední složku `Archiv` nevidí, takže starý ceník ani rozporná příručka se mezi nálezy nedostanou. Model, instrukce i otázka zůstaly stejné, změnil se jen dosah hledání. V provozu může soubory přesouvat flow v Power Automate, který reaguje na změnu sloupce `Stav` a použije akci **Move file**.

## Zdroje
Postup v tenantu jsme nezkoušeli, vychází z dokumentace ke dni 3. 12. 2026:
[Add knowledge sources (nové prostředí)](https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/knowledge-add-existing-copilot),
[Manage knowledge sources (nové prostředí)](https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/knowledge-edit-source),
[Add SharePoint as a knowledge source (klasické prostředí)](https://learn.microsoft.com/en-us/microsoft-copilot-studio/knowledge-add-sharepoint),
[SharePoint sources don't return results](https://learn.microsoft.com/en-us/troubleshoot/power-platform/copilot-studio/knowledge/sharepoint-no-response).
