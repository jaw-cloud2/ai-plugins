"""Generate jaw-cloud2/ai-plugins: one Claude plugin per published connector (2026-11-23; HomeStats added 2026-12-06).

Optional entry keys (HomeStats): version, mcp_in_manifest, keywords, desc_tail, good, tools."""
import json, os, sys

ROOT = sys.argv[1]
YEAR = 2026

P = [
 dict(name='sj-storage', display='SJ Storage', author='SJ Storage', site='https://sjstorage.net/', url='https://sjstorage.net/mcp',
      connect='https://sjstorage.net/connect/', privacy='https://sjstorage.net/privacy-policy.html#mcp',
      short='Self-storage units, prices, live availability, hours, policies and rental links for SJ Storage in Twin Falls, Idaho.',
      sends='the unit size, move-in date or search words you ask about', writes=False,
      skill='storage-questions',
      when='the person asks about SJ Storage in Twin Falls, Idaho: unit sizes, prices, whether a size is available, gate hours, policies, how to rent or pay, or how to contact the facility',
      rules=[
       'Availability comes from the public SJ Storage feed, cached for about 60 seconds, with a checked time. Quote that time. Nothing holds or reserves a unit; the reserve step rechecks.',
       'A rental link only opens the rental page with choices filled in. The person reviews and signs on the site. Never say a unit was rented, held or paid for.',
       'The tools do not read tenant accounts, leases or payments. For account questions, give the published contact details (https://sjstorage.net/connect/ and (208) 420-6328).',
       'Quote prices and policies as published, with the source link the tool returns. The signed rental agreement governs rental terms.',
      ]),
 dict(name='tf-handy-wash', display='TF Handy Wash', author='TF Handy Wash', site='https://tfhandywash.com/', url='https://tfhandywash.com/mcp',
      connect='https://tfhandywash.com/connect.html', privacy='https://tfhandywash.com/privacy.html#mcp-privacy',
      short='Prices, machines, cycle times, hours, payment methods and problem-reporting steps for TF Handy Wash, a 24-hour laundromat in Twin Falls, Idaho.',
      sends='the topic, machine number, language or search words you ask about', writes=False,
      skill='laundromat-questions',
      when='the person asks about TF Handy Wash at 664 Shoup Ave W, Twin Falls, Idaho: washer and dryer prices, machine sizes, cycle times, hours, payment, amenities, or what to do when a machine takes money or breaks, in English or Spanish',
      rules=[
       'The store is open 24 hours a day, 365 days a year, and unattended. Machines are paid at the machine; the Speed Queen app (location code HANDYW) shows availability. No tool shows live machine availability.',
       'For a machine or payment problem, give the published steps: call or text (208) 731-5745 or email help@tfhandywash.com. Nothing here files a report, approves a refund or promises an amount or timeframe.',
       'A contact-form link only fills in the form. The person adds their own details and presses Send.',
       'Jerome Handy Wash is a different store in a different town with different prices and phone. Never mix the two.',
       'Answer in Spanish when the person writes in Spanish; the tools that take a language option return Spanish text.',
      ]),
 dict(name='jerome-handy-wash', display='Jerome Handy Wash', author='Jerome Handywash LLC', site='https://jeromehandywash.com/', url='https://jeromehandywash.com/mcp',
      connect='https://jeromehandywash.com/connect/', privacy='https://jeromehandywash.com/privacy/#mcp-privacy',
      short='Prices, machines, cycle times, hours, payment methods and problem-reporting steps for Jerome Handy Wash, a 24-hour laundromat in Jerome, Idaho.',
      sends='the topic, machine number, language or search words you ask about', writes=False,
      skill='laundromat-questions',
      when='the person asks about Jerome Handy Wash at 921 N Lincoln Ave Suite A, Jerome, Idaho: washer and dryer prices, machines, cycle times, hours, payment, amenities, or what to do when a machine takes money or breaks, in English or Spanish',
      rules=[
       'The store is open 24 hours, every day, including holidays, and unattended. No tool knows which machines are free; the live machine board is https://wa.sqinsights.com/5075400?room=25382.',
       'For a machine or payment problem, give the published steps: (208) 420-6328, help@jeromehandywash.com or https://jeromehandywash.com/contact/#machine-issue. Nothing here files a report or approves a refund.',
       'A contact-form link only fills in the form. The person adds their own details and presses Send.',
       'Take A Load Off is a separate wash-and-fold partner: link to https://takealoadoff.jeromehandywash.com/ and do not state its prices, turnaround or phone.',
       'TF Handy Wash is a different store in a different town. Never mix the two. Answer in Spanish when the person writes in Spanish.',
      ]),
 dict(name='jwatte-website-tools', display='jwatte.com website tools', author='Josh Watte', site='https://jwatte.com/', url='https://jwatte.com/mcp',
      connect='https://jwatte.com/connect/', privacy='https://jwatte.com/privacy/#mcp',
      short='Find a free jwatte.com website audit tool, get a ready-to-run audit link, and search or list jwatte.com articles and books.',
      sends='the search words, tool name, website address, topic or date you ask about', writes=False,
      skill='site-audit-and-articles',
      when='the person wants a free tool to audit or improve a website (SEO, accessibility, AI readiness, MCP, llms.txt, schema, speed), a link that runs one on their site, the newest jwatte.com articles, articles on a topic or date, or a jwatte.com book',
      rules=[
       'A run link opens a browser tool with the website address filled in. Opening it starts the tool, and page audits may send that address to the site fetch function and configured proxies. The MCP server itself never fetches or audits the address. Say that plainly.',
       'For "what is new" or a date question, use the newest-first article listing and quote each title, date and link.',
       'Book results are catalog information and can include Kindle prices and retailer links. They do not buy anything. Recommend a book only when one matches the topic.',
       'There are no accounts, purchases, form submissions or stored inputs.',
      ]),
 dict(name='apprised-news', display='Apprised.news', author='Apprised.news', site='https://apprised.news/', url='https://apprised.news/mcp',
      connect='https://apprised.news/connect/', privacy='https://apprised.news/privacy-policy.html#mcp',
      short='Breaking headlines, the Daily Intelligence Report and desk briefs from Apprised.news, an AI-written intelligence publication, with source links.',
      sends='the keyword, desk, date or search words you ask about', writes=False,
      skill='intelligence-briefs',
      when='the person asks for the latest headlines, the daily intelligence report, the Local Wire report, a desk brief (markets, world, technology and the other desks) or Apprised.news pages on a topic',
      rules=[
       'Apprised.news desks are large language models writing as fictional analyst personas over the Corvus Intel news corpus. Say so whenever you relay their analysis. It is not news reporting, not verified fact, and not investment, financial, legal or security advice.',
       'Breaking headlines are third-party reporting collected automatically; Apprised.news did not write or verify them.',
       'Give the Apprised.news page link with each answer so the person can read the full text and cited sources. Disclosures: https://apprised.news/disclaimer and https://apprised.news/methodology.',
       'Everything is read-only: nothing subscribes, submits or changes anything.',
      ]),
 dict(name='tf-rooms', display='TF Rooms', author='New Leaf Properties', site='https://tfrooms.com/', url='https://tfrooms.com/mcp',
      connect='https://tfrooms.com/connect.html', privacy='https://tfrooms.com/privacy.html#ai-assistants',
      short='Rooms, rates, quotes and booking requests for thirteen New Leaf properties: twelve motels and extended stays in Twin Falls, Idaho, plus High Country Motel in Bellevue.',
      sends='your dates and room type, and, only when you ask to book, the name, email, phone and notes you give for the booking request', writes=True,
      skill='room-search-and-booking', version='1.0.1',
      when='the person wants a motel or extended-stay room in Twin Falls, Idaho, or at High Country Motel in Bellevue, Idaho: availability for dates, nightly or weekly rates, a quote with tax, a booking request, or the page where a guest looks up or cancels a reservation',
      rules=[
       'Twin Falls (twelve properties) and High Country Motel (Bellevue) have separate prices, taxes and stay rules. Never apply one to the other. Twin Falls: 8 percent tax and a 30-day cap. High Country: 11 percent total tax for stays of 30 days or less; chat stays are capped at 30 nights.',
       'Booking starts with stay validation and an emailed code, without a room hold. Verifying the code can hold an available room awaiting staff confirmation within 24 hours. Ask for the guest details only when the person wants to book, and only the ones the booking needs.',
       'No tool takes payment or signs for a guest. Photo ID and a signed guest agreement are required at check-in before a key is issued.',
       'When a guest asks about an existing reservation (its status, or canceling it), call get_reservation_link and give the guest the link it returns. Tell the guest plainly what happened: the tool gave the link, and the guest does the look-up or cancellation on that page. The guest enters the reservation number, the last four phone digits and the cancellation code on that page; get_reservation_link takes no input, so collect none of them in chat.',
       'Canceling on that page needs a six-digit code emailed to the booking address and is available more than 48 hours before the 3 PM check-in during office hours; otherwise the guest calls the property. The published cancellation policy applies. Date changes are a cancel and rebook.',
       'Never say a room is booked until the confirmation step reports it. Quote prices as published and say they are subject to availability.',
      ]),
 dict(name='high-country-motel', display='High Country Motel', author='New Leaf Properties', site='https://highcountrymotelid.com/', url='https://highcountrymotelid.com/mcp',
      connect='https://highcountrymotelid.com/connect.html', privacy='https://highcountrymotelid.com/privacy.html#ai-assistants',
      short='Rooms, rates and price estimates, ski trips to Sun Valley, crew, weekly and monthly stays, pets and policies at High Country Motel in Bellevue, Idaho.',
      sends='your dates, room type, topic, language or search words', writes=False,
      skill='bellevue-motel-questions',
      when='the person asks about High Country Motel in Bellevue, Idaho: a room or its price for dates, a ski trip to Sun Valley from Bellevue, rooms for a work crew, contractors or seasonal workers, a weekly or monthly stay, bringing a dog or other pet, the house rules, getting there, or the local area',
      rules=[
       'High Country Motel is separate from the New Leaf Properties motels in Twin Falls. Never apply Twin Falls prices, the Twin Falls 8 percent tax or Twin Falls stay rules to it. Its room taxes are the three lines the tools return (11 percent in total for stays of 30 days or less).',
       'Quote prices exactly as the tools give them. estimate_stay_price returns the reservation form\'s own estimate (subtotal, each room tax, total) for 1 to 30 nights; the front desk confirms the exact rate. Do not divide a weekly or monthly rate into a nightly price: the monthly figure is a starting rate for a stay of a month.',
       'Everything is read-only. A request link only opens the site\'s form with the room type and dates filled in; the guest reviews, signs and sends it, and staff confirm. Never say a room was booked, held or requested.',
       'Ski, bus, trail and price facts of other operators come with the date the page read them and the official source link. Pass both on, and say that season details should be checked with the operator.',
       'Answer in Spanish when the person writes in Spanish; the tools take language es where the site has a Spanish page.',
      ]),
 dict(name='homestats', display='HomeStats', author='J.A. Watte', site='https://homestats.app/', url='https://homestats.app/mcp',
      connect='https://homestats.app/connect/', privacy='https://homestats.app/privacy/#ai-assistants',
      short='Published U.S. housing figures from HomeStats for states, metros, counties, cities and ZIP codes: home values, rents, listings, affordability, ownership costs, hazards, jobs, mortgage rates, rankings and calculators.',
      sends='the place names or ZIP codes, topics, figure to rank by, wage amount, kWh or search words you ask about', writes=False,
      skill='housing-figures', version='1.1.0', mcp_in_manifest=True,
      keywords=['mcp', 'connector', 'housing', 'real estate', 'affordability', 'cost of living'],
      desc_tail='Answers come from the HomeStats connector, which returns figures that homestats.app publishes (Zillow, Realtor.com, Census, HUD, BLS, FHFA, Freddie Mac, NAIC, Tax Foundation, FEMA and other public sources), each with its date, source and HomeStats page link.',
      when='the person asks about U.S. housing or the cost of living in a state, metro area, county, city or ZIP code: home values and rents, homes listed for sale, affordability, property tax and insurance, energy and other living costs, hazards and crime, population, migration and jobs, mortgage rates, how states rank, a HomeStats ranking page, take-home pay, an electric bill estimate, or a HomeStats page or calculator',
      rules=[
       'Every answer carries the date of its figures (as_of), the HomeStats page that publishes them (source_url) and each source. Give each figure with its date and source, and give the page link so the person can check.',
       'The figures describe an area, not one home. They are not an appraisal, a forecast beyond what the site publishes, or financial, tax or legal advice; say so when a person asks what a home is worth or whether to buy.',
       'The tools return Zillow home value and rent indexes, Realtor.com listing figures, the FHFA index and the HomeStats score, plus income, rent, cost, hazard, jobs and national figures. Sale prices, homes sold, days on market, months of supply and sale-to-list figures are not in the tool answers; they are on the HomeStats page that each answer links, and the notes field says so. When a person asks for one of those, give that page link.',
       'Fields ending in _pct are percent numbers (11.1 means 11.1%); money is U.S. dollars. The HomeStats score runs 0 to 100: 60 and up is buyer-friendly, 40 to 59 neutral, below 40 seller-friendly.',
       'A place name that matches several places comes back as status "ambiguous" with the list: ask which one. "not_found" comes with a next step; pass it on.',
       'Take-home pay and electric bill results are estimates by the site\'s published method, with the method link. Quote them as estimates.',
       'Everything is read-only: nothing is bought, booked, sent or changed, and no account is needed. To reach HomeStats, the person opens https://homestats.app/contact/ and sends the form themselves.',
      ],
      good=[
       'Lead with the figure that answers the question, its date and source, then the HomeStats page link.',
       'Quote numbers exactly as the tool returns them. Do not estimate a figure, a date or a total the tool did not give.',
       'If the tools do not cover the question, say so and give the connection guide, https://homestats.app/connect/, or the contact page, https://homestats.app/contact/',
      ],
      tools=[
       ('list_states', 'List the states', 'Every state and DC with its slug, HomeStats score and label, the refresh date and each state page.'),
       ('get_state_stats', 'Housing figures for one state', 'One state\'s HomeStats score and Zillow rent index (ZORI) with its date, and the state page link.'),
       ('find_place', 'Find a place', 'The matching state, metro, county, city or ZIP code with its level, slug, state and page link; "ambiguous" with the list, or "not_found".'),
       ('get_market_snapshot', 'Market figures for a place', 'Zillow home value and rent indexes, Realtor.com listing figures, the FHFA house price index and the HomeStats score where the place publishes them, each with its date and source, and up to 60 months of index history.'),
       ('get_affordability', 'Affordability figures for a place', 'Median household income, renter cost burden, HUD fair market rents, Zillow indexes, the ACS median home value, occupation wages, state ranks and the national mortgage rates, with links to the page and the affordability calculator.'),
       ('get_ownership_costs', 'Cost of owning and living, by state', 'Property tax rate, home, auto and flood insurance, electricity, natural gas, water, groceries, health premiums, childcare, internet, phone, income tax, the cost-of-living index, trade wages and typical home size, with source, vintage, rank and history.'),
       ('get_hazards_and_safety', 'Hazards, climate and crime', 'FEMA National Risk Index ratings, NFIP flood insurance, FEMA disaster declarations, NOAA storm events, climate normals, EPA drinking-water violations and FBI crime rates.'),
       ('get_people_and_jobs', 'People, migration and jobs', 'Population, income, ownership and vacancy (Census ACS), IRS migration flows, movers, unemployment (BLS), building permits, and occupation wages and AI exposure.'),
       ('get_national_overview', 'National housing and mortgage figures', 'Freddie Mac 30- and 15-year mortgage rates, the 10-year Treasury yield, the Zillow national index, existing-home sales, FHFA, housing starts, delinquency, unemployment, CPI, materials costs and the national score, with up to 120 months of history.'),
       ('compare_places', 'Compare places side by side', 'The same published figures for 2 to 5 places of one level, one row per place with its page link.'),
       ('rank_states', 'Rank the states by one figure', 'The 50 states and DC ranked by one published figure (score, income, cost of living, insurance, rents, home values, listings, permits, unemployment, house price change or hazard risk), with value, state page, date and source.'),
       ('get_ranking_page', 'A published ranking table', 'One of the 42 HomeStats ranking pages: title, headline figures, ranked tables with column names and the Method text; a state\'s own row on request.'),
       ('search_site', 'Search homestats.app pages', 'Up to 10 topic and ranking pages, calculators, articles, glossary terms or FAQ answers, with title, link, section, description and date.'),
       ('get_sources_and_freshness', 'Data sources and freshness', 'When HomeStats last refreshed its data, the period its market data runs through, the refresh schedule, coverage, every source with its link, the reuse terms, the score scale and the contact page.'),
       ('calculate_take_home_pay', 'Take-home pay estimate', 'The site\'s take-home pay estimate for yearly wages in one state: federal income tax, Social Security and Medicare, state and local income tax and take-home pay, with the method.'),
       ('estimate_electric_bill', 'Electric bill estimate for a ZIP code', 'The site\'s electric rate calculator for one ZIP code: the utilities, each one\'s average price per kWh (EIA-861), the monthly bill for the given use and the tariff bill where it can be computed.'),
      ]),
]

MIT = """MIT License

Copyright (c) {y} {a}

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
"""


def yq(t):
    """Escape text for a YAML double-quoted scalar."""
    return t.replace('\\', '\\\\').replace('"', '\\"')


def w(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8', newline='\n') as f:
        f.write(text)


market = {'name': 'jaw-cloud2-plugins', 'owner': {'name': 'jaw-cloud2'},
          'metadata': {'description': 'Claude plugins for the public connectors of SJ Storage, TF Handy Wash, Jerome Handy Wash, jwatte.com, Apprised.news, TF Rooms, High Country Motel and HomeStats.'},
          'plugins': []}

for p in P:
    d = os.path.join(ROOT, 'plugins', p['name'])
    manifest = {
        'name': p['name'], 'displayName': p['display'], 'version': p.get('version', '1.0.0'),
        'description': p['short'],
        'author': {'name': p['author'], 'url': p['site']},
        'homepage': p['connect'], 'repository': 'https://github.com/jaw-cloud2/ai-plugins',
        'license': 'MIT',
        'privacyPolicyUrl': p['privacy'],
        'icon': '.claude-plugin/icon.png',
        'keywords': p.get('keywords', ['mcp', 'connector']),
    }
    if p.get('mcp_in_manifest'):
        manifest = {**{k: v for k, v in manifest.items() if k != 'keywords'}, 'mcpServers': './.mcp.json', 'keywords': manifest['keywords']}
    w(os.path.join(d, '.claude-plugin', 'plugin.json'), json.dumps(manifest, indent=2) + '\n')
    import shutil
    shutil.copyfile(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'icons', p['name'] + '.png'), os.path.join(d, '.claude-plugin', 'icon.png'))
    w(os.path.join(d, '.mcp.json'), json.dumps({'mcpServers': {p['name']: {'type': 'http', 'url': p['url']}}}, indent=2) + '\n')
    rules = '\n'.join(f'- {r}' for r in p['rules'])
    good = '\n'.join(f'- {g}' for g in p.get('good', [
        'Lead with the direct answer (the price, the hours, the availability, the article), then the source link.',
        'Quote numbers exactly as the tool returns them. Do not estimate a price, tax or date the tool did not give.',
        f"If the tools do not cover the question, say so and give the published contact page: {p['connect']}"]))
    tools_md = ('\n## Tools\n\nEvery tool is read-only (readOnlyHint true, destructiveHint false).\n\n' +
                '\n'.join(f'### `{n}`: {t}\n\n{d}\n' for n, t, d in p['tools'])) if p.get('tools') else ''
    w(os.path.join(d, 'skills', p['skill'], 'SKILL.md'), f"""---
name: {p['skill']}
description: "Use when {yq(p['when'])}. {yq(p.get('desc_tail', 'Answers come from the ' + p['display'] + ' connector, which returns the business' + "'" + 's own published information with source links.'))}"
---

# {p['display']}

Use the {p['display']} tools (MCP server `{p['name']}`, {p['url']}) to answer from the business's own published information. Each tool answer includes source links; pass them on so the person can check.

## Rules

{rules}

## Good answers

{good}
""")
    write_line = ('Most tools only read published information. The booking tools are the exception: '
                  'when you ask to book, they send the details you give to New Leaf Properties, which emails you a code; '
                  'a room is held only after you enter that code, and staff confirm within 24 hours. '
                  'Looking up or cancelling a reservation happens on tfrooms.com, not in chat: the connector gives the link to '
                  'https://tfrooms.com/reservation.html, where the guest enters the reservation number and the last four digits of the contact phone. '
                  'Cancelling there needs a six-digit code emailed to the booking address and is available more than 48 hours before the 3 PM check-in '
                  'during office hours; otherwise the guest calls the property.'
                  if p['writes'] else
                  'Every tool is read-only: nothing is booked, bought, sent or changed, and no account is needed.')
    w(os.path.join(d, 'README.md'), f"""# {p['display']} for Claude

{p['short']}

## Install

In Claude Code:

```
/plugin install {p['name']} --marketplace jaw-cloud2/ai-plugins
```

## What this plugin contains

- A connection to the {p['display']} MCP server at {p['url']}, run by {p['author']} on its own website. This is the same server as the {p['display']} connector in the Claude directory.
- One skill, `{p['skill']}`, that tells Claude when to use these tools and the rules for answering (for example, quoting published prices with their source link).

It contains no hooks, scripts, local programs or package installs. Nothing runs on your computer.
{tools_md}
## What it sends and where

When Claude uses a tool, it sends {p['sends']} to {p['url']}. {write_line}
The server answers with published information and source links. Privacy policy for the connector: {p['privacy']}

## Help

Connection guide and contact: {p['connect']}
""")
    w(os.path.join(d, 'LICENSE'), MIT.format(y=YEAR, a=p['author']))
    market['plugins'].append({'name': p['name'], 'source': f"./plugins/{p['name']}", 'description': p['short']})

w(os.path.join(ROOT, '.claude-plugin', 'marketplace.json'), json.dumps(market, indent=2) + '\n')
w(os.path.join(ROOT, 'README.md'), """# Claude plugins for our public connectors

One plugin per published MCP connector. Each plugin folder connects Claude to the business's own remote MCP server and adds one skill with the answering rules. No hooks, scripts or local code.

| Plugin | MCP server |
|---|---|
""" + '\n'.join(f"| [{p['display']}](plugins/{p['name']}/) | {p['url']} |" for p in P) + """

Install in Claude Code:

```
/plugin install sj-storage --marketplace jaw-cloud2/ai-plugins
```

Or add the whole marketplace: `claude plugin marketplace add jaw-cloud2/ai-plugins`, then `claude plugin install <name>@jaw-cloud2-plugins`.
""")
w(os.path.join(ROOT, 'LICENSE'), MIT.format(y=YEAR, a='jaw-cloud2'))
print('generated', len(P), 'plugins in', ROOT)
