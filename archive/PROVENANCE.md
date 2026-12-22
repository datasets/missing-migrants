# Provenance

Retrieved 22 December 2026 with User-Agent `DataHub (+https://datahub.io)`.

| File | URL | SHA-256 | In git |
|---|---|---|---|
| iom-missing-migrants-project-data.csv | https://data.humdata.org/dataset/fc59785a-31d2-4018-aac7-6b9f619ae8ec/resource/99078436-9c4a-473b-a073-428304a9cf8a/download/iom-missing-migrants-project-data.csv | 8dc8e8253721e902020781cda5836cd7b5dc105906e7817011d185b0227e324e | no (7.5 MB) |
| package_show.json | https://data.humdata.org/api/3/action/package_show?id=missing-migrants-project-data | be8539830153e705b86af4ec864a64685aafb496b724a60b41a4ba7f262c623c | yes |

`scripts/build.py` finds the file's address through the API and saves the raw file it used here.

## Terms

The HDX record, published by the organisation "IOM Missing Migrants Project", gives (see package_show.json):

- license_id: "cc-by-igo"
- license_title: "Creative Commons Attribution for Intergovernmental Organisations (CC BY-IGO)"
- license_url: "http://creativecommons.org/licenses/by/3.0/igo/legalcode"

The API marks it "isopen": false; that is HDX's own flag. The HDX web page answered scripts with HTTP 202 (a browser check), so the terms were read from the API record.

## Definitions

Dead, missing (presumed dead), dates and the five source-quality levels follow the UN metadata for SDG indicator 10.7.3, which uses these data: https://worldbank.github.io/sdg-metadata/metadata/en/10-7-3. What is counted and excluded is from the notes in package_show.json. IOM's own site refuses scripts and was not used.

IOM's warning about 2025 (aid cuts, less information from the US and Mexico) and its published totals of 7,904 for 2025 and 9,200 for 2024 were read in https://www.euronews.com/2026/04/21/almost-8000-people-died-or-disappeared-on-migration-routes-in-2025-iom-says.

## Numbers in the source

- One value, the total for 2015.MMP00108 (the shipwreck of 18 April 2015), is written "1,022" with a comma. Read as text it drops out and every total is 1,022 too low.
- Dead plus missing equals the total in every entry.
- Negative "missing" values move people from missing to dead within an incident when bodies are found later.
- The HDX caveat says 331 deaths have no known month: 88 on the US-Mexico border and 243 in the Bay of Bengal. They are in the file with a placeholder date.
