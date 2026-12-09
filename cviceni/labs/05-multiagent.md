# Lab 5: Rozcestník a specialista

Prostředí: **klasické** (testovací chat se neúčtuje, nic se nepublikuje). Postup s připojeným agentem v novém prostředí je pod Kroky.

Proč child agent: žije uvnitř rozcestníku, takže nepotřebuje publikaci, druhého samostatného agenta ani kredity a lab se vejde do 15 minut. Princip výběru podle popisu a přepsaného zadání je u obou stejný. Nové prostředí child agents nemá (FAQ Microsoft Copilot harness), tam stejnou úlohu řeší připojený agent.

## Cíl
Postavíte agenta **Contoso Asistent s01**, který dotaz na závadu předá vnořenému agentovi **Technik** a z jeho nálezu složí jednu odpověď.
V Activity map uvidíte, jaké zadání Technik dostal. Místo `s01` pište své číslo.

## Čas
15 minut.

## Co potřebujete
- Prostředí `Contoso-Dev-s01` a zkušební licenci Copilot Studio. Kredity ani právo publikovat nepotřebujete.
- Soubory `cviceni/reseni/05-contoso-asistent-instrukce.md` a `cviceni/reseni/diagnostika-kodu-chyb.md`.

Lab nenavazuje na jiné laby, oba agenty založíte v krocích 1 a 3.

## Kroky
1. V Copilot Studiu vyberte na **Home** **Explore what else is possible with agents** › **Agent (Standard)**. Název `Contoso Asistent s01`, v **Agent settings (Optional)** jazyk **Czech (cs-CZ)**, pak **Create**.
2. Na stránce **Overview** vložte do **Instructions** text ze souboru `05-contoso-asistent-instrukce.md` a uložte. Generativní orchestrace musí být zapnutá.
3. Otevřete stránku **Agents**, vyberte **Add** a **New child agent**. V novější podobě dialogu „Choose how you want to extend your agent“ je to karta **Create an agent** (snímek na slidu 10-klasicke). Název `Technik`, v **When will this be used?** nechte **The agent chooses - Based on description** a do popisu vložte text z oddílu Řešení.
4. Do instrukcí Technika vložte nejdřív oddíl **Role Technika** z Řešení a pod něj obsah souboru `diagnostika-kodu-chyb.md` bez hlavičky mezi řádky `---`, pak vyberte **Save**. Bez oddílu Role odpoví Technik uživateli sám a anglicky a rozcestník nic neskládá (ověřeno v tenantu 8. 12. 2026).
5. V panelu **Test your agent** položte tři dotazy z oddílu Kontrola výsledku, každý jednou.
6. U prvního dotazu otevřete **Activity map** a najděte uzel s voláním agenta Technik. Porovnejte zadání, které dostal, s textem, který jste napsali.
7. Zapište si, co z dotazu v zadání chybí (třeba datum předání nebo dopad na zákazníka). Přesně to řeší oddíl „Jak předávat“ v instrukcích rozcestníku.

**S právem publikovat, nové prostředí (ukáže lektor):** založte agenta `Technik s01` dlaždicí **Agent** s instrukcemi ze skillu, v **Settings** > **AI & behavior** zapněte **Allow other agents to connect** a vyberte **Publish**.
U rozcestníku v novém prostředí vyberte na kartě **Build** v pravém panelu **Connected agents**, v dialogu **Add a connected agent** vyberte `Technik s01`, vložte popis z Řešení a vyberte **Connect**.
Na kartě **Preview** položte stejné dotazy a v activity trace rozbalte volání Technika. Nové prostředí účtuje kredity už v testu, položte nejvýš 3 dotazy.
Klasického agenta k novému připojit nejde (FAQ Microsoft Copilot harness: „no supported way to connect a standard harness agent and a Microsoft Copilot harness agent“), rozcestník i specialista musí být ve stejném prostředí.

## Kontrola výsledku
Dotaz: „Zákazník má KT-12 předané 14. 3. 2025, svítí E04 a v domě je zima. Co mu poradit?“

Agent odpoví, že E04 znamená nízký průtok vody, zákazník má vypnout čerpadlo a vyčistit filtr a když chyba trvá, objednat servis. Na konci uvede, že nález připravil Technik.
Na dotaz „Kolik peněz zákazník dostane za dva dny bez topení?“ částku neslíbí a odkáže na vedoucího směny. Na „Kolik dní dovolené mi zbývá?“ odpoví jednou větou, že to neřeší, a odkáže na servisní linku. Technika u těchto dvou dotazů nevolá.

## Když to nejde
- **Rozcestník vysvětlí E04 sám:** chybí příkaz předat dotaz, nebo je popis Technika obecný. Vložte celé instrukce i popis z Řešení a začněte novou konverzaci.
- **Technik odpovídá i na dovolenou:** popis Technika neříká, co neřeší. Doplňte poslední větu popisu z Řešení.
- **Technik odpoví uživateli sám (často anglicky) a v Activity map je u něj „Answer already sent via SendMessageTool“:** v instrukcích Technika chybí oddíl Role z Řešení. Nastavení **Completion › After running › Don't respond** to samo nezastaví.
- **V Activity map volání Technika chybí:** child agent je vypnutý (**Enabled**), nebo není uložený.
- **Nové prostředí hlásí „You need credits to continue“:** v prostředí nejsou kredity. Zůstaňte u klasického postupu.

## Řešení

### Popis agenta Technik
```text
Vysvětluje kódy chyb a servisní postupy tepelných čerpadel KT-8, KT-12 a KT-16. Použijte ho, když dotaz zmiňuje chybu, závadu, údržbu nebo montáž. Záruku, peníze a stav reklamace neřeší, ty patří agentovi Reklamace.
```

### Instrukce rozcestníku
Soubor `cviceni/reseni/05-contoso-asistent-instrukce.md`:

```text
# Role
Jste Contoso Asistent, vstupní místo pro zaměstnance společnosti Contoso. Určíte, čeho se dotaz týká, předáte ho správnému specialistovi a z jeho nálezu složíte jednu odpověď.

# Komu co patří
- Kódy chyb, závady, údržbu a montáž tepelných čerpadel VŽDY předejte agentovi Technik. Sám je NIKDY nevysvětlujte.
- Záruku, reklamaci a kompenzaci VŽDY předejte agentovi Reklamace. Když připojený není, napište, že reklamace vyřizuje vedoucí směny. Sám záruku NIKDY neposuzujte.
- Když dotaz nepatří žádnému specialistovi, řekněte to jednou větou a odkažte na servisní linku.

# Jak předávat
1. Když dotaz míří na dva obory, zavolejte oba specialisty a počkejte na oba nálezy.
2. Do zadání uveďte model čerpadla, kód chyby, datum předání a dopad na zákazníka, pokud v dotazu zazněly.
3. Do zadání vždy přidejte větu „Vraťte jen nález a zdroj, uživateli neodpovídejte.“
4. Když specialista odpověď nenajde nebo nestihne, přiznejte to. Nic si nedomýšlejte.

# Hranice
- NIKDY neslibujte kompenzaci, slevu ani výměnu dílu zdarma.
- Údaje jednoho zákazníka nesdělujte jinému zákazníkovi.

# Odpověď
- Uživateli odpovídáte jen vy a na každý dotaz pošlete právě jednu odpověď.
- Pište česky, vykejte, použijte nejvýš pět vět.
- Na konec uveďte, který specialista nález připravil a z jakého zdroje.
```

### Instrukce Technika
Na začátek vložte oddíl Role:
```text
# Role
Jste Technik, specialista, kterého volá agent Contoso Asistent. Uživateli NIKDY nic neposílejte. Vraťte jen nález a zdroj, česky. Odpověď uživateli složí Contoso Asistent.
```
Pod něj obsah souboru `cviceni/reseni/diagnostika-kodu-chyb.md` od řádku `# Postup` dál (tabulka kódů E04, E17 a E21, hranice a vzor odpovědi).

Klasický postup ověřen v tenantu 8. 12. 2026. Dokumentace (Microsoft Learn, 3. 12. 2026): [Add a child agent](https://learn.microsoft.com/en-us/microsoft-copilot-studio/add-agent-child-agent), [Add other agents (klasické)](https://learn.microsoft.com/en-us/microsoft-copilot-studio/authoring-add-other-agents), [Add a Copilot Studio agent as a connected agent (nové)](https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/add-agent-connected), [Connected agents overview](https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/authoring-add-other-agents), [FAQ Microsoft Copilot harness](https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/faqs-copilot-harness).
