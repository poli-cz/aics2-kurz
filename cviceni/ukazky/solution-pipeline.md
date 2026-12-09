# Ukázka lektora: přenos agenta v solution

Návod pro samostudium k ukázce v kapitole Nasazení a evaluace. Postup je stejný v klasickém i novém prostředí.

## Cíl
Přenesete agenta **Technik s01 klasik** z `Contoso-Dev-s01` do `Contoso-Test-s01` jako managed solution. Cíl dostane vlastní hodnotu proměnné a vlastní připojení. Místo `s01` pište své číslo.

## Co potřebujete
- Libovolného vlastního agenta, třeba `Technik s01 klasik` z Labu 7.
- Dvě prostředí s Dataverse a roli **System Customizer** nebo vyšší v obou. Bez druhého prostředí skončete staženým souborem.
- Pro pipeline navíc cíl jako **managed environment** s licencí. Když si nejste jistí, použijte ruční export (krok 4B). Výchozí prostředí tenantu cílem být nemůže.

## Kroky
1. **Solution.** V Copilot Studiu vyberte vlevo **…** > **Solutions** > **New solution**. Název `TechnikPrenos_s01`, vydavatel **Contoso** s předponou `cts`.
2. **Agent a závislosti.** **Add existing** > **Agent** > **Agent**, vyberte agenta. U něj **⋮** > **Advanced** > **Add required objects**.
3. **Proměnná.** **New** > **More** > **Environment variable**, název `KontaktServisu`, typ **Text**, **Current Value** `test@contoso.example`. Proměnnou znovu otevřete a u **Current Value** vyberte **…** > **Remove from this solution**. Import se pak na hodnotu zeptá.
4. **Přenos.**
   - **A, pipeline:** v solution **Pipelines** > **Create pipeline**, cíl `Contoso-Test-s01`. U cíle **Deploy here** > **Now** > **Next**, doplňte připojení a `servis@contoso.example`, **Deploy**.
   - **B, ruční export:** **Export solution** > **Publish all changes** > **Next**, **Export as** **Managed** > **Export** a **Download**. V cílovém prostředí **Solutions** > **Import solution** > **Browse**, doplňte připojení a hodnotu, **Import**.
5. **V cíli.** Otevřete agenta ze solution, znovu nastavte ověřování (**Settings**, část **Security**), kanály a sdílení. Položte jednu kontrolní otázku v testovacím chatu.

## Kontrola
Solution je v cíli v seznamu **Managed**. `KontaktServisu` má v Devu `test@contoso.example` a v Testu `servis@contoso.example`. Agent odpoví na „Kolik stojí servisní prohlídka KT-12?“ stejně jako v Devu (2 490 Kč).

## Když to nejde
- **Import hlásí chybějící součást:** v Devu znovu **Add required objects**, zvyšte verzi a exportujte znovu.
- **Import se na hodnotu nezeptá:** aktuální hodnota cestovala v balíčku. Použijte **Remove from this solution**.
- **Managed solution nejde importovat:** v cíli je původní unmanaged solution. Vyberte jiné prostředí.
- **Pipeline nenabízí cíl:** cíl není managed environment nebo chybí licence. Použijte ruční export.

## Pro zájemce: totéž z příkazové řádky
Power Platform CLI (`pac`), PowerShell. ID prostředí najdete v Power Platform admin center.

```powershell
pac auth create --environment <id Contoso-Dev-s01>
pac solution export --name TechnikPrenos_s01 --path .\TechnikPrenos_s01.zip --managed
pac solution create-settings --solution-zip .\TechnikPrenos_s01.zip --settings-file .\test.json
# do test.json doplňte připojení a servis@contoso.example
pac solution import --path .\TechnikPrenos_s01.zip --environment <id Contoso-Test-s01> --settings-file .\test.json
```

Dokumentace Microsoft Learn (3. 12. 2026), postup není vyzkoušený v tenantu:
[Export and import agents using solutions](https://learn.microsoft.com/en-us/microsoft-copilot-studio/authoring-solutions-import-export),
[Use environment variables in Power Platform solutions](https://learn.microsoft.com/en-us/power-apps/maker/data-platform/environmentvariables),
[Overview of pipelines in Power Platform](https://learn.microsoft.com/en-us/power-platform/alm/pipelines),
[Power Platform CLI: solution](https://learn.microsoft.com/en-us/power-platform/developer/cli/reference/solution).
