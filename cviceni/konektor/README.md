# Popis rozhraní pro ukázku lektora: vlastní konektor (`cviceni/ukazky/vlastni-konektor.md`)

`open-meteo.swagger.json` popisuje jednu akci služby Open-Meteo ve formátu OpenAPI 2.0, který přijímá průvodce vlastním konektorem v Power Platform. Postup je v `cviceni/ukazky/vlastni-konektor.md`.

## Co akce dělá
`GetPredpoved` (Předpověď počasí pro montáž) vrátí teplotu v °C a vítr v m/s po hodinách.

| Vstup | Příklad | Kdo ho vyplní |
|---|---|---|
| `latitude`, `longitude` | 49.59, 17.25 (Olomouc) | agent |
| `start_date`, `end_date` | 2026-12-04 | agent, nejvýš 15 dní od dneška (předpověď má 16 dní včetně dneška) |
| `hourly` | `temperature_2m,wind_speed_10m` | skrytá výchozí hodnota |
| `wind_speed_unit` | `ms` | skrytá výchozí hodnota |
| `timezone` | `Europe/Prague` | skrytá výchozí hodnota |

Služba nechce přihlášení ani klíč.

## Zkouška bez Power Platform
Datum nahraďte dnešním.

```
curl "https://api.open-meteo.com/v1/forecast?latitude=49.59&longitude=17.25&start_date=2026-12-04&end_date=2026-12-04&hourly=temperature_2m,wind_speed_10m&wind_speed_unit=ms&timezone=Europe/Prague"
```

Ověřeno 3. 12. 2026: volání vrátilo kód 200, odpověď odpovídá schématu v souboru a soubor prošel validátorem OpenAPI 2.0.

## Podmínky použití
Zdroj: [Terms of Use, Open-Meteo](https://open-meteo.com/en/terms), čteno 3. 12. 2026.

- Bezplatné rozhraní je jen pro **nekomerční** použití. Výukový obsah podmínky dovolují.
- Limity jsou 10 000 volání denně, 5 000 za hodinu a 600 za minutu. Konektory volají službu ze společných adres Microsoftu, takže se může limit vyčerpat i cizím provozem (kód 429).
- Data mají licenci **CC BY 4.0**. V odpovědi nebo v aplikaci uvádějte zdroj Open-Meteo.com.
- Firma, která by konektor nasadila do provozu, potřebuje placený tarif s klíčem API a vlastní adresou. V souboru by se změnil `host` a přibylo by přihlášení klíčem.

Do služby odchází jen souřadnice a datum. Jména a adresy zákazníků do ní neposílejte.
