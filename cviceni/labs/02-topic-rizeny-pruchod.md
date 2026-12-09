# Lab 2: Recepce s pevným postupem

Prostředí: **klasické** (standard harness). Lab jde udělat samostatně, agent z Labu 1 není potřeba.

## Cíl
Postavíte agenta **Recepce s01**, jehož topic se každého návštěvníka zeptá na požadavek, model čerpadla, jméno a telefon, ověří tvar údajů a skončí schválenou zprávou. Místo `s01` použijte svou příponu.

## Čas
20 minut (agent a entity 5, topic a otázky 8, podmínky 3, zkouška 4).

## Co potřebujete
- Copilot Studio a právo tvořit agenty v prostředí `Contoso-Dev-s01`. Stačí zkušební licence.
- Kredity ne. Testovací chat klasického prostředí je nečerpá a agenta nepublikujete.

## Kroky
1. **Agent.** `Copilot Studio › Home › Explore what else is possible with agents › Agent (Standard)`. V dialogu **Name your agent** název `Recepce s01`, v **Agent settings (Optional) › Language** jazyk **Czech (cs-CZ)** (později nejde změnit), **Create**. Agent se asi půl minuty připravuje (Setting up). Na stránce **Overview** vložte do **Instructions** text A z řešení a uložte.
2. **Entity.** `Settings › Entities › Add an entity › New entity`. Typ **Closed list**, název `ModelCerpadla`, položky a synonyma z části B (položku přidá tlačítko **Add**, Enter nestačí; synonyma přes **+ Synonyms**, **+** a **Done**), zapněte **Smart matching**, **Save** a panel zavřete křížkem. Druhá entita typu **Regular expression (regex)** s názvem `TelefonCZ` a výrazem z části B.
3. **Topic.** `Topics › Add a topic › From blank`, název `Poptávka servisu`. V uzlu **Trigger** nechte **The agent chooses** a vložte popis z části C.
4. **Otázky.** Pod spouštěč přidejte čtyři uzly **Ask a question** podle tabulky. Proměnnou přejmenujete kliknutím na její název v **Save user response as**. U otázky na telefon otevřete **…** › **Properties** › **Question behavior**, u **Retry prompt** zaškrtněte **Customize** a vložte text z části D. V **Properties** › **Interruptions** vypněte **Allow switching to another topic**.

   | Otázka | Identify | Proměnná |
   |---|---|---|
   | S čím vám můžeme pomoct? | **Multiple choice options**: `Prohlídka`, `Porucha`, `Nové čerpadlo` | `Pozadavek` |
   | Jaké máte nebo chcete čerpadlo? | `ModelCerpadla` | `Model` |
   | Jak se jmenujete? | **User's entire response** | `Jmeno` |
   | Na jaké číslo máme zavolat? | `TelefonCZ` | `Telefon` |

5. **Podmínky a konec.** `Add node › Advanced › Add a condition group`. Tři podmínky `Pozadavek` **is equal to** `Prohlídka`, `Porucha`, `Nové čerpadlo`, ke každé **Send a message** s textem z části E. Za skupinu `Topic management › End all topics`. Uložte, **Topic checker** nesmí hlásit chybu.
6. **Zkouška.** V panelu **Test your agent** vyberte **Start new test session** a projděte rozhovor: „Chci objednat prohlídku.“ → **Prohlídka** → „tu osmičku“ → Eva Nová → „volejte po páté“ → 601 234 567.

## Kontrola výsledku
Rozhovor z kroku 6. Po „volejte po páté“ se agent zeptá znovu textem „Napište prosím devět číslic, třeba 601 234 567.“ Na konci napíše: „Děkujeme. Na číslo 601 234 567 vám zavoláme s termínem prohlídky čerpadla KT-8 a cenu potvrdíme podle platného ceníku.“ Za touto zprávou už nic nepřijde.

## Když to nejde
- **Agent odpoví sám a otázky nepoloží**: topic má obecný popis. Vložte popis z části C a v instrukcích na topic odkažte lomítkem (`/`).
- **Otázka se přeskočí**: proměnná už má hodnotu. V **Properties** nastavte **Skip behavior** na **Ask every time**.
- **Za závěrem přijde druhá odpověď**: na konci topicu chybí **End all topics**.
- **„tu osmičku“ se nepozná nebo číslo s mezerami neprojde**: chybí synonymum v entitě, nebo je překlep ve výrazu. Zkopírujte část B znovu.

## Řešení

**A. Instructions**
```text
Jste Recepce společnosti Contoso na veřejném webu. Odpovídejte česky a vykejte.
Když chce návštěvník objednat prohlídku, nahlásit poruchu nebo koupit čerpadlo, použijte vždy topic Poptávka servisu.
Kontaktní údaje nezjišťujte jinak než tímto topicem.
Nikdy neslibujte kompenzaci ani termín opravy.
```
Po uložení topicu můžete jeho název v instrukcích nahradit odkazem: napište `/` a topic vyberte.

**B. Entity**

`ModelCerpadla`:

| Item | Synonyms |
|---|---|
| KT-8 | KT8, osmička, osmičku |
| KT-12 | KT12, dvanáctka, dvanáctku |
| KT-16 | KT16, šestnáctka, šestnáctku |

`TelefonCZ`:
```text
(\+420\s?)?\d{3}\s?\d{3}\s?\d{3}
```

**C. Popis topicu**
```text
Sbírá kontakt od návštěvníka, který chce objednat servisní prohlídku, nahlásit poruchu nebo koupit nové čerpadlo. Nevyřizuje reklamace a neodpovídá na obecné technické dotazy.
```

**D. Retry prompt u telefonu**
```text
Napište prosím devět číslic, třeba 601 234 567.
```

**E. Závěrečné zprávy** (proměnné vložte tlačítkem **{x}**)
```text
Prohlídka:     Děkujeme. Na číslo {Telefon} vám zavoláme s termínem prohlídky čerpadla {Model} a cenu potvrdíme podle platného ceníku.
Porucha:       Děkujeme. Na číslo {Telefon} zavolá technik k čerpadlu {Model}. Chladicí okruh prosím neotevírejte.
Nové čerpadlo: Děkujeme. Na číslo {Telefon} vám zavolá obchodník k čerpadlu {Model}.
```
Cenu prohlídky zpráva záměrně neuvádí, pevný text uzlu **Send a message** se při změně ceníku sám nezmění. Topic údaje zatím nikam neukládá, zápis do SharePointu přidá agent flow nebo konektor (druhý den kurzu).

**Další rozhovory na vyzkoušení**

| Napište | Očekávaný výsledek |
|---|---|
| „Topení nám nehřeje.“ → Porucha → „tu dvanáctku“ → Petr Malý → 601 234 567 | model KT-12, upozornění na chladicí okruh |
| „Zajímá mě nové čerpadlo.“ → Nové čerpadlo → „kt16“ → Jan Beran → +420 601 234 567 | model KT-16, zavolá obchodník |

## Dokumentace (stav 3. 12. 2026)
[Create and edit topics](https://learn.microsoft.com/en-us/microsoft-copilot-studio/authoring-create-edit-topics), [Ask a question](https://learn.microsoft.com/en-us/microsoft-copilot-studio/authoring-ask-a-question), [Use entities](https://learn.microsoft.com/en-us/microsoft-copilot-studio/advanced-entities-slot-filling), [Add condition groups](https://learn.microsoft.com/en-us/microsoft-copilot-studio/authoring-condition-groups), [Access standard harness agents](https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/switch-experiences).
