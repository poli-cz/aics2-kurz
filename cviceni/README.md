# AICS2 – cvičení (varianta B)

Cvičení ke kurzu **Copilot Studio pro pokročilé** (ICT Pro). Příklady stojí na fiktivní firmě Contoso, která prodává a servisuje tepelná čerpadla.
Rozhraní používáme anglicky. Kde v názvu vidíte `s01`, napište své číslo. Každý lab trvá 10–20 minut, má 5–8 kroků a jde udělat
samostatně, bez předchozího labu. Hotová řešení jsou na konci každého souboru a v `reseni/`.

## Laby

| Lab | Kapitola | Téma | Prostředí |
|---|---|---|---|
| [Příprava](labs/00-priprava.md) | před kurzem | kontrola prostředí, licence a kreditů | obě |
| [Lab 1](labs/01-novy-agent-skill.md) | Nové prostředí | agent Technik a jeho skill | nové |
| [Lab 2](labs/02-topic-rizeny-pruchod.md) | Klasické prostředí | Recepce s pevným postupem otázek | klasické |
| [Lab 3](labs/03-znalosti-sharepoint.md) | Znalosti | znalosti ze SharePointu a oprava odpovědi z neplatného ceníku | obě |
| [Workshop 1](labs/workshop-1.md) | Workshop 1 | stejný agent v obou prostředích, rozhodnutí a zdůvodnění | obě |
| [Lab 4](labs/04-mcp-server.md) | Integrace | server MCP Microsoft Learn jako nástroj | obě |
| [Lab 5](labs/05-multiagent.md) | Multiagenti | rozcestník a specialista | obě |
| [Lab 6](labs/06-autonomni-reklamace.md) | Autonomie | spouštěč reklamace a schválení člověkem | nové |
| [Lab 7](labs/07-evaluace.md) | Nasazení a evaluace | testovací sada a porovnání dvou verzí | klasické |
| [Workshop 2](labs/workshop-2.md) | Workshop 2 | multiagentní řešení se spouštěčem, schválením a testy | obě |

## Diskuze a ukázky lektora

| Soubor | Kapitola | Co to je |
|---|---|---|
| [diskuze/volba-prostredi.md](diskuze/volba-prostredi.md) | Volba prostředí | diskuze ve dvojicích nad scénáři a záznam rozhodnutí |
| [ukazky/vlastni-konektor.md](ukazky/vlastni-konektor.md) | Integrace | vlastní konektor z OpenAPI (Open-Meteo), návod pro samostudium |
| [ukazky/workflow-extrakce.md](ukazky/workflow-extrakce.md) | Integrace | workflow, které přečte fakturu |
| [ukazky/solution-pipeline.md](ukazky/solution-pipeline.md) | Nasazení | přenos solution do dalšího prostředí |
| [ukazky/provoz-kredity-injection.md](ukazky/provoz-kredity-injection.md) | Provoz | rozpočet kreditů, limit a podvržený pokyn v dokumentu |

## Složky

Data jsou v `data/`, popis API v `konektor/`, testovací sady v `evaluace/`, podklady k provozu v `provoz/` a hotové texty instrukcí
a skillů v `reseni/`. Co už žádné cvičení nepoužívá, je v `_nepouzite/`. Osoby, firmy a doklady v datech jsou smyšlené.
Cvičení vycházejí z dokumentace Microsoftu k 3. 12. 2026 a v tenantu nebyla vyzkoušena krok za krokem; lektor je projde před kurzem.

## Slovníček

Pojmy z programu obou dnů. Podrobně je vysvětlí kapitola ve sloupci vpravo. Názvy položek rozhraní jsou anglicky.

| Pojem | Význam | Kapitola |
|---|---|---|
| Kontext | Vše, co model v jednom kroku dostane: instrukce, popisy nástrojů, úryvky znalostí, historie konverzace a výsledky nástrojů. | Principy |
| Harness | Běhová vrstva mezi modelem a nastavením agenta, rozhoduje, co model dostane a co smí volat. | Dvě generace agentů |
| Nové a klasické prostředí | Agenti na Microsoft Copilot harness a na Standard harness, oba v jednom prostředí Power Platform. | Dvě generace agentů |
| Skill | Balík instrukcí, skriptů a souborů, který agent načte, až ho potřebuje. | Nové prostředí |
| Hook | Spustí vaše workflow pokaždé, když v agentovi nastane událost, například start relace nebo chyba. | Nové prostředí |
| Memory | Agent si přenáší do dalších konverzací roli, preference a opravy uživatele. | Nové prostředí |
| Topic | Pevný sled otázek, podmínek a zpráv v klasickém prostředí. | Klasické prostředí |
| Knowledge | Zdroje, ze kterých agent odpovídá, například knihovna SharePointu nebo tabulka Dataverse. | Znalosti |
| MCP | Model Context Protocol, standard, kterým server sám nabídne agentovi své nástroje. | Integrační vzory |
| Workflow | Postup s triggerem, akcemi a kroky AI. V klasickém prostředí se jmenuje agent flow. | Integrační vzory |
| Connected agent | Agent, kterého hlavní agent zavolá, když dotaz patří do jeho oblasti. | Multiagentní systémy |
| Trigger | Událost, která spustí agenta bez dotazu uživatele, například nová položka v seznamu. | Autonomie |
| Solution | Balík agentů, workflow a proměnných, který se přenáší mezi prostředími. | Nasazení a evaluace |
| Copilot Credit | Jednotka účtování Copilot Studia, při pay-as-you-go 0,01 USD. | Provoz |
| DLP | Data policies, pravidla, které konektory smějí agenti v prostředí použít. | Provoz |
