# Příprava: kontrola prostředí před kurzem

## Cíl
Ověříte, že se přihlásíte do Copilot Studia, pracujete ve správném prostředí Power Platform, máte anglické rozhraní a že nové
prostředí má kredity. Účastník ji projde sám před kurzem.

## Čas
15 minut. Ideálně dva pracovní dny před kurzem, nejpozději ráno 9. 12. v úvodu. Kdo na některém kroku skončí, napíše lektorovi číslo kroku.

## Předpoklady
- pracovní nebo školní účet Microsoft 365 (osobní účet Microsoft ani účet hosta v cizím tenantu nestačí),
- licence Copilot Studio, nebo zkušební licence (ta dovolí stavět a testovat, publikovat ne),
- role **Environment Maker** v prostředí pro kurz,
- aktuální Edge, Chrome, Firefox nebo Safari,
- soubory cvičení stažené do počítače (celá složka `cviceni/`).

Prostředí Power Platform (environment) je místo, kde leží agenti a data. Nové a klasické prostředí Copilot Studia jsou dva způsoby
stavby agenta a oba najdete uvnitř něj. Místo `s01` použijte všude vlastní příponu (`s01` až `s12`).

## Kroky

**Nejdřív prohlížeč.** V nastavení jazyků prohlížeče posuňte **English** na první místo a prohlížeč restartujte. Copilot Studio
zobrazuje rozhraní v jazyce prohlížeče.

1. **Přihlášení.** Otevřete <https://copilotstudio.microsoft.com> a přihlaste se pracovním účtem. Když se nabídne zkušební licence,
   přijměte ji.
2. **Prostředí.** `Copilot Studio › Home › environment switcher › Contoso-Dev-s01`. Přepínač prostředí (environment switcher) je
   v horní liště. Výchozí prostředí firmy pro cvičení nepoužívejte.
3. **Klasické prostředí.** `Copilot Studio › Home › … › Open classic experience`: vlevo dole vyberte tři tečky (**…**) a
   **Open classic experience**. Musí se otevřít seznam agentů. Pak se vraťte na **Home**.
4. **Nové prostředí.** `Copilot Studio › Home › Agent › Instructions › Save`: na **Home** vyberte dlaždici **Agent**, do pole
   s názvem napište `Zkouska s01`, do **Instructions** napište „Odpovídejte jednou větou.“ a vyberte ikonu **Save**.
5. **Zkouška a kredity.** `Copilot Studio › Agent › Preview`: na kartě **Preview** napište „Ahoj“.
   - Přišla odpověď a nad konverzací se ukázal odhad spotřeby (například „12.81 credits“): prostředí má kredity.
   - Objevila se hláška **You need credits to continue**: napište to lektorovi. Laby v novém prostředí pak uděláte v klasické
     variantě, nebo podle ukázky lektora.
6. **SharePoint.** Ověřte, že smíte založit nový web SharePointu (**Create site**). Když ne, vyžádejte si web od správce,
   potřebuje ho Lab 3.
7. **Úklid.** `Copilot Studio › Agents › Zkouska s01 › … › Delete`: na stránce **Agents** vyberte tři tečky u agenta
   `Zkouska s01`, **Delete** a v dialogu **Delete agent** znovu **Delete**. Smazání nejde vrátit.

## Kontrola výsledku
| Krok | Co máte vidět |
|---|---|
| 1 | domovská stránka Copilot Studia anglicky („what do you want to build?“) |
| 2 | v horní liště je vybrané `Contoso-Dev-s01` |
| 3 | seznam agentů v klasickém prostředí |
| 5 | odpověď jednou větou a odhad kreditů v **Preview** |
| 7 | agent `Zkouska s01` v seznamu **Agents** už není |

## Když to nejde
| Co vidíte | Příčina | Oprava |
|---|---|---|
| Registrace zkušební licence se nedokončí | správce vypnul samoobslužnou registraci | požádejte IT o licenci **Copilot Studio User License** |
| Rozhraní je česky | prohlížeč posílá češtinu jako první jazyk | angličtinu posuňte nahoru a stránku obnovte |
| `Contoso-Dev-s01` v přepínači chybí | nemáte v prostředí roli | správce přidá roli **Environment Maker** |
| **Environment type not supported** po výběru dlaždice **Agent** | vybrané je prostředí Dataverse for Teams | přepněte na `Contoso-Dev-s01` |
| **You need credits to continue** | prostředí nemá přidělené kredity | správce je přidělí v `Power Platform admin center › Licensing › Copilot Studio › Manage Copilot Credits` |
| Tlačítko **Publish** nefunguje (později v labech) | zkušební licence publikování nedovolí | použijte variantu labu „bez publikace“ |
| **Unable to delete agent. Try again.** | na agenta něco odkazuje, nebo nemáte právo | odeberte odkaz a zkuste znovu, jinak dejte vědět lektorovi |

## Náklad v kreditech
Jeden dotaz v novém prostředí. Karta Preview v tenantu ICT Pro ukazovala 8. 12. 2026 asi 1 kredit za jednoduchý dotaz a nejvýš 12 kreditů za dotaz s nástroji (Microsoft v přehledu účtování uvádí horní mez 100–300 kreditů na lehkou úlohu). Průběžný odhad za relaci ukazuje
karta **Preview**, konečné číslo **Monitor** po několika hodinách. Klasické prostředí v testovacím chatu kredity neúčtuje.

## Úklid
Krok 7. Jiné komponenty lab nezakládá.

## Řešení
Instrukce zkušebního agenta: `Odpovídejte jednou větou.`

## Zdroje
Microsoft Learn (čteno 3. 12. 2026): Get access to Copilot Studio (requirements-licensing-subscriptions); Languages supported
(authoring-language-support); Work with Power Platform environments (environments-first-run-experience); Access standard harness
agents (agents-experience/switch-experiences); Create a new agent (agents-experience/build-new-agent); Understand estimated credit
usage (agents-experience/billing-credit-understand-display); Enforcement policy (agents-experience/enforcement-policy-credits);
Agents page (agents-experience/agents-page); Manage Copilot Credits and capacity (power-platform/admin).
