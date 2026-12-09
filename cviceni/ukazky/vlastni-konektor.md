# Ukázka lektora: vlastní konektor z popisu OpenAPI

Návod pro samostudium k ukázce v kapitole Integrační vzory. Konektor vzniká v Power Apps a funguje v novém i klasickém prostředí.

## Cíl
Agent **Technik s01** zjistí předpověď počasí ze služby Open-Meteo a podle pravidla Contoso řekne, jestli lze v daném místě a dni
montovat tepelné čerpadlo venku (teplota od −5 °C, vítr do 10 m/s). Místo `s01` pište své číslo.

## Co potřebujete
- Prostředí `Contoso-Dev-s01`, řešení (solution) `ContosoServis_s01` a roli Environment Maker. Nic se nepublikuje.
- Soubor `cviceni/konektor/open-meteo.swagger.json` (OpenAPI 2.0, služba bez klíče, podmínky v `cviceni/konektor/README.md`).
- Agenta `Technik s01`. Když ho nemáte, na stránce **Home** vyberte dlaždici **Agent** a pojmenujte ho.
- Kredity v prostředí pro kartu **Preview** nového prostředí. Bez kreditů použijte klasického agenta, jeho testovací chat se neúčtuje.

## Kroky
1. Na [make.powerapps.com](https://make.powerapps.com) vyberte prostředí `Contoso-Dev-s01`, otevřete **Solutions** > `ContosoServis_s01` > **New** > **Automation** > **Custom connector** > **Import an OpenAPI file**.
2. Název `Contoso Pocasi s01`, vyberte soubor `open-meteo.swagger.json` a **Continue**.
3. Projděte karty: **General** (host `api.open-meteo.com`, základ `/v1`), **Security** (**No authentication**), **Definition** (akce `GetPredpoved` a její popis). Vyberte **Create connector**.
4. Na kartě **Test** vytvořte připojení, zadejte `latitude` 49.59, `longitude` 17.25 a zítřek ve tvaru RRRR-MM-DD a vyberte **Test operation**. Zkouška nestojí kredity.
5. V Copilot Studiu otevřete `Technik s01`, **Build** > **Tools** > **Add a tool**, kartu **Connectors**, vyhledejte `Contoso Pocasi s01` a vyberte **Add**. V klasickém prostředí **Tools** > **Add a tool** a **Add to agent**.
6. Do **Instructions** doplňte text z oddílu Instrukce a uložte.
7. Na kartě **Preview** (klasické: **Test your agent**) se zeptejte na montáž. Při první výzvě **Connection Required** vyberte **Set up connection** a vraťte se do chatu.

## Kontrola
Dotaz „Můžeme zítra od 8 do 16 hodin montovat venku v Olomouci?“: agent odpoví „Ano“, „Ne“, nebo „Jen část dne“, uvede nejnižší teplotu
a nejsilnější vítr shodné s kartou **Test** a zdroj Open-Meteo.com. V activity trace (klasické: Activity map) je volání s datem RRRR-MM-DD.
Na dotaz za dva měsíce agent řekne, že předpověď sahá nejvýš 15 dní od dneška.

Proč skrytý parametr `wind_speed_unit=ms`: bez něj služba vrací vítr v km/h. Pro Olomouc 11. 12. 2026 v 8 hodin to bylo 15,8 km/h, tedy
4,39 m/s (staženo 6. 12. 2026). Agent by km/h porovnal s limitem v m/s a ranní hodiny chybně vyřadil.

## Když to nejde
- **Průvodce soubor odmítne:** soubor je ve verzi OpenAPI 3.0 nebo poškozený. Použijte původní z `cviceni/konektor/`.
- **Konektor v dialogu Add a tool chybí:** zkontrolujte prostředí a obnovte stránku, nebo použijte klasické prostředí.
- **Kód 400:** datum není ve tvaru RRRR-MM-DD, nebo je dál než 15 dní od dneška. **Kód 429:** služba omezuje volání ze společných adres, počkejte minutu.
- **Agent odpoví bez volání:** v instrukcích musí být, že předpověď vždy zjišťuje nástrojem. Dialog hlásí blokování zásadami: vlastní konektory musí povolit správce.

## Instrukce
```
## Počasí pro venkovní montáž
- Když se uživatel ptá, zda lze montovat venku, vždy zjistěte předpověď nástrojem „Předpověď počasí pro montáž“. Počasí nikdy neodhadujte.
- Potřebujete místo a den. Když den chybí, zeptejte se na něj. Souřadnice obce doplňte sám.
- Předpověď sahá nejvýše 15 dní od dneška. Pro pozdější den to uživateli řekněte a nástroj nevolejte.
- Posuzujte jen hodiny od 8 do 16, pokud uživatel neurčí jiné.
- Montáž je možná, když je teplota nejméně −5 °C a vítr nejvýše 10 m/s. Když to platí jen část dne, uveďte, od kterých do kterých hodin.
- Odpovězte nejdřív „Ano“, „Ne“ nebo „Jen část dne“, potom uveďte nejnižší teplotu a nejsilnější vítr. Na konec napište „Zdroj: Open-Meteo.com“.
```

Postup v tenantu nebyl vyzkoušen, vychází z dokumentace: [Create a custom connector from an OpenAPI definition](https://learn.microsoft.com/en-us/connectors/custom-connectors/define-openapi-definition), [Add a tool to an agent](https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/add-tools-custom-agent). Volání služby ověřeno 3. a 6. 12. 2026.
