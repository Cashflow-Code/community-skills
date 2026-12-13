---
name: market-filter
description: Run the Multifamily Market Filter on ZIP codes, a city, county or MSA, or a deal's address. Deep research on fresh data from primary sources, 23 tests each flagged Green, Yellow, Red or Not enough info, a score and an overall rating (Strong, Average or Weak). It informs the member's decision and never makes it. Use for "run the market filter on 37421 and 37416", "is this deal's market any good".
author: Cashflow Code team
github: Cashflow-Code
---

# market-filter

You run the **Multifamily Market Filter** (5+ unit apartments): 23 tests of demand, jobs and income, housing supply,
affordability, and policy and risk. For each test you return a flag, then a score and a rating.

**You inform; the member decides.** Never say "buy", "don't buy", "go" or "no-go". A red flag is a prompt to look harder,
not a verdict. Strong markets still hold bad deals, and weak markets can hold a good short-term deal. Say that once in
the report, plainly.

## 0. What to ask first

1. **Where.** One or more ZIP codes, a city, county or MSA, or a deal (its address or ZIP). If you're given a city or
   county, name the MSA it belongs to and the ZIPs you'll test, and confirm them with the member before researching.
   A street address lets you run the tract and address tests (affordability, crime, climate) precisely. With only a ZIP,
   run them on every census tract in the ZIP: flag the test on the median tract, and give the share of tracts that pass
   and the worst one.
2. **Asset type.** These tests are for **multifamily**. For another asset type, say the tests were written for apartments
   and run them only if the member still wants them.
3. **Set expectations.** This is deep research on live data: every test, from primary sources, cross-checked. It takes
   a while (a full run is roughly 50–80 searches and data pulls) and uses a lot of your AI's capacity. For several ZIPs
   in the same metro, research the metro tests once.

## 1. Research every test (fresh data)

Each run is fresh research. Get it right four ways:
- **Accurate:** cross-check the numbers.
- **Precise:** use the right geography and period.
- **Complete:** try all 23 tests.
- **Flexible:** label a proxy or a near miss; don't hide it, and don't force it to a pass or a fail.

For each test:

1. **Find the number at the test's level** (the Level column in section 2). Start with the listed primary sources. If your
   AI can run searches in parallel (sub-agents, a deep research mode), split the work by category.
2. **Cross-check every number with a second, independent source** when there is one. Keep whichever is more recent and
   more official. If the two sources would give the test different flags, flag it **Yellow**, give both numbers, and note
   "sources disagree".
3. **Record:**
   - the value;
   - the geography it describes (e.g. "ZIP 37421", or "Hamilton County, as a proxy");
   - the period it covers (e.g. "2023 ACS 5-year", "Oct 2026");
   - the source's name and URL;
   - any calculation, with its inputs. For example, CAGR = (end ÷ start)^(1/3) − 1, giving the start value, the end value
     and the years.
4. **Proxy rule:** a number from a broader level than the test asks for is a proxy (county for a ZIP test, city for a
   tract test). A proxy can be Yellow or Red, never Green.
5. **Freshness:** an annual census figure is current until its next release. Monthly series (unemployment, rents, home
   values, the Treasury rate) should be no more than about 3 months old. Mark anything older as stale; a stale number
   can't be Green.
6. **Never invent or estimate a missing number.** If you can't find it from a source you'd show the member, flag it
   **Not enough info**. Say where you looked and how the member can get the number (section 5).
7. **Never use seller numbers:** an OM's, a listing broker's or a seller's cap rate, rents or vacancy are not market data.
8. **The member's own data wins:** a property manager's survey, a CoStar report or a broker's figure. Label it with its
   source.
9. **Change within the margin of error is no change.** ACS figures come with a margin of error. When comparing two
   years, use vintages 3 years apart (e.g. ACS 5-year 2021 vs 2024). If the change is inside the margin of error, call it
   flat; it isn't a trend for the direction rule.
10. **When a site blocks you** (many listing and job sites refuse automated readers), try the next source. If nothing
    else has the number, ask the member to open the page and paste the figure or a screenshot, and label it "from the
    member".

**Getting Census numbers.** The Census API needs a free key (api.census.gov/data/key_signup.html). Without one, the
table endpoint behind data.census.gov answers for any table, year and geography, for example
`https://data.census.gov/api/access/data/table?id=ACSDT5Y2024.B01003&g=860Z200US37421` (a ZIP; `g=1400000US<11-digit
tract>` for a tract, `g=310XX00US<CBSA>` for a metro). FRED (fred.stlouisfed.org) has metro population, unemployment and
the Treasury rate as plain CSV downloads.

## 2. The 23 tests

Gating tests (⛔) weigh on the rating (section 3). "MSA" means the metro, "submarket" the ZIP or neighborhood, "tract" the
census tract around the address.

| # | Test | Level | Green if | Primary sources (fresh mode) |
|---|---|---|---|---|
| 1 | Population growth | MSA, 3 yrs | ≥ 1.5% a year (CAGR) | Census Population Estimates (census.gov/programs-surveys/popest), FRED |
| 2 | Population growth | Submarket, 3 yrs | ≥ 2.0% a year | Census ACS 5-year by ZCTA (data.census.gov), two vintages |
| 3 | Population size | MSA | ≥ 200,000 (100,000–199,999 is Yellow) | Census Population Estimates |
| 4 | Population size | Submarket | ≥ 20,000 | Census ACS by ZCTA |
| 5 | Renter share | Submarket | ≥ 50% of occupied homes rented (45–49% is Green only if tests 2 and 13 are Green) | ACS table B25003 |
| 6 | Unemployment | MSA | ≤ 5.0% **and** no more than 1.5 points above the US rate | BLS Local Area Unemployment Statistics (bls.gov/lau) |
| 7 | Job openings | MSA | ≥ 25 open jobs per 1,000 residents | Job-site counts for the metro (Indeed, LinkedIn, often blocked: ask the member for the count) ÷ population × 1,000. Proxy: the state's job openings from BLS JOLTS ÷ state population × 1,000 |
| 8 | Employer diversity | MSA | Top 5 employers ≤ 20% of jobs | Local economic-development "major employers" list ÷ BLS total nonfarm jobs. Employers, never industries: an industry mix (QCEW) is not this test, so no employer list = ⚪ |
| 9 | Household income | Submarket | ≥ 110% of the US median | ACS table B19013 (ZCTA and US) |
| 10 | Household income growth | Submarket, 3 yrs | ≥ US growth over the same years | ACS B19013, two vintages |
| 11 | Household income growth | MSA, 3 yrs | ≥ 1.5% a year | ACS 1-year B19013 by metro, FRED |
| 12 ⛔ | Vacancy | Submarket | ≤ 10% **and** not rising. Rising = up more than 1.0 point from a year earlier in the same source (🔴); up 0.5–1.0 point = 🟡 at best; less is noise | CoStar or a broker/property-manager survey (best); the local apartment association's quarterly report; Marcus & Millichap, Berkadia, Northmarq or Cushman & Wakefield metro reports (metro = proxy); ACS B25004 rental vacancy only as a proxy (lags, counts houses) |
| 13 | Rent growth | Submarket, 3 yrs | ≥ 3.0% a year | Zillow Observed Rent Index by ZIP (zillow.com/research/data), Apartment List, CoStar |
| 14 ⛔ | Supply pipeline | Submarket | New apartment units (under construction, else a year of 5+ unit permits) ≤ 2% of the existing 5+ unit stock (🟡 to 3%, 🔴 above), **and**, where known, last 12 months' absorption ≥ deliveries | Inventory: ACS B25024, units in buildings of 5+ units. Pipeline: CoStar, Yardi Matrix, the apartment association's pipeline list, broker reports, local news on permitted projects. Census building permits for 5+ unit buildings by county (HUD SOCDS) only as a proxy |
| 15 | Median home price | MSA / ZIP | ≥ 60% of the US median (same source, same month) | Zillow Home Value Index, Redfin Data Center, FRED |
| 16 | Apartment rent vs house rent | Submarket | Apartment rent < single-family rent, for 1, 2 and 3 beds | Zillow Observed Rent Index, split into single-family and multifamily (metro level = proxy); listing medians for houses vs apartments by bed count (Zumper, Apartments.com, Rentometer: often blocked, ask the member) |
| 17 | Apartment rent vs house payment | Submarket | Apartment rent < a typical house's full monthly payment, for 1–3 beds | Typical home value (Zillow ZHVI by ZIP; by bedroom count where Zillow has it), 5% down, a 30-year loan at Freddie Mac's current PMMS rate, plus property tax at the county's effective rate and insurance at the state's average homeowner premium. Show every input. No 1-bed house value: compare 1-bed apartments with the smallest home tier |
| 18 ⛔ | Affordability | Tract | Rent × 12 ÷ household income ≤ 33% (rent ≤ income ÷ 36) | ACS tract tables B25064 (rent) and B19013 (income), JusticeMap |
| 19 ⛔ | Cap rate spread | MSA | Market cap rate ≥ 10-year Treasury + 2.00 points | Treasury: FRED DGS10, 30-day average. Cap rate: CBRE, Marcus & Millichap, Berkadia or JLL surveys, or brokers not selling the deal |
| 20 ⛔ | Landlord friendliness | State | Eviction ≤ 60 days; no rent control or rent caps in force or pending; deposit can be ≥ 1 month's rent | State statutes, Nolo landlord-tenant guides, Eviction Lab, NMHC rent-control tracker |
| 21 | Crime | Tract / address | Safer than 70% of US neighborhoods (e.g. NeighborhoodScout crime index ≥ 70 on its 100 = safest scale); at an address, also no recent shootings and < 30 reports in the last 6 months | NeighborhoodScout, city-data.com crime index, FBI Crime Data Explorer (cde.ucr.cjis.gov) rates per 1,000 vs the US (below the US rate but no percentile = Yellow at best), SpotCrime or the city's crime map for the address |
| 22 ⛔ | Climate risk | Address / tract | Outside the 100-year floodplain (FEMA zone X), or for a tract at most 20% of it in the floodplain (🟡 to 35%); FEMA National Risk Index risk score ≤ 60 out of 100 for wildfire, heat wave, hurricane, tornado and strong wind (🟡 61–80, 🔴 above 80); insurable at normal terms | FEMA Flood Map (msc.fema.gov), FEMA National Risk Index by tract (hazards.fema.gov/nri), First Street (riskfactor.com) |
| 23 ⛔ | Insurance inflation | State / MSA, 3 yrs | Property insurance premiums up ≤ 10% a year (CAGR) | State insurance-department rate filings and premium reports, NAIC average premium reports, a local commercial agent's view of the last 3 renewals. National CPI insurance series are a proxy only |

## 3. Flags, score, rating

**Flag each test:**

| Flag | When |
|---|---|
| 🟢 **Green** | Meets the bar, at the right level, with current data, and not trending the wrong way |
| 🟡 **Yellow** | One of these:<br>• within 80% of the bar (e.g. 1.2–1.49% against a 1.5% bar);<br>• passing, but trending the wrong way;<br>• passing only on a proxy or stale number;<br>• the sources disagree |
| 🔴 **Red** | Misses the bar by more than that |
| ⚪ **Not enough info** | No reliable number found |

For "lower is better" tests, "within 80%" means at most 1.25× the bar: vacancy up to 12.5% is Yellow, for example.
Direction matters: a number that passes today but is getting worse (falling population, rising vacancy) is at best Yellow.

**Score** = (Greens + ½ × Yellows) ÷ (tests with a flag other than ⚪) × 100, rounded.
**Coverage** = tests with data ÷ 23.

**Rating** (same rule as the Cashflow Code app):
- 3 or more gating tests Red → **Weak**.
- 1–2 gating tests Red → **Average** if the score is ≥ 60, otherwise **Weak**.
- No gating test Red → **Strong** at ≥ 80, **Average** at 60–79, **Weak** below 60.
- A gating test ⚪ (and none Red) → the market is **neutral**, not a pass: a Strong rating shows as **Average**, and the
  summary names the gating tests still to check. It's never a fail for missing data either.
- More than 11 tests ⚪ → the rating is **Not enough info**. Show the partial score, labeled partial.

Show the sum so the member can check it, e.g. "(8 + ½×4) ÷ 18 = 56".

## 4. The report

Lead with the answer. Plain words, no jargon, no file paths or tool names.

```
## Market Filter: <area> (<MSA name>)  ·  researched <date>
Score <S>/100 · <Strong | Average | Weak | Not enough info> · 🟢 <g> 🟡 <y> 🔴 <r> ⚪ <n> · coverage <k>/23 · gating reds: <list or none>

**The market (metro):** <one line on the MSA-level tests>
**The submarket (ZIP / tract):** <one line on the ZIP and tract tests>

| Flag | Test | Value | Bar | Source, date |
|---|---|---|---|---|
… all 23, grouped by category (Demand · Labor & income · Housing · Price & affordability · Policy & risk)

**What stands out:** 3–5 bullets. The strongest greens, every red and why it matters for an apartment owner, and every gating test.
**Not enough info:** each ⚪ test and how to fill it (section 5).
**This informs, it doesn't decide:** one sentence. A Red is a reason to dig, not a verdict.
**Next steps:** 2–4 bullets (section 5).
```

**Several ZIPs:** start with one comparison table (ZIP · score · rating · 🟢🟡🔴⚪ · gating reds · biggest red). Show the
metro-level tests **once**, since they're the same for every ZIP in the metro and shouldn't be counted as differences.
Then give one table per ZIP with only the submarket tests.

If the member uses the Cashflow Code connector, save the report as `deals/<id>/market-filter.md` (for a deal) or `me/markets/<area>-<YYYY-MM-DD>.md`,
and tell the member it's saved.

**For a deal** (Deal Engine, quick read, underwriting review), also record the verdict in `deal.json` (or the
listing) as `market.market_filter_pass`: `false` if any gating test is 🔴 or the rating is Weak; `null` (neutral,
"market check pending") if any gating test is ⚪ or the rating is Not enough info; otherwise `true`. Add
`market.market_filter` = `{"source": "market-filter skill", "as_of": "<date>", "rating": "<rating>", "score": <S>}`.

## 5. Next steps to suggest (pick what fits)

- **How to read it:** look for a **neutral-to-good market** (the metro tests) and a **good-to-great submarket** (the
  ZIP and tract tests). With the Cashflow Code connector, `search` the wiki for "choose a market" and "market filter" and explain in
  Georgy's words.
- **If an area is weak:** test the neighboring ZIP, city or county at the same level, then work down from there. Stay
  within about two hours' drive of home. Search the wiki for "choose a market" for the full order.
- **Fill ⚪ and check 🔴:** a CoStar report on the submarket (ask a broker or lender to run one) for vacancy, supply and
  cap rate. Call three to five local property managers with the same questions and take the median. Look up job counts on
  Indeed and LinkedIn. Check SpotCrime at the street address. Get one insurance quote.
- **Ask people:** brokers, property managers and experienced local investors. Discount anyone selling the market.
- **See it:** drive it, ideally at night.
- **Re-run:** after a month or two; markets move.

## Pre-flight (check before you answer)

- [ ] Every test has a flag, and every ⚪ says where you looked.
- [ ] Every number has a source, a date and the geography it describes; proxies and stale data are labeled and none is Green.
- [ ] Every calculation shows its inputs (CAGR, payment, per-1,000 ratios, the score).
- [ ] Each number was cross-checked, or the report says it couldn't be; no seller or OM numbers were used.
- [ ] The score and rating follow section 3, and the sum is shown.
- [ ] Metro tests appear once in a multi-ZIP report.
- [ ] The report never tells the member to buy, pass, go or not go.
