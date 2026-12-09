# Ukázka lektora: stav úlohy v Dataverse (stav mimo historii)

Návod pro samostudium k ukázce v kapitole Principy (slide „Stav mimo historii“). Prostředí **nové**. Ověřeno v tenantu 8. 12. 2026.

## Cíl
Agent **Dispečer s01** zapíše stav servisní zakázky do Dataverse a v nové konverzaci, kde žádnou historii nemá, ho z Dataverse
přečte a aktualizuje. Uvidíte, že trvalý stav úlohy patří do dat, ne do historie konverzace. Místo `s01` pište své číslo.

## Co potřebujete
- Prostředí s Dataverse a kredity. Vlastní tabulku zakládat nemusíte: použijeme standardní tabulku **Tasks** (Úkoly),
  kterou smí zapisovat každý uživatel. Ve výchozím prostředí firmy často nemáte právo zakládat tabulky, Tasks ale ano.

## Kroky
1. `Home › Agent`, název `Dispečer s01`. V pravém panelu odeberte **Work IQ** a **Search all websites**.
2. Do **Instructions** vložte text z oddílu Instrukce a uložte (**Save**).
3. `Tools › Add a tool`, hledejte postupně a přidejte akce konektoru **Microsoft Dataverse**:
   **Add a new row to selected environment**, **List rows from selected environment**, **Update a row in selected environment**.
4. U každé akce klikněte na její čip v panelu Tools (**Tool details**). **Environment** přepněte z **Fill with AI** na **Custom**
   a vyberte **(Current)**, **Table name** na **Custom** a vyberte **Tasks**. **Done**. Agent pak prostředí ani tabulku nehádá.
5. **Save**, karta **Preview**, **Debug mode** zapnutý.
6. Napište: „Nová zakázka: KT-12 u Petra Malého svítí E21. Technik objednán na 12. 12. 2026, dál je potřeba objednat ventilátor.“
7. **New chat** (historie je pryč) a zeptejte se: „Jaký je stav zakázky Petra Malého a co je další krok?“
8. Napište: „Ventilátor je vyměněný, zakázka Petra Malého je hotová.“

## Kontrola
- Krok 6: trace „Used tool: Get table metadata based on environment“ a „Used tool: Add a new row to selected environment“,
  odpověď „Založil jsem zakázku KT-12 u Petra Malého: stav objednáno, chyba E21, technik objednán na 12. 12. 2026…
  Zdroj: Dataverse, úkol Servis KT-12 Petr Malý“.
- Krok 7 (nová konverzace): trace „List rows from selected environment“, odpověď se stavem **objednáno**, E21, 12. 12. 2026
  a dalším krokem **objednat ventilátor**. Agent to nemůže vědět z historie, přečetl to z Dataverse.
- Krok 8: stav **hotovo**, žádný nový úkol nevznikl.
- Spotřeba v tenantu 8. 12.: zápis 11,8 kreditu, čtení 7,9 kreditu za relaci.

## Co říct
- Historie konverzace je krátkodobá a patří jednomu uživateli. Stav úlohy, na kterém se střídá víc lidí nebo běhů, patří do dat.
- Memory (preview) v novém prostředí si pamatuje preference **uživatele**, ne stav **zakázky**. To je rozdíl, na který se ptají.
- V klasickém prostředí totéž: konektor Dataverse jako nástroj, nebo topic s akcí, a globální proměnná jen na dobu relace.

## Instrukce
```text
# Role
Jste Dispečer, interní agent servisu Contoso. Evidujete servisní zakázky na tepelná čerpadla a jejich stav.

# Kde je stav
- Stav každé zakázky držíte v Dataverse v tabulce Úkoly (Tasks), ne v paměti konverzace. Jeden úkol = jedna zakázka.
- Předmět úkolu pište ve tvaru „Servis <model> <zákazník>“, například „Servis KT-12 Petr Malý“.
- Do popisu pište stav ve tvaru: Stav: <nová / objednáno / hotovo>. Kód: <kód chyby>. Termín: <datum>. Další krok: <co má kdo udělat>.

# Postup
1. Když uživatel hlásí novou zakázku, založte nový úkol nástrojem pro přidání řádku a potvrďte, co jste zapsal.
2. Když se ptá na stav, vždy ho načtěte z Dataverse nástrojem pro výpis řádků (filtr podle předmětu). Nikdy neodpovídejte z paměti.
3. Když se stav mění, úkol aktualizujte, nezakládejte druhý.

# Odpověď
- Česky, vykejte, nejvýš tři věty. Na konec uveďte „Zdroj: Dataverse, úkol <předmět>“.
```

## Úklid
Agenta smažte. Úkol „Servis KT-12 Petr Malý“ najdete v Dataverse (Power Apps › Tables › Task › Data) nebo v Outlooku/Dynamics jako
úkol vlastníka připojení; smažte ho tam.
