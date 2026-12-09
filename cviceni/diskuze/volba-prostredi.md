# Diskuze ve dvojicích: Které prostředí?

Patří ke kapitole 05 Volba prostředí a modelu (slide „Diskuze ve dvojicích“). V portálu nic neklikáte, stačí tento soubor nebo papír.

## Cíl
Pro čtyři požadavky Contoso vyberete prostředí (nové, nebo klasické). U každého zapíšete, která otázka rozhodovacího stromu rozhodla, jakou výhodu volba přináší, jakou nevýhodu přijímáte a co by volbu otočilo.

## Čas
15 minut: 10 minut ve dvojici, 5 minut společně (lektor vyvolá dvě dvojice ke dvěma různým požadavkům).

## Co potřebujete
- Tento soubor otevřený k úpravám, nebo papír.
- Rozhodovací strom a srovnání výhod a nevýhod z kapitoly (opsané níže).

## Rozhodovací strom
Otázky berte v tomto pořadí, první „ano“ rozhoduje.

1. Potřebuje agent kanál, funkci nebo přihlášení, které nové prostředí nemá ani nenahradí? → **klasické**
2. Musí každý rozhovor projít stejným sledem otázek a skončit stejným krokem? → **klasické**
3. Plánuje agent více kroků, čte velké soubory, řeší výjimky nebo spolupracuje s agenty nového prostředí? → **nové**
4. Přijde hodně krátkých dotazů, u kterých záleží na rychlosti a ceně? → **klasické**. Když ne, **nové** po krátkém pilotu.

**Výhody a nevýhody podle Microsoftu (Compare Copilot Studio agent harnesses):**
- Klasické: tvůrce cestu určí a vidí, rychlá odpověď pro hojný provoz, ověřené funkce a všechny kanály. Za to nečekaný stav potřebuje další logiku a u složité úlohy skládá kontext a výjimky tvůrce.
- Nové: reaguje na nový stav a zkusí jinou cestu, zvládne dlouhé úlohy, velké soubory a více výstupů, má Skills, Memory a sandbox. Za to je cesta méně předvídatelná, čekání delší a spotřeba kreditů vyšší, jednoduchou úlohu může zbytečně rozebírat.

## Požadavky

| Č. | Kdo žádá | Požadavek |
|---|---|---|
| 1 | účtárna | Porovnat faktury dodavatelů s objednávkami, vysvětlit rozdíly a výjimky předat ke schválení. |
| 2 | personální oddělení | Žádost o volno. Agent se vždy zeptá na stejné údaje ve stejném pořadí (od, do, zástup) a žádost předá vedoucímu. |
| 3 | správci Microsoft 365 | Odpovídat na 1 500 krátkých dotazů na IT měsíčně v Teams. Všichni tazatelé mají licenci Microsoft 365 Copilot. |
| 4 | servisní technici | Agent, který odpovídá na dotazy k servisním postupům přímo na intranetové stránce SharePointu `Contoso Servis`. |

## Záznam rozhodnutí

| Č. | Prostředí | Otázka stromu, která rozhodla | Výhoda volby | Nevýhoda, kterou přijímáte | Co by volbu otočilo |
|---|---|---|---|---|---|
| 1 | | | | | |
| 2 | | | | | |
| 3 | | | | | |
| 4 | | | | | |

**Rychlé dvojice:** u požadavku 3 spočítejte měsíční cenu v novém prostředí (1 kredit = 0,01 USD). Jednou podle rozsahu Microsoftu pro lehkou úlohu (100–300 kreditů za úlohu), jednou podle krátkého testovacího dotazu (počítejte 13 kreditů). Změní se volba?

## Otázky pro společnou část (5 minut)
- Ke kterému požadavku jste se nejdéle dohadovali a proč?
- U kterého požadavku by obstála i druhá volba?
- Kde jste použili argument „nové umí víc“ a obstál by proti otázce 4?

---

## Pro lektora: vzorová odpověď

| Č. | Prostředí | Rozhodla otázka | Výhoda | Přijatá nevýhoda | Co by volbu otočilo |
|---|---|---|---|---|---|
| 1 | **nové** | 3 | Agent čte více dokumentů, porovnává částky, sám dohledá chybějící údaj a připraví podklady. Schválení zůstane pevným krokem ve workflow. | Vyšší spotřeba kreditů a méně předvídatelná cesta, proto testovací sada a limit kreditů. | Faktury mají vždy stejný tvar a výjimky jsou vzácné, pak stačí samotné workflow s uzlem pro extrakci. |
| 2 | **klasické** | 2 | Topic vede stejný sled otázek, výsledek je vždy úplný a předvídatelný. | Každou novou výjimku (například půlden volna) musí tvůrce dokreslit. | Personální oddělení přijme volnější rozhovor, nebo je žádost jen jedna akce, kterou spustí workflow. |
| 3 | **klasické** | 4 | Rychlá odpověď a přihlášené uživatele s licencí Microsoft 365 Copilot v Teams pokrývá licence. | Méně modelů pro hlubokou úvahu (jen Deep a deep reasoning v preview) a bez Memory. | Dotazy jsou složité a vyžadují dohledávání ve více systémech, nebo cena přestane hrát roli. |
| 4 | **klasické** | 1 | Kanál SharePoint má jen klasické prostředí, agent je přímo na stránce. | Skills a Memory technik na stránce nemá. | Technikům stačí agent v Teams a stránka SharePointu na něj jen odkáže, pak může být v novém prostředí. |

**Výpočet k požadavku 3:**
- Nové prostředí podle rozsahu lehké úlohy: 1 500 × 100–300 = 150 000–450 000 kreditů, tedy 1 500–4 500 USD měsíčně.
- Nové prostředí podle krátkého dotazu: 1 500 × 13 = 19 500 kreditů, tedy asi 195 USD měsíčně.
- Klasické prostředí: 0 USD za přihlášené uživatele s licencí Microsoft 365 Copilot v Teams. Bez licence by 1 500 odpovědí nad daty tenantu stálo 1 500 × 12 = 18 000 kreditů, tedy 180 USD.

Licence Microsoft 365 Copilot spotřebu nového prostředí nekryje. Volba proto vyjde stejně při horním i dolním odhadu.

**Na co upozornit:**
- Microsoft výslovně píše, že konektory, servery MCP ani trochu plánování samy o sobě nové prostředí nevyžadují. Klasický agent s generativní orchestrací volá nástroje i hledá ve znalostech.
- „Obojí“ není rozhodnutí. Agenty obou prostředí nelze navzájem připojit, každý požadavek proto patří do jednoho.
- WhatsApp do diskuze záměrně nepatří: nové připojení přes Azure Communication Services od 23. 10. 2026 nejde ani v klasickém prostředí.

## Zdroje
Microsoft Learn, čteno 3. 12. 2026:
[Compare Copilot Studio agent harnesses](https://learn.microsoft.com/en-us/microsoft-copilot-studio/guidance/choose-harness),
[About agents powered by the Microsoft Copilot harness](https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/overview),
[Billing rates and management](https://learn.microsoft.com/en-us/microsoft-copilot-studio/requirements-messages-management),
[Overview of usage-based billing](https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/billing-credit-overview).
