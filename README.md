More than 87,000 people have been recorded dead or missing on migration routes since 2014. In 2024, the deadliest year recorded, it was 9,200, or 25 people a day. This dataset lists every incident recorded by the UN's International Organization for Migration (IOM), with its date, place, route, cause and the number of people, up to 18 December 2026. The figures are minimum counts: many deaths are never recorded.

## What stands out

- **2024 was the deadliest year recorded**, with 9,200 people dead or missing. For 2025 the count is 7,900, though IOM [said in April 2026](https://www.euronews.com/2026/04/21/almost-8000-people-died-or-disappeared-on-migration-routes-in-2025-iom-says) that far fewer people travelled north through Central America after US border changes, and that aid cuts and less information from the US and Mexico also affected the count.
- **The Central Mediterranean accounts for almost a third of the total**: 27,000 people since 2014, with the worst year in 2016. On 18 April 2015 a single shipwreck south of Lampedusa left 750 people recorded dead and 272 missing, the largest loss of life in the records.
- **More than half are recorded as drowned**: nearly 50,000 people, and drowning is the main cause in every year.
- **Four in ten are missing, presumed dead**: 36,900 people, most of them lost at sea.

## Data

- `data/incidents.csv`: 23,900 entries for 23,000 incidents, with place, coordinates, route, dead, missing, survivors, sex, children, cause, origin and links to sources. IOM's free-text notes on who reported each incident are left out, because some name private people. An incident can have several entries, for example one per nationality.
- `data/yearly-totals.csv`: people dead and missing each year.
- `data/yearly-by-route.csv`, `data/yearly-by-region.csv` and `data/yearly-by-cause.csv`: the same totals split by route, region and cause.

## Caveats

- **Coverage varies by route and year**, so a rise can mean more deaths, better recording or both. Between Afghanistan and Iran, for example, almost every entry comes from one IOM office.
- **2026 is unfinished**, and recent months rise as reports arrive.
- **Dates are approximate.** Some entries cover a longer period or are totals for an area, such as 750 people in the Bay of Bengal entered on 31 December 2014. Yearly totals are safer than monthly ones.
- **48 entries, with 92 people, are identical to another entry.** Some are probably entered twice, others are separate people. They are marked, and counted as IOM publishes them.
- **Not meant to be included**, though a few entries are: deaths in detention, in refugee camps, after deportation or after settling in a new country, and people displaced within their own country.

## Source and licence

IOM Missing Migrants Project, [Missing Migrants Project Data](https://data.humdata.org/dataset/missing-migrants-project-data) on the Humanitarian Data Exchange, retrieved 22 December 2026. Licence: [Creative Commons Attribution for Intergovernmental Organisations (CC BY-IGO)](https://creativecommons.org/licenses/by/3.0/igo/legalcode). Credit IOM's [Missing Migrants Project](https://missingmigrants.iom.int/). DataHub tidied the text, numbered the entries and calculated the yearly totals; IOM has not endorsed this version.

## Upkeep

Updated monthly from IOM's file, which is refreshed about once a week. IOM also revises earlier years. The figures on this page are from the file of 22 December 2026.
