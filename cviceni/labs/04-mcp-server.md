# Lab 4: MCP server Microsoft Learn

Prostředí: **klasické** (testovací chat se neúčtuje). Stejné kroky jdou i v novém prostředí, viz poznámka pod Kroky.

## Cíl
Cvičný agent **IT podpora s01** odpovídá správcům Microsoft 365 z aktuální dokumentace Microsoftu a přidá odkaz na článek.
Uvidíte, že nástroje dodává server MCP (Model Context Protocol) sám, a nepotřebný nástroj vypnete. Místo `s01` pište své číslo.

## Čas
12 minut.

## Co potřebujete
- Prostředí `Contoso-Dev-s01` a zkušební licenci Copilot Studio. Nic se nepublikuje, kredity nepotřebujete.
- Zásady organizace (data policy) musí MCP servery dovolit.
- Adresu serveru `https://learn.microsoft.com/api/mcp`. Server je veřejný, zdarma a bez přihlášení.

Lab nenavazuje na jiné laby, agenta založíte v kroku 1.

## Kroky
1. V Copilot Studiu vyberte na **Home** **Explore what else is possible with agents** › **Agent (Standard)**. Název `IT podpora s01`, v **Agent settings (Optional)** jazyk **Czech (cs-CZ)**, pak **Create**.
2. Na stránce **Overview** vložte do **Instructions** text z oddílu Řešení a uložte. Generativní orchestrace musí být zapnutá.
3. Otevřete **Tools** > **Add a tool** a v části **Create new** vyberte **Model Context Protocol**.
4. Vyplňte **Server name**, **Server description** a **Server URL** z oddílu Řešení, přihlášení nechte **None** a vyberte **Create**.
5. V dialogu **Add tool** u **Connection** vyberte **Not connected** › **Create new connection** › **Create** a pak **Add and configure**. V detailu serveru (sekce **Tools**) mají být tři nástroje.
6. V detailu serveru vypněte **Allow all** (přepínač bez popisku v záhlaví tabulky Tools, popisek se ukáže po najetí myší), uložte **Save** a nechte zapnuté jen `microsoft_docs_search` a `microsoft_docs_fetch`. Nástroje, které provozovatel přidá později, pak přijdou vypnuté.
7. V testovacím chatu (panel **Test your agent**) položte dotaz z oddílu Kontrola výsledku a sledujte **Activity map**. Activity map jen ukazuje průběh: najděte v ní `microsoft_docs_search` a hodnotu `query`, kterou agent poslal.

V novém prostředí: na kartě **Build** vyberte **Tools**, v dialogu **Add a tool** vedle hledání **Add** > **Model Context Protocol (MCP)**, vyplňte **Name**, **Description**, **Server URL**, **Authentication** a vyberte **Add** a **Save**. Volání najdete na kartě **Preview** v activity trace. Nové prostředí účtuje kredity už v testu, položte nejvýš 3 dotazy.

## Kontrola výsledku
Dotaz: „Kde se v Power Platform blokuje konektor pro agenty?“

Agent odpoví postupem přes **data policy** v Power Platform admin center a přidá odkaz na článek Configure data policies for agents na learn.microsoft.com.
Na dotaz „Co znamená kód chyby E04 na KT-12?“ server nevolá a odkáže na agenta Technik.

## Když to nejde
- **Server se nepřipojí:** adresa musí být celá, včetně `/api/mcp`. Kód 405 v prohlížeči je v pořádku, server odpovídá jen klientům MCP.
- **Přidání blokují zásady:** data policy zakazuje MCP servery. Sledujte lektora.
- **Agent odpoví bez nástroje:** zapněte generativní orchestraci a vložte popis serveru i instrukce z oddílu Řešení.
- **Chyba po několika dotazech:** veřejný server omezuje počet volání, počkejte minutu.

## Řešení
| Pole | Hodnota |
|---|---|
| Server name | `Microsoft Learn` |
| Server description | `Vyhledává a čte aktuální dokumentaci Microsoftu. Použijte na dotazy o nastavení a funkcích Microsoft 365, Power Platform, Copilot Studia a Azure. Nepoužívejte na tepelná čerpadla a interní pravidla Contoso.` |
| Server URL | `https://learn.microsoft.com/api/mcp` |
| Authentication | `None` |

Instrukce agenta:

```
Pomáháte správcům Microsoft 365 ve firmě Contoso s dotazy na produkty Microsoftu.
Odpovídejte z nástrojů serveru Microsoft Learn a na konec odpovědi přidejte odkaz na článek.
Na tepelná čerpadla, kódy chyb a interní pravidla Contoso neodpovídejte a odkažte na agenta Technik.
Do hledání nikdy neposílejte jména zákazníků, údaje z reklamací ani jiné osobní údaje.
```

Nástroje serveru (ověřeno 6. 12. 2026): `microsoft_docs_search`, `microsoft_docs_fetch`, `microsoft_code_sample_search`.
Pořadí výsledků se mění: 6. 12. 2026 byl na podobný dotaz první článek o telemetrii a článek o data policy druhý. Agent má vybrat ten, který na dotaz odpovídá.

### Pro zájemce: zeptejte se serveru sami
Stejné zprávy JSON-RPC ukazují slidy „Jak se agent připojí k MCP serveru“ a „Volání nástroje přes MCP“. Příkazy pro Bash, bez agenta a bez kreditů (ověřeno 6. 12. 2026):

```
U=https://learn.microsoft.com/api/mcp
H='-H Content-Type:application/json -H Accept:application/json,text/event-stream'
# 1. initialize; ze záhlaví odpovědi si opište mcp-session-id
curl -s -D - $U $H -d '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-06-18","capabilities":{},"clientInfo":{"name":"lab4","version":"1.0"}}}'
S=<hodnota mcp-session-id>
# 2. oznámení; server vrátí HTTP 202 bez těla
curl -s $U $H -H "mcp-session-id: $S" -d '{"jsonrpc":"2.0","method":"notifications/initialized"}'
# 3. seznam nástrojů
curl -s $U $H -H "mcp-session-id: $S" -d '{"jsonrpc":"2.0","id":2,"method":"tools/list","params":{}}'
# 4. volání nástroje
curl -s $U $H -H "mcp-session-id: $S" -d '{"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"microsoft_docs_search","arguments":{"query":"Copilot Studio data policy block connector"}}}'
```

Klasický postup ověřen v tenantu 8. 12. 2026. Dokumentace: [Connect your agent to an existing MCP server (klasické)](https://learn.microsoft.com/en-us/microsoft-copilot-studio/mcp-add-existing-server-to-agent), [Add components to an MCP server (Allow all)](https://learn.microsoft.com/en-us/microsoft-copilot-studio/mcp-add-components-to-agent), [Add an MCP server (nové prostředí)](https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/tools-add-mcp-server), [Microsoft Learn MCP Server](https://learn.microsoft.com/en-us/training/support/mcp).
