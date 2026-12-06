# HomeStats for Claude

Published U.S. housing figures from HomeStats for states, metros, counties, cities and ZIP codes: home values, rents, listings, affordability, ownership costs, hazards, jobs, mortgage rates, rankings and calculators.

## Install

In Claude Code:

```
/plugin install homestats --marketplace jaw-cloud2/ai-plugins
```

## What this plugin contains

- A connection to the HomeStats MCP server at https://homestats.app/mcp, run by J.A. Watte on its own website. This is the same server as the HomeStats connector in the Claude directory.
- One skill, `housing-figures`, that tells Claude when to use these tools and the rules for answering (for example, quoting published prices with their source link).

It contains no hooks, scripts, local programs or package installs. Nothing runs on your computer.

## Tools

Every tool is read-only (readOnlyHint true, destructiveHint false).

### `list_states`: List the states

Every state and DC with its slug, HomeStats score and label, the refresh date and each state page.

### `get_state_stats`: Housing figures for one state

One state's HomeStats score and Zillow rent index (ZORI) with its date, and the state page link.

### `find_place`: Find a place

The matching state, metro, county, city or ZIP code with its level, slug, state and page link; "ambiguous" with the list, or "not_found".

### `get_market_snapshot`: Market figures for a place

Zillow home value and rent indexes, Realtor.com listing figures, the FHFA house price index and the HomeStats score where the place publishes them, each with its date and source, and up to 60 months of index history.

### `get_affordability`: Affordability figures for a place

Median household income, renter cost burden, HUD fair market rents, Zillow indexes, the ACS median home value, occupation wages, state ranks and the national mortgage rates, with links to the page and the affordability calculator.

### `get_ownership_costs`: Cost of owning and living, by state

Property tax rate, home, auto and flood insurance, electricity, natural gas, water, groceries, health premiums, childcare, internet, phone, income tax, the cost-of-living index, trade wages and typical home size, with source, vintage, rank and history.

### `get_hazards_and_safety`: Hazards, climate and crime

FEMA National Risk Index ratings, NFIP flood insurance, FEMA disaster declarations, NOAA storm events, climate normals, EPA drinking-water violations and FBI crime rates.

### `get_people_and_jobs`: People, migration and jobs

Population, income, ownership and vacancy (Census ACS), IRS migration flows, movers, unemployment (BLS), building permits, and occupation wages and AI exposure.

### `get_national_overview`: National housing and mortgage figures

Freddie Mac 30- and 15-year mortgage rates, the 10-year Treasury yield, the Zillow national index, existing-home sales, FHFA, housing starts, delinquency, unemployment, CPI, materials costs and the national score, with up to 120 months of history.

### `compare_places`: Compare places side by side

The same published figures for 2 to 5 places of one level, one row per place with its page link.

### `rank_states`: Rank the states by one figure

The 50 states and DC ranked by one published figure (score, income, cost of living, insurance, rents, home values, listings, permits, unemployment, house price change or hazard risk), with value, state page, date and source.

### `get_ranking_page`: A published ranking table

One of the 42 HomeStats ranking pages: title, headline figures, ranked tables with column names and the Method text; a state's own row on request.

### `search_site`: Search homestats.app pages

Up to 10 topic and ranking pages, calculators, articles, glossary terms or FAQ answers, with title, link, section, description and date.

### `get_sources_and_freshness`: Data sources and freshness

When HomeStats last refreshed its data, the period its market data runs through, the refresh schedule, coverage, every source with its link, the reuse terms, the score scale and the contact page.

### `calculate_take_home_pay`: Take-home pay estimate

The site's take-home pay estimate for yearly wages in one state: federal income tax, Social Security and Medicare, state and local income tax and take-home pay, with the method.

### `estimate_electric_bill`: Electric bill estimate for a ZIP code

The site's electric rate calculator for one ZIP code: the utilities, each one's average price per kWh (EIA-861), the monthly bill for the given use and the tariff bill where it can be computed.

## What it sends and where

When Claude uses a tool, it sends the place names or ZIP codes, topics, figure to rank by, wage amount, kWh or search words you ask about to https://homestats.app/mcp. Every tool is read-only: nothing is booked, bought, sent or changed, and no account is needed.
The server answers with published information and source links. Privacy policy for the connector: https://homestats.app/privacy/#ai-assistants

## Help

Connection guide and contact: https://homestats.app/connect/
