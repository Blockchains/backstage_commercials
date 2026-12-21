#!/usr/bin/env python3
"""Build the Billboard Slots agency acquisition and digital billboard funnel expansion:
/digital-billboards/ hub, 4 DOOH guides and 26 city pages; /for-agencies/ hub, 6 agency-type pages and
6 playbooks; 3 buy-side agency tools under /tools/; and the /creator-billboard-slots/ category pillar.
Adds footer, homepage and /tools/ links, updates sitemap.xml and llms.txt.
Reuses the page template from scripts/seo/build_traffic.py.
Idempotent: safe to run repeatedly. Run after build_traffic.py and build_growth.py."""
import html
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_traffic as bt  # noqa: E402

ROOT = bt.ROOT
PUB = bt.PUB
SITE = bt.SITE
DATE = "2026-12-21"
e = html.escape
A = bt.A
table = bt.table

LABEL = "Illustrative market planning ranges for budgeting (not cited studies)."
PAGES = []

DB = ("/digital-billboards/", "Digital billboards")
FA = ("/for-agencies/", "For agencies")
FP = ("/for-agencies/playbooks/multi-creator-buying/", "Agency playbooks")
TOOLS = ("/tools/", "Free tools")

T_DOOH = "/tools/dooh-vs-creator-calculator/"
T_PLAN = "/tools/agency-campaign-planner/"
T_BRIEF = "/tools/agency-brief-generator/"
CBS = "/creator-billboard-slots/"


def ul(items):
    return "<ul>" + "".join(f"<li>{x}</li>" for x in items) + "</ul>"


def ol(items):
    return "<ol>" + "".join(f"<li>{x}</li>" for x in items) + "</ol>"


def P(t):
    return f"<p>{t}</p>"


def add(**kw):
    PAGES.append(kw)
    return kw


def bridge(city=None, slug=None):
    if city:
        h = f"Comparing a {e(city)} digital billboard budget?"
        q = f"?city={slug}"
    else:
        h = "Comparing a digital billboard budget?"
        q = ""
    return f"""        <aside class="ad-bridge" aria-labelledby="bridge-h">
          <h2 id="bridge-h">{h}</h2>
          <p>See how far the same spend goes in Digital Creator Content Billboard Slots: a brand product or logo placed in a creator's studio wall, desk setup, podcast backdrop or gaming frame, shown to a defined niche audience across videos that keep being watched.</p>
          <div class="tg-actions">
            <a class="tg-btn tg-linkbtn" href="{T_DOOH}{q}">Compare with the DOOH vs creator calculator</a>
            <a class="tg-btn tg-ghost tg-linkbtn" href="/for-agencies/">Agency partner options</a>
          </div>
        </aside>
"""


def tool_links_p():
    return P("Agency tools: " + A(T_DOOH, "DOOH vs creator billboard slots calculator") + ", "
             + A(T_PLAN, "agency multi-creator campaign planner") + " and "
             + A(T_BRIEF, "agency campaign brief and insertion order generator") + ".")


# ================================================================== cities
CITIES = [
    ("london", "London", "UK and Ireland", "United Kingdom",
     "London's digital screens cluster around the West End and Piccadilly Circus, Oxford Street and Regent Street retail, the City and Canary Wharf business districts, major rail stations such as King's Cross, Waterloo and Liverpool Street, and the Underground network.",
     ["West End and Piccadilly Circus", "Oxford Street and Regent Street", "City of London and Canary Wharf", "Rail termini and Underground platforms"],
     ["piccadilly-circus", "manchester", "birmingham", "edinburgh", "paris"]),
    ("piccadilly-circus", "Piccadilly Circus", "UK and Ireland", "United Kingdom",
     "Piccadilly Circus is London's best-known digital billboard landmark, where large curved LED screens wrap the junction between Piccadilly, Shaftesbury Avenue and Regent Street, surrounded by West End theatres, shops and heavy pedestrian flow.",
     ["Piccadilly Circus junction screens", "Shaftesbury Avenue and theatre district", "Regent Street", "Leicester Square nearby"],
     ["london", "manchester", "times-square", "paris", "berlin"]),
    ("new-york", "New York", "North America", "United States",
     "New York digital billboard inventory is concentrated in Manhattan: Times Square and Midtown, Herald Square, Hudson Yards, Penn Station and Grand Central, plus transit screens across the subway and commuter rail, and highway approaches from New Jersey, Queens and Brooklyn.",
     ["Times Square and Midtown", "Herald Square and Hudson Yards", "Penn Station and Grand Central", "Subway and commuter rail"],
     ["times-square", "boston", "chicago", "toronto", "los-angeles"]),
    ("times-square", "Times Square", "North America", "United States",
     "Times Square in Midtown Manhattan is one of the world's most recognisable digital billboard locations, lined with large LED spectaculars between roughly 42nd and 47th Streets around Broadway and Seventh Avenue, with heavy tourist and commuter footfall.",
     ["Broadway and Seventh Avenue", "42nd Street to 47th Street", "Times Square–42nd Street subway station", "Theatre district"],
     ["new-york", "boston", "piccadilly-circus", "las-vegas", "toronto"]),
    ("los-angeles", "Los Angeles", "North America", "United States",
     "Los Angeles digital billboards line major boulevards and freeways, including the Sunset Strip, Hollywood Boulevard, Sunset Boulevard, downtown LA, LAX approaches and stretches of the 101, 405 and 10 freeways, alongside transit screens on Metro lines.",
     ["Sunset Strip and Hollywood", "Downtown LA", "LAX approaches", "101, 405 and 10 freeways"],
     ["sunset-strip", "san-francisco", "las-vegas", "dallas", "new-york"]),
    ("sunset-strip", "Sunset Strip", "North America", "United States",
     "The Sunset Strip is the stretch of Sunset Boulevard running through West Hollywood, famous for its entertainment-industry billboards, music venues and nightlife, with digital spectaculars facing slow-moving traffic and pedestrians.",
     ["Sunset Boulevard, West Hollywood", "Music venues and nightlife", "Hollywood nearby", "Beverly Hills nearby"],
     ["los-angeles", "las-vegas", "san-francisco", "times-square", "miami"]),
    ("miami", "Miami", "North America", "United States",
     "Miami digital screens appear around Brickell and downtown, Wynwood, Miami Beach and South Beach, the Design District, and along I-95 and the MacArthur and Julia Tuttle causeways, with strong seasonal and event-driven demand.",
     ["Brickell and downtown", "Wynwood and the Design District", "Miami Beach and South Beach", "I-95 and the causeways"],
     ["atlanta", "new-york", "dallas", "los-angeles", "toronto"]),
    ("chicago", "Chicago", "North America", "United States",
     "Chicago digital billboard locations include the Loop and downtown, the Magnificent Mile on Michigan Avenue, River North, O'Hare and Midway airport routes, 'L' train stations, and expressways such as the Kennedy, Dan Ryan and Eisenhower.",
     ["The Loop and downtown", "Magnificent Mile", "River North", "Kennedy and Dan Ryan expressways"],
     ["new-york", "boston", "dallas", "toronto", "atlanta"]),
    ("san-francisco", "San Francisco", "North America", "United States",
     "San Francisco digital screens are found around Union Square, Market Street and SoMa, the Financial District, the Embarcadero, transit hubs such as Salesforce Transit Center, and highway approaches including US-101 and I-80.",
     ["Union Square and Market Street", "SoMa and Financial District", "Embarcadero", "US-101 and Bay Bridge approaches"],
     ["los-angeles", "seattle", "sunset-strip", "vancouver", "austin"]),
    ("austin", "Austin", "North America", "United States",
     "Austin digital billboard inventory sits along I-35 through downtown, South Congress Avenue, the Sixth Street entertainment district, East Austin, and routes to Austin-Bergstrom International Airport, with demand rising around major festivals and events.",
     ["I-35 and downtown", "South Congress", "Sixth Street", "Airport routes"],
     ["dallas", "houston", "los-angeles", "atlanta", "chicago"]),
    ("dallas", "Dallas", "North America", "United States",
     "Dallas digital screens appear downtown, in Uptown and Deep Ellum, along the Dallas North Tollway and Central Expressway (US-75), around the Arts District, and on routes serving Dallas Fort Worth International Airport and Love Field.",
     ["Downtown and Uptown", "Deep Ellum", "Dallas North Tollway and US-75", "DFW and Love Field routes"],
     ["austin", "houston", "atlanta", "chicago", "las-vegas"]),
    ("atlanta", "Atlanta", "North America", "United States",
     "Atlanta digital billboards are concentrated in Midtown, downtown, Buckhead, along Peachtree Street, around Mercedes-Benz Stadium and State Farm Arena, and on the Downtown Connector (I-75/85) and I-285 perimeter, plus MARTA stations.",
     ["Midtown and downtown", "Buckhead", "Peachtree Street", "Downtown Connector and I-285"],
     ["miami", "dallas", "chicago", "new-york", "boston"]),
    ("las-vegas", "Las Vegas", "North America", "United States",
     "Las Vegas is known for large-format digital displays along the Strip, including resort marquees, plus downtown Fremont Street, the Las Vegas Convention Center area and Harry Reid International Airport approaches.",
     ["The Strip resort marquees", "Fremont Street downtown", "Convention Center area", "Airport approaches"],
     ["los-angeles", "sunset-strip", "times-square", "phoenix", "dallas"]),
    ("boston", "Boston", "North America", "United States",
     "Boston digital screens are found downtown around Downtown Crossing, the Seaport District, Back Bay and Boylston Street, Fenway, MBTA stations, and along I-93 and the Massachusetts Turnpike.",
     ["Downtown Crossing", "Seaport District", "Back Bay", "I-93 and the Turnpike"],
     ["new-york", "chicago", "toronto", "times-square", "atlanta"]),
    ("seattle", "Seattle", "North America", "United States",
     "Seattle digital billboard locations include downtown and Pike Place Market, South Lake Union, Capitol Hill, the stadium district, routes to Seattle-Tacoma International Airport, and I-5 and SR-99 corridors.",
     ["Downtown and Pike Place", "South Lake Union", "Capitol Hill", "I-5 and SR-99"],
     ["vancouver", "san-francisco", "portland", "chicago", "los-angeles"]),
    ("toronto", "Toronto", "North America", "Canada",
     "Toronto digital screens cluster at Yonge-Dundas Square, along Yonge Street, in the Financial District and Entertainment District, at Union Station, and along the Gardiner Expressway and Don Valley Parkway.",
     ["Yonge-Dundas Square", "Financial and Entertainment Districts", "Union Station", "Gardiner Expressway and DVP"],
     ["vancouver", "new-york", "boston", "chicago", "montreal"]),
    ("vancouver", "Vancouver", "North America", "Canada",
     "Vancouver digital billboard locations include downtown and Granville Street, Robson Street, Yaletown, transit stations on the SkyTrain, and routes around Burrard Inlet bridges and Vancouver International Airport.",
     ["Downtown and Granville Street", "Robson Street and Yaletown", "SkyTrain stations", "Airport routes"],
     ["toronto", "seattle", "san-francisco", "los-angeles", "calgary"]),
    ("manchester", "Manchester", "UK and Ireland", "United Kingdom",
     "Manchester digital screens appear in the city centre around Market Street, Piccadilly Gardens and the Northern Quarter, at Manchester Piccadilly station, along Deansgate, and on routes serving MediaCityUK and the Etihad and Old Trafford stadiums.",
     ["Piccadilly Gardens and Market Street", "Northern Quarter", "Deansgate", "Piccadilly station"],
     ["london", "birmingham", "edinburgh", "piccadilly-circus", "dublin"]),
    ("birmingham", "Birmingham", "UK and Ireland", "United Kingdom",
     "Birmingham digital billboard locations include the city centre around New Street station, the Bullring shopping centre, Broad Street, Digbeth, and motorway approaches such as the M6 and Aston Expressway.",
     ["New Street station", "Bullring", "Broad Street", "Digbeth", "M6 approaches"],
     ["manchester", "london", "edinburgh", "birmingham", "piccadilly-circus"]),
    ("edinburgh", "Edinburgh", "UK and Ireland", "United Kingdom",
     "Edinburgh digital screens are found around Princes Street, Waverley station, the Old Town and Royal Mile approaches, Lothian Road, and routes to Edinburgh Airport, with strong seasonal demand around the summer festivals.",
     ["Princes Street", "Waverley station", "Lothian Road", "Airport routes"],
     ["manchester", "birmingham", "london", "piccadilly-circus", "glasgow"]),
    ("dubai", "Dubai", "Middle East, Asia and Pacific", "United Arab Emirates",
     "Dubai digital billboards line Sheikh Zayed Road, with large screens around Downtown Dubai and the Burj Khalifa district, Dubai Marina, Business Bay, Dubai Mall, metro stations and Dubai International Airport.",
     ["Sheikh Zayed Road", "Downtown Dubai", "Dubai Marina and Business Bay", "Metro stations and DXB airport"],
     ["singapore", "london", "paris", "sydney", "berlin"]),
    ("sydney", "Sydney", "Middle East, Asia and Pacific", "Australia",
     "Sydney digital screens appear in the CBD around George Street and Pitt Street Mall, at Town Hall and Central stations, in Darling Harbour, along the light rail, and on approaches such as the Sydney Harbour Bridge and Eastern Distributor.",
     ["CBD, George Street and Pitt Street Mall", "Town Hall and Central", "Darling Harbour", "Harbour Bridge approaches"],
     ["melbourne", "singapore", "dubai", "auckland", "los-angeles"]),
    ("melbourne", "Melbourne", "Middle East, Asia and Pacific", "Australia",
     "Melbourne digital billboard locations include the CBD around Flinders Street station and Bourke Street Mall, Federation Square, Southbank, Chapel Street in Prahran, tram corridors, and freeways such as the CityLink and Monash.",
     ["Flinders Street and Bourke Street Mall", "Federation Square and Southbank", "Chapel Street", "CityLink and Monash Freeway"],
     ["sydney", "singapore", "dubai", "auckland", "melbourne"]),
    ("singapore", "Singapore", "Middle East, Asia and Pacific", "Singapore",
     "Singapore digital screens are concentrated along Orchard Road, in Marina Bay and the downtown core, at major MRT interchanges, in shopping malls, and around Changi Airport.",
     ["Orchard Road", "Marina Bay", "MRT interchanges", "Changi Airport"],
     ["sydney", "dubai", "melbourne", "singapore", "hong-kong"]),
    ("berlin", "Berlin", "Europe", "Germany",
     "Berlin digital billboard locations include Alexanderplatz, Kurfürstendamm, Potsdamer Platz, Friedrichstraße, Hauptbahnhof and other S-Bahn and U-Bahn stations, and the Berliner Ring and city autobahn approaches.",
     ["Alexanderplatz", "Kurfürstendamm", "Potsdamer Platz", "Hauptbahnhof and transit stations"],
     ["paris", "london", "berlin", "amsterdam", "piccadilly-circus"]),
    ("paris", "Paris", "Europe", "France",
     "Paris digital screens appear along the Champs-Élysées and Grands Boulevards, around Opéra, Gare du Nord and other mainline stations, in the Métro network, at La Défense, and on the Périphérique ring road.",
     ["Champs-Élysées", "Grands Boulevards and Opéra", "Mainline stations and Métro", "La Défense and Périphérique"],
     ["london", "berlin", "piccadilly-circus", "paris", "brussels"]),
    ("houston", "Houston", "North America", "United States",
     "Houston digital screens appear downtown around Main Street and Discovery Green, in the Galleria and Uptown district, along the I-10, I-45 and 610 Loop corridors, and around NRG Stadium and George Bush Intercontinental Airport routes.",
     ["Downtown and Discovery Green", "Galleria and Uptown", "I-10, I-45 and 610 Loop", "NRG Stadium routes"],
     ["dallas", "austin", "san-antonio", "new-orleans", "atlanta"]),
    ("phoenix", "Phoenix", "North America", "United States",
     "Phoenix digital billboard locations include downtown Phoenix, the Camelback Corridor, Scottsdale Road and Old Town Scottsdale, Tempe near Arizona State University, and freeways such as the I-10, Loop 101 and Loop 202.",
     ["Downtown Phoenix", "Camelback Corridor", "Scottsdale Road", "Tempe", "I-10 and Loop 101"],
     ["las-vegas", "los-angeles", "san-diego", "dallas", "denver"]),
    ("philadelphia", "Philadelphia", "North America", "United States",
     "Philadelphia digital screens are found in Center City around City Hall, Market Street and Broad Street, along the Benjamin Franklin Parkway, at 30th Street Station, in University City, and on the I-76 and I-95 approaches.",
     ["Center City, Market and Broad Street", "Benjamin Franklin Parkway", "30th Street Station", "University City", "I-76 and I-95"],
     ["new-york", "washington-dc", "boston", "baltimore", "pittsburgh"]),
    ("denver", "Denver", "North America", "United States",
     "Denver digital billboard locations include the 16th Street Mall and downtown, LoDo, the RiNo art district, the light rail network, and highway approaches such as I-25 and I-70, with routes to Denver International Airport.",
     ["16th Street Mall and downtown", "LoDo and RiNo", "Light rail", "I-25 and I-70"],
     ["phoenix", "dallas", "chicago", "austin", "seattle"]),
    ("nashville", "Nashville", "North America", "United States",
     "Nashville digital screens cluster on Broadway and the Lower Broadway entertainment district, downtown around Bridgestone Arena, The Gulch, Midtown, and interstate approaches such as I-40, I-24 and I-65.",
     ["Broadway", "Downtown and Bridgestone Arena", "The Gulch", "Midtown", "I-40, I-24 and I-65"],
     ["atlanta", "chicago", "dallas", "orlando", "detroit"]),
    ("orlando", "Orlando", "North America", "United States",
     "Orlando digital billboard locations include International Drive, the theme park corridors, downtown Orlando, the Mall at Millenia area, Orlando International Airport routes, and the I-4 and Florida's Turnpike corridors.",
     ["International Drive", "Theme park corridors", "Downtown Orlando", "Airport routes", "I-4 and Turnpike"],
     ["miami", "tampa", "atlanta", "nashville", "dallas"]),
    ("san-diego", "San Diego", "North America", "United States",
     "San Diego digital screens appear in the Gaslamp Quarter and downtown, around Petco Park, in Mission Valley, along the trolley lines, near San Diego International Airport, and on the I-5, I-8 and I-15 corridors.",
     ["Gaslamp Quarter and downtown", "Mission Valley", "Trolley lines", "Airport area", "I-5, I-8 and I-15"],
     ["los-angeles", "sunset-strip", "phoenix", "san-francisco", "las-vegas"]),
    ("washington-dc", "Washington DC", "North America", "United States",
     "Washington DC digital billboard locations include downtown around Metro Center and Gallery Place, the Capital One Arena district, Union Station, the Wharf, transit screens in the Metro, and approaches such as I-395 and the Capital Beltway.",
     ["Downtown, Metro Center and Gallery Place", "Union Station", "The Wharf", "Metro stations", "I-395 and Capital Beltway"],
     ["philadelphia", "new-york", "boston", "atlanta", "chicago"]),
    ("detroit", "Detroit", "North America", "United States",
     "Detroit digital screens are found downtown around Campus Martius, along Woodward Avenue, in Midtown, near the sports venues and entertainment district, and on the I-75, I-94 and I-96 corridors, including routes to Detroit Metropolitan Airport.",
     ["Downtown and Campus Martius", "Woodward Avenue", "Midtown", "Sports and entertainment district", "I-75, I-94 and I-96"],
     ["chicago", "minneapolis", "toronto", "nashville", "boston"]),
    ("minneapolis", "Minneapolis", "North America", "United States",
     "Minneapolis digital billboard locations include downtown around Nicollet Mall, the skyway network, the Warehouse District, the Mall of America area in Bloomington, light rail stations, and the I-94 and I-35W corridors linking Minneapolis and Saint Paul.",
     ["Downtown and Nicollet Mall", "Warehouse District", "Mall of America area", "Light rail stations", "I-94 and I-35W"],
     ["chicago", "detroit", "denver", "seattle", "toronto"]),
    ("montreal", "Montreal", "North America", "Canada",
     "Montreal digital screens appear downtown along Sainte-Catherine Street, around Place des Arts and the Quartier des Spectacles, in Old Montreal, at metro stations, and on highways such as Autoroute 720 and the Metropolitan Expressway.",
     ["Sainte-Catherine Street", "Quartier des Spectacles", "Old Montreal", "Metro stations", "Autoroute 720"],
     ["toronto", "boston", "vancouver", "new-york", "ottawa"]),
    ("glasgow", "Glasgow", "UK and Ireland", "United Kingdom",
     "Glasgow digital billboard locations include Buchanan Street and the Style Mile, Sauchiehall Street, Argyle Street, Glasgow Central and Queen Street stations, the Clyde waterfront, and the M8 motorway through the city centre.",
     ["Buchanan Street and Style Mile", "Sauchiehall Street", "Central and Queen Street stations", "Clyde waterfront", "M8 motorway"],
     ["edinburgh", "manchester", "leeds", "dublin", "london"]),
    ("leeds", "Leeds", "UK and Ireland", "United Kingdom",
     "Leeds digital screens appear around Briggate and the Trinity and Victoria Leeds shopping areas, Leeds railway station, the South Bank, the Merrion Centre area, and approaches such as the M621 and M1.",
     ["Briggate", "Trinity and Victoria Leeds", "Leeds railway station", "South Bank", "M621 and M1"],
     ["manchester", "glasgow", "birmingham", "bristol", "london"]),
    ("bristol", "Bristol", "UK and Ireland", "United Kingdom",
     "Bristol digital billboard locations include Broadmead and Cabot Circus, Bristol Temple Meads station, the Harbourside, Park Street, and routes such as the M32 and M4/M5 interchange approaches.",
     ["Broadmead and Cabot Circus", "Temple Meads station", "Harbourside", "Park Street", "M32 approaches"],
     ["london", "birmingham", "leeds", "cardiff", "manchester"]),
    ("dublin", "Dublin", "UK and Ireland", "Ireland",
     "Dublin digital screens are found along O'Connell Street, around Grafton Street and St Stephen's Green, on the Luas tram lines, at Heuston and Connolly stations, in shopping centres, and on the M50 orbital motorway.",
     ["O'Connell Street", "Grafton Street and St Stephen's Green", "Luas lines", "Heuston and Connolly", "M50"],
     ["manchester", "glasgow", "london", "liverpool", "edinburgh"]),
    ("amsterdam", "Amsterdam", "Europe", "Netherlands",
     "Amsterdam digital billboard locations include Amsterdam Centraal station, Dam Square, Leidseplein and Rembrandtplein, the Zuidas business district, Schiphol Airport, metro and tram stops, and the A10 ring road.",
     ["Amsterdam Centraal", "Dam Square, Leidseplein and Rembrandtplein", "Zuidas", "Schiphol Airport", "A10 ring road"],
     ["berlin", "paris", "london", "brussels", "milan"]),
    ("madrid", "Madrid", "Europe", "Spain",
     "Madrid digital screens appear around Puerta del Sol, Gran Via, Plaza de Callao, the Salamanca shopping district, Atocha and Chamartin stations, metro stations, and the M-30 and M-40 ring roads.",
     ["Puerta del Sol and Gran Via", "Plaza de Callao", "Salamanca district", "Atocha and Chamartin", "M-30 and M-40"],
     ["paris", "milan", "berlin", "barcelona", "london"]),
    ("milan", "Milan", "Europe", "Italy",
     "Milan digital billboard locations include Piazza del Duomo, Corso Buenos Aires, the Porta Nuova and Garibaldi business district, Milano Centrale station, metro stations, and the Tangenziali ring roads.",
     ["Piazza del Duomo", "Corso Buenos Aires", "Porta Nuova and Garibaldi", "Milano Centrale", "Tangenziali ring roads"],
     ["madrid", "paris", "berlin", "rome", "amsterdam"]),
    ("tokyo", "Tokyo", "Middle East, Asia and Pacific", "Japan",
     "Tokyo digital screens are concentrated in Shibuya, including the famous Shibuya Scramble crossing, Shinjuku, Ginza, Akihabara, Ikebukuro, major JR and metro stations, and expressway routes through the city.",
     ["Shibuya Scramble", "Shinjuku", "Ginza", "Akihabara and Ikebukuro", "JR and metro stations"],
     ["seoul", "singapore", "dubai", "sydney", "mumbai"]),
    ("seoul", "Seoul", "Middle East, Asia and Pacific", "South Korea",
     "Seoul digital billboard locations include Gangnam and the COEX area, Myeongdong, Hongdae, Dongdaemun, Seoul Station, subway stations, and riverside routes along the Han River.",
     ["Gangnam and COEX", "Myeongdong", "Hongdae", "Dongdaemun", "Seoul Station and subway"],
     ["tokyo", "singapore", "sydney", "dubai", "mumbai"]),
    ("mumbai", "Mumbai", "Middle East, Asia and Pacific", "India",
     "Mumbai digital screens appear in South Mumbai around Nariman Point and Marine Drive, Bandra and Bandra Kurla Complex, Andheri, major railway stations, the Bandra-Worli Sea Link approaches, and Mumbai airport routes.",
     ["Nariman Point and Marine Drive", "Bandra and BKC", "Andheri", "Railway stations", "Sea Link and airport routes"],
     ["dubai", "singapore", "delhi", "tokyo", "seoul"]),
    ("sao-paulo", "Sao Paulo", "Middle East, Asia and Pacific", "Brazil",
     "Sao Paulo digital billboard locations include Avenida Paulista, the Faria Lima and Berrini business districts, shopping malls, metro stations, Congonhas airport routes, and arterial roads such as the Marginais along the Tiete and Pinheiros rivers.",
     ["Avenida Paulista", "Faria Lima and Berrini", "Shopping malls", "Metro stations", "Marginais arterials"],
     ["mexico-city", "miami", "sao-paulo", "dubai", "madrid"]),
    ("mexico-city", "Mexico City", "Middle East, Asia and Pacific", "Mexico",
     "Mexico City digital screens are found along Paseo de la Reforma, in Polanco, around the Angel of Independence, in Santa Fe, at metro stations, and on the Periferico ring road and major avenues.",
     ["Paseo de la Reforma", "Polanco", "Angel of Independence", "Santa Fe", "Periferico"],
     ["sao-paulo", "dallas", "houston", "los-angeles", "miami"]),
    ("auckland", "Auckland", "Middle East, Asia and Pacific", "New Zealand",
     "Auckland digital billboard locations include the CBD around Queen Street, Britomart and the waterfront, Karangahape Road, Newmarket, motorway junctions on State Highway 1 and 16, and Auckland Airport routes.",
     ["Queen Street and Britomart", "Waterfront", "Karangahape Road", "Newmarket", "SH1 and SH16 junctions"],
     ["sydney", "melbourne", "singapore", "auckland", "dubai"]),
]
CITY = {c[0]: c for c in CITIES}
REGIONS = ["UK and Ireland", "North America", "Europe", "Middle East, Asia and Pacific"]


def city_path(s):
    return f"/digital-billboards/cities/{s}/"


def related_cities(s):
    out = []
    for r in CITY[s][6]:
        if r in CITY and r != s and r not in out:
            out.append(r)
    for c in CITIES:
        if len(out) >= 4:
            break
        if c[2] == CITY[s][2] and c[0] != s and c[0] not in out:
            out.append(c[0])
    return out[:4]


def cmp_table(place):
    rows = [
        ["Where the ad appears", f"Fixed LED screens on streets, transit and landmarks in {e(place)}", "A creator's studio wall, desk setup, podcast backdrop, gaming frame or lifestyle set"],
        ["Who sees it", "People passing the screen in that location", "The creator's audience, often defined by niche, platform and interests"],
        ["Buying unit", "Loop slots and share of voice over a flight", "Slots in a creator's background across an agreed number of videos or a monthly package"],
        ["Creative format", "Usually landscape or portrait stills and short motion, sized per screen", "16:9 for YouTube and podcast video, 9:16 for TikTok, Reels and Shorts"],
        ["Lifetime", "Ends when the booked flight ends", "Videos can keep being watched after publishing"],
        ["Measurement", "Estimated impressions and reach from the media owner", "Platform views, plus trackable links, codes and landing pages"],
        ["Pricing inputs", "Screen location, loop length, share of voice, flight dates, production", "Creator views, platform, niche, number of videos, usage rights"],
    ]
    return table(["Factor", "Street digital billboard (DOOH)", "Digital Creator Content Billboard Slot"], rows)


def city_page(c):
    s, name, region, country, ctx, spots, _ = c
    path = city_path(s)
    title = f"{name} Digital Billboard Costs and Slots"
    if len(title) > 60:
        title = f"{name} Digital Billboard Costs"
    desc = f"{name} digital billboard slots: where screens are, how street DOOH pricing works, and how the same budget compares with creator content billboard slots."
    if len(desc) > 160:
        desc = f"{name} digital billboard slots, how street DOOH pricing works, and how the same budget compares with creator content billboard slots."
    rel = related_cities(s)
    sections = [
        (f"Where digital billboards are in {name}",
         P(e(ctx)) + ul([e(x) for x in spots])
         + P("Screen availability, loop rules and pricing are set by each media owner, so ask for current availability and a written quote for the exact screens and dates you want.")),
        (f"What drives {name} digital billboard slot pricing",
         P("Street and transit DOOH prices are usually built from a few common inputs rather than a single list price:")
         + ul(["<strong>Screen and location:</strong> landmark and prime screens usually cost more than secondary panels.",
               "<strong>Loop length and share of voice:</strong> how often your creative plays within each rotation.",
               "<strong>Flight length and dates:</strong> number of weeks and seasonal or event peaks.",
               "<strong>Production and minimums:</strong> creative adaptation per screen size, and minimum spends set by the media owner.",
               "<strong>Buying route:</strong> direct booking with the media owner or programmatic DOOH through a demand-side platform."])
         + P(f"See the {A('/digital-billboards/cost/', 'digital billboard cost guide')} and {A('/digital-billboards/how-to-buy/', 'how to buy digital billboard slots')} for the full breakdown.")),
        (f"{name} street digital billboards vs creator content billboard slots",
         f'<p class="rq-label"><strong>{e(LABEL)}</strong></p>' + cmp_table(name)
         + P("Creator content billboard slots place a brand in the background of videos made by YouTubers, TikTokers, Instagram creators, streamers and podcasters. The audience can be anywhere, including viewers in "
             + e(name) + " who follow those creators.")),
        ("Plan and compare your budget",
         tool_links_p() + P("For creator-side pricing context, see the " + A("/rates/", "sponsorship rate and CPM benchmarks") + " and the " + A("/sponsors/", "brand sponsor directory") + ".")),
        ("Nearby and related city guides",
         ul([A(city_path(r), f"{CITY[r][1]} digital billboard costs") for r in rel] + [A("/digital-billboards/", "All digital billboard city guides")])),
    ]
    faq = [
        (f"How much does a digital billboard slot cost in {name}?",
         f"There is no single price. {name} digital billboard costs depend on the screen and location, loop length and share of voice, flight dates, production and the media owner's minimums. Request quotes for specific screens and dates."),
        (f"Where are the best-known digital billboard locations in {name}?",
         f"Well-known digital screen areas in {name} include " + ", ".join(spots[:-1]) + " and " + spots[-1] + "."),
        (f"What is a creator content billboard slot compared with a {name} street billboard?",
         "A street billboard is a fixed screen seen by people passing it. A creator content billboard slot is a brand product or logo placed in a creator's background, seen by that creator's audience across their videos."),
        ("Can I compare a street billboard budget with creator billboard slots?",
         "Yes. Enter your budget and your own CPM assumptions in the DOOH vs creator billboard slots calculator to see illustrative planning estimates side by side."),
        ("Are the figures on this page from a study?",
         "No. Any ranges shown are illustrative market planning ranges for budgeting, not cited studies. Always confirm pricing with media owners and creators."),
    ]
    return dict(path=path, name=f"{name} digital billboards", chip="City digital billboard guide", kind="city", parent=DB,
                title=title, desc=desc, h1=f"{name} digital billboard slots and costs",
                deck=f"How digital billboard slots work in {name}, what drives street DOOH pricing, and how the same budget compares with creator content billboard slots.",
                definition=f"A digital billboard slot in {name} is a share of play time on a digital screen, such as a street, transit or landmark display, usually sold by loop and share of voice. Digital Creator Content Billboard Slots place the brand in creator video backgrounds instead.",
                sections=sections, body=bridge(name, s), faq=faq,
                related=[T_DOOH, "/for-agencies/", CBS, "/digital-billboards/cost/"])


# ================================================================== digital billboards hub and guides
def city_directory():
    pills = ['<div class="sp-filters" id="db-filters" aria-label="Filter cities by region">',
             '<div class="sp-filter-row"><span class="sp-filter-label">Region</span><button type="button" class="sp-pill is-on" data-region="">All regions</button>'
             + "".join(f'<button type="button" class="sp-pill" data-region="{e(r)}">{e(r)}</button>' for r in REGIONS) + "</div>",
             "</div>",
             '<div class="sp-search"><label class="ad-search-label" for="db-search">Search cities and landmarks</label><input id="db-search" type="search" placeholder="e.g. London or Times Square" autocomplete="off" /></div>',
             '<p class="sp-count-row" id="db-count" role="status"></p>']
    cards = ['<div class="tg-hub-tools" id="db-grid">']
    for s, name, region, country, *_ in CITIES:
        cards.append(f'  <a class="tg-tool-card db-card" data-region="{e(region)}" data-name="{e((name + " " + country).lower())}" href="{city_path(s)}"><strong>{e(name)} digital billboards</strong><span>{e(region)} · {e(country)}</span><em>Open →</em></a>')
    cards.append("</div>")
    cards.append('<p class="sp-empty" id="db-empty" hidden>No cities match. Try another region or search term.</p>')
    js = """<script>
(function () {
  var region = '';
  var pills = document.querySelectorAll('#db-filters .sp-pill');
  var search = document.getElementById('db-search');
  function apply() {
    var q = (search.value || '').trim().toLowerCase();
    var n = 0;
    document.querySelectorAll('.db-card').forEach(function (c) {
      var ok = (!region || c.getAttribute('data-region') === region) && (!q || c.getAttribute('data-name').indexOf(q) >= 0);
      c.hidden = !ok; if (ok) n++;
    });
    document.getElementById('db-count').textContent = n + (n === 1 ? ' city or landmark guide' : ' city and landmark guides');
    document.getElementById('db-empty').hidden = n > 0;
  }
  pills.forEach(function (b) {
    b.addEventListener('click', function () {
      region = b.getAttribute('data-region');
      pills.forEach(function (o) { o.classList.toggle('is-on', o === b); });
      apply();
    });
  });
  search.addEventListener('input', apply);
  apply();
})();
</script>"""
    return "\n".join(pills + cards) + "\n" + js


QUICK_WIDGET = """        <section class="lp-calc ad-quick" aria-labelledby="qw-h">
          <h2 id="qw-h">Quick comparison: street billboard vs creator billboard slots</h2>
          <p class="rq-label"><strong>Illustrative market planning ranges for budgeting (not cited studies).</strong> Enter your own budget and CPM assumptions.</p>
          <div class="ad-quick-grid">
            <label>Campaign budget ($)
              <input id="qw-budget" type="number" inputmode="decimal" min="0" step="any" placeholder="e.g. 10000" />
            </label>
            <label>Street DOOH est. CPM ($)
              <input id="qw-dooh" type="number" inputmode="decimal" min="0" step="any" placeholder="e.g. 12" />
            </label>
            <label>Creator billboard est. CPM ($)
              <input id="qw-creator" type="number" inputmode="decimal" min="0" step="any" placeholder="e.g. 8" />
            </label>
          </div>
          <div class="tg-band" aria-live="polite">
            <div><span>Street DOOH est. impressions</span><strong id="qw-o-dooh">–</strong></div>
            <div><span>Creator slots est. impressions</span><strong id="qw-o-creator">–</strong></div>
            <div><span>Difference</span><strong id="qw-o-diff">–</strong></div>
          </div>
          <p class="tg-note" id="qw-msg">Enter a budget and both CPM assumptions to compare estimated impressions.</p>
          <div class="tg-actions">
            <a class="tg-btn tg-linkbtn" id="qw-link" href="/tools/dooh-vs-creator-calculator/">Open the full DOOH vs creator calculator</a>
          </div>
        </section>
        <script>
        (function () {
          var ids = ['qw-budget', 'qw-dooh', 'qw-creator'];
          function v(id) { var x = document.getElementById(id).value.trim(); if (x === '') return null; var n = Number(x); return isFinite(n) && n >= 0 ? n : NaN; }
          function f(n) { return new Intl.NumberFormat('en-US', { maximumFractionDigits: 0 }).format(n); }
          function calc() {
            var b = v('qw-budget'), d = v('qw-dooh'), c = v('qw-creator');
            var od = document.getElementById('qw-o-dooh'), oc = document.getElementById('qw-o-creator'), df = document.getElementById('qw-o-diff'), msg = document.getElementById('qw-msg');
            var q = new URLSearchParams();
            if (b !== null && !isNaN(b)) q.set('budget', String(b));
            if (d !== null && !isNaN(d) && d > 0) q.set('dooh', String(d));
            if (c !== null && !isNaN(c) && c > 0) q.set('creator', String(c));
            document.getElementById('qw-link').href = '/tools/dooh-vs-creator-calculator/' + (q.toString() ? '?' + q.toString() : '');
            if ([b, d, c].some(function (x) { return x !== null && isNaN(x); })) { od.textContent = oc.textContent = df.textContent = '–'; msg.textContent = 'Please enter positive numbers only.'; return; }
            if (b === null || !d || !c) { od.textContent = oc.textContent = df.textContent = '–'; msg.textContent = 'Enter a budget and both CPM assumptions to compare estimated impressions.'; return; }
            var id = b / d * 1000, ic = b / c * 1000;
            od.textContent = f(id); oc.textContent = f(ic);
            df.textContent = (ic - id >= 0 ? '+' : '') + f(ic - id);
            msg.textContent = 'Illustrative planning estimates only: impressions = budget ÷ CPM × 1,000.';
          }
          ids.forEach(function (id) { document.getElementById(id).addEventListener('input', calc); });
        })();
        </script>
"""

GUIDES = [
    ("/digital-billboards/cost/", "Digital billboard cost", "Digital Billboard Cost and Slot Pricing Guide",
     "How digital billboard slot pricing works: loop length, share of voice, prime vs secondary boards, production and minimums, compared with creator content billboard slots."),
    ("/digital-billboards/how-to-buy/", "How to buy digital billboard slots", "How to Buy Digital Billboard Slots: Step by Step",
     "Step-by-step guide to buying digital billboard slots directly or programmatically: planning, lead times, creative approvals and specs, compared with creator billboard slots."),
    ("/digital-billboards/specs-and-sizes/", "Digital billboard specs and sizes", "Digital Billboard Sizes, Aspect Ratios and Specs",
     "Digital billboard sizes and creative specs for highway bulletins, urban panels and transit screens, compared with 16:9 and 9:16 creator background surfaces."),
    ("/digital-billboards/programmatic-dooh/", "Programmatic DOOH", "Programmatic DOOH vs Creator Billboard Slots",
     "How programmatic DOOH buying works, how media buyers plan it, and how DOOH budgets can be combined with or shifted into creator video background billboard slots."),
]


def db_hub():
    body = ("        <section aria-labelledby=\"guides-h\">\n          <h2 id=\"guides-h\">Digital billboard buying guides</h2>\n"
            + bt.hub_cards([(g[0], g[2], g[3]) for g in GUIDES]) + "        </section>\n"
            + QUICK_WIDGET
            + "        <section aria-labelledby=\"cities-h\">\n          <h2 id=\"cities-h\">Digital billboard costs by city and landmark</h2>\n"
            + "          " + city_directory() + "\n        </section>\n" + bridge())
    sections = [
        ("How digital billboard slots work",
         P("A digital billboard is an LED or LCD screen in a public place: a roadside bulletin, an urban panel, a transit screen or a landmark spectacular. Because the screen rotates several ads, advertisers usually buy a <strong>slot</strong>, meaning a share of the play loop, for a set flight of days or weeks.")
         + ul(["<strong>Loop:</strong> the repeating sequence of ads on a screen.",
               "<strong>Slot:</strong> one position in that loop.",
               "<strong>Share of voice:</strong> the proportion of loop time your ad receives.",
               "<strong>Flight:</strong> the booked start and end dates."])),
        ("Traditional street and transit DOOH vs Digital Creator Content Billboard Slots",
         f'<p class="rq-label"><strong>{e(LABEL)}</strong></p>' + cmp_table("your target city")
         + P("Digital Creator Content Billboard Slots put a brand product or logo into the background of creator videos: studio walls, desk setups, podcast backdrops, gaming frames and lifestyle sets. Read the full definition on the "
             + A(CBS, "Digital Creator Content Billboard Slots guide") + ".")),
        ("Who this guide is for",
         P("Media buyers, OOH and DOOH agencies, influencer agencies, brand marketers and creators comparing physical digital billboard inventory with creator background placements. Agencies can see partner options on the "
           + A("/for-agencies/", "Billboard Slots for agencies") + " page.")),
    ]
    return dict(path="/digital-billboards/", name="Digital billboards", chip="Digital billboard guide", kind="dbhub",
                title="Digital Billboard Slots: Costs, Cities and Buying Guide",
                desc="Guide to buying digital billboard slots: how street and transit DOOH pricing works, costs by city, and how budgets compare with creator content billboard slots.",
                h1="Digital billboard slots: costs, cities and buying guide",
                deck="Understand how street and transit digital billboard slots are priced and bought, compare cities, and see how the same budget works in creator content billboard slots.",
                definition="A digital billboard slot is a share of play time on a digital out-of-home (DOOH) screen. Digital Creator Content Billboard Slots are brand placements in the background of creator videos, bought by creator, platform and number of videos.",
                sections=sections, body=body, faq=[
                    ("What is a digital billboard slot?", "It is a share of the rotating play loop on a digital screen, booked for a flight of days or weeks. The price depends on the screen, share of voice, dates and production."),
                    ("How much do digital billboard slots cost?", "Costs vary widely by city, screen, share of voice, season and media owner. Use the city guides to understand local context and request quotes for specific screens."),
                    ("What is the difference between DOOH and creator billboard slots?", "DOOH ads appear on fixed public screens. Creator billboard slots appear in the background of creator videos and reach that creator's audience, including after the original publish date."),
                    ("Can agencies buy creator billboard slots for clients?", "Yes. See Billboard Slots for agencies for multi-creator inventory, proposal tools and approval workflows."),
                ], related=["/for-agencies/", CBS, T_DOOH, "/for-brands/"])


def guide(path, name, title, desc, h1, deck, definition, sections, faq, related):
    return dict(path=path, name=name, chip="Digital billboard guide", kind="guide", parent=DB, title=title, desc=desc,
                h1=h1, deck=deck, definition=definition, sections=sections, body=bridge(), faq=faq, related=related)


def db_guides():
    others = lambda p: [g[0] for g in GUIDES if g[0] != p]
    out = []
    out.append(guide(
        GUIDES[0][0], GUIDES[0][1], GUIDES[0][2], GUIDES[0][3],
        "Digital billboard cost and slot pricing guide",
        "What goes into the price of a digital billboard slot, and how the same budget can be planned for creator content billboard slots.",
        "Digital billboard slot pricing is built from the screen and location, loop length and share of voice, flight dates, production and media owner minimums, rather than one fixed list price.",
        [
            ("How street DOOH pricing is structured",
             table(["Pricing input", "What it means", "Why it changes the cost"], [
                 ["Screen and location", "Landmark spectacular, prime roadside, urban panel or transit screen", "High-footfall and landmark screens usually command higher prices"],
                 ["Loop length", "How many ads rotate on the screen", "Shorter loops mean your ad plays more often"],
                 ["Share of voice", "Your proportion of loop time", "More share of voice means more plays and higher cost"],
                 ["Flight length and dates", "Days or weeks booked, and season", "Event periods and peak seasons can raise demand"],
                 ["Production", "Adapting creative to each screen size and format", "Multiple screen formats can mean multiple creative versions"],
                 ["Minimums", "Minimum spend or flight set by the media owner", "Can set the entry budget for a campaign"],
             ])),
            ("Common ways DOOH is priced",
             ul(["<strong>Per slot or per screen package:</strong> a fixed price for a share of voice on chosen screens for a flight.",
                 "<strong>CPM:</strong> a price per 1,000 estimated impressions, common in programmatic DOOH.",
                 "<strong>Network or package buys:</strong> a bundle of screens across an area or format."])
             + P("Ask media owners to state the share of voice, estimated impressions and how impressions are measured, so quotes can be compared.")),
            ("How creator content billboard slots are priced",
             P("Creator background slots are usually planned from the creator's typical views, the platform, the niche, the number of videos or months, and any usage rights. Creators often sell background slots as recurring packages. See "
               + A("/rates/", "sponsorship rate and CPM benchmarks") + " for illustrative planning ranges by platform and niche.")),
            ("Street DOOH vs creator billboard slots: cost planning comparison",
             f'<p class="rq-label"><strong>{e(LABEL)}</strong></p>' + cmp_table("your market")
             + tool_links_p()),
            ("Budget planning checklist",
             ul(["Define the goal: local awareness, launch moment, niche reach or measurable response.",
                 "List target locations or target creator audiences.",
                 "Request DOOH quotes with share of voice and impression methodology.",
                 "Estimate creator slot reach from typical views of shortlisted creators.",
                 "Compare both options on impressions, targeting, lifetime and attribution using the calculator."])),
        ],
        [("What affects digital billboard cost the most?", "Screen location, share of voice, flight dates and season, production requirements and media owner minimums."),
         ("Is DOOH priced per slot or per CPM?", "Both are used. Direct bookings are often sold as slots or packages, while programmatic DOOH commonly uses CPM."),
         ("How are creator billboard slots priced?", "Usually from the creator's typical views, platform, niche, number of videos and usage rights, often as recurring packages."),
         ("Are costs on this page from a study?", "No. Comparisons are qualitative, and any ranges elsewhere on the site are illustrative market planning ranges for budgeting, not cited studies.")],
        others(GUIDES[0][0]) + ["/digital-billboards/", T_DOOH, CBS]))
    out.append(guide(
        GUIDES[1][0], GUIDES[1][1], GUIDES[1][2], GUIDES[1][3],
        "How to buy digital billboard slots",
        "A step-by-step process for buying street and transit digital billboard slots directly or programmatically, and the faster creator billboard slot route.",
        "Buying digital billboard slots means choosing locations and formats, requesting availability and quotes from media owners or buying programmatically, approving creative to each screen spec, and confirming proof of play.",
        [
            ("Step by step: buying street and transit DOOH",
             ol(["<strong>Set the objective and market:</strong> locations, audience and dates.",
                 "<strong>Choose formats:</strong> roadside bulletins, urban panels, transit, mall or landmark screens.",
                 "<strong>Shortlist screens and media owners:</strong> check locations, loop lengths and audience estimates.",
                 "<strong>Request availability and quotes:</strong> ask for share of voice, flight dates, estimated impressions and minimums.",
                 "<strong>Or buy programmatically:</strong> use a demand-side platform that supports DOOH, with targeting by location, time and audience.",
                 "<strong>Prepare creative to spec:</strong> resolution, aspect ratio, file type, duration and motion rules for each screen.",
                 "<strong>Approve and schedule:</strong> media owners review creative for content rules before it runs.",
                 "<strong>Confirm delivery:</strong> request proof-of-play reports and reconcile delivery."])),
            ("Direct vs programmatic DOOH",
             table(["", "Direct booking", "Programmatic DOOH"], [
                 ["Best for", "Specific landmark or prime screens, guaranteed share of voice", "Flexible budgets, many screens, time and location targeting"],
                 ["Commitment", "Usually booked in advance for a flight", "Can be bought closer to the run date, subject to availability"],
                 ["Creative", "Adapted per screen spec", "Adapted per screen spec and platform rules"],
             ])),
            ("Lead times and approvals",
             P("Lead times depend on the media owner, screen and season. Landmark screens and peak periods are often booked further ahead. Build in time for creative adaptation and content approval.")),
            ("The creator billboard slot route",
             ol(["Choose platforms and niches that match the audience.",
                 "Shortlist creators and review their background surfaces.",
                 "Preview the placement: Billboard Slots places the brand product into a creator's existing video.",
                 "Agree slots, number of videos, disclosure and usage rights.",
                 "Approve the scene, publish and track views and responses."])
             + P("Agencies can plan multi-creator buys with the " + A(T_PLAN, "agency campaign planner") + " and prepare briefs with the " + A(T_BRIEF, "brief and IO generator") + ".")),
            ("Buying checklist",
             ul(["Objective, market and dates agreed", "Quotes list share of voice and impression method", "Creative specs collected for every screen", "Approval timelines confirmed", "Proof of play or reporting agreed", "Creator slot alternative compared"])),
        ],
        [("Can I buy a digital billboard slot directly?", "Yes. Media owners sell slots and packages directly, and many screens can also be bought programmatically through DOOH demand-side platforms."),
         ("How far in advance should I book?", "It varies by media owner, screen and season. Landmark screens and peak dates are often booked earlier, so ask for availability as soon as dates are known."),
         ("What approvals are needed?", "Media owners usually review creative against content rules and technical specs before it runs."),
         ("How do creator billboard slots differ to buy?", "You choose creators and platforms rather than screens, preview the placement in an existing video, and agree slots, videos, disclosure and usage rights.")],
        others(GUIDES[1][0]) + ["/digital-billboards/", "/for-agencies/", CBS]))
    out.append(guide(
        GUIDES[2][0], GUIDES[2][1], GUIDES[2][2], GUIDES[2][3],
        "Digital billboard sizes, aspect ratios and creative specs",
        "How screen formats and creative specs differ across DOOH, and how they compare with creator background surfaces in 16:9 and 9:16 video.",
        "Digital billboard specs depend on the screen: highway bulletins, urban panels and transit screens each have their own pixel dimensions, aspect ratios, file formats and motion rules set by the media owner.",
        [
            ("Common DOOH formats",
             table(["Format", "Typical orientation", "Creative notes"], [
                 ["Highway and roadside bulletins", "Landscape", "Large format viewed briefly from moving vehicles; keep copy short"],
                 ["Urban panels and street furniture", "Often portrait", "Seen by pedestrians and slow traffic; more time to read"],
                 ["Transit screens", "Landscape or portrait", "Stations, platforms and vehicles; dwell time varies"],
                 ["Landmark spectaculars", "Varies, sometimes custom shapes", "Often bespoke dimensions; confirm exact pixel size"],
                 ["Mall and venue screens", "Landscape or portrait", "Indoor lighting and viewing distance differ"],
             ]) + P("Always request the media owner's spec sheet for each screen: pixel dimensions, aspect ratio, file type, maximum file size, duration and whether motion or sound is allowed.")),
            ("Creative spec checklist",
             ul(["Exact pixel dimensions and aspect ratio", "Accepted file formats and maximum file size", "Slot duration and frames per second for motion", "Safe areas and legibility at viewing distance", "Content rules and approval requirements", "Delivery deadline and naming"])),
            ("Creator background surfaces: 16:9 and 9:16",
             table(["Surface", "Common video format", "Placement notes"], [
                 ["Studio wall", "16:9 YouTube and podcast video; 9:16 vertical clips", "Large, stable area behind the creator"],
                 ["Desk setup", "16:9 and 9:16", "Products on the desk or shelves stay in frame"],
                 ["Podcast backdrop", "16:9 multi-camera video", "Backdrop visible across long conversations"],
                 ["Gaming frame", "16:9 streams and videos", "Shelves, LED panels and wall frames around the setup"],
                 ["Kitchen or lifestyle set", "9:16 and 16:9", "Counters, shelves and walls in cooking and lifestyle content"],
                 ["Gym or fitness set", "9:16 and 16:9", "Walls, racks and equipment areas"],
             ])
             + P("Billboard Slots places a product image into a stable background area of a video the creator already made, so brands can review how it looks before agreeing a slot.")),
            ("Adapting one campaign across both",
             P("A DOOH creative built for a short glance rarely works unchanged as a background product. For creator slots, use the real product or a clean logo that reads naturally in the scene, and keep disclosure clear.")),
        ],
        [("What size is a digital billboard?", "There is no single size. Dimensions and aspect ratios vary by format and operator, so request the spec sheet for each screen."),
         ("Are digital billboards landscape or portrait?", "Roadside bulletins are usually landscape, while many urban panels are portrait. Transit and venue screens vary."),
         ("What format do creator billboard slots use?", "Creator videos are commonly 16:9 on YouTube and podcast video, and 9:16 on TikTok, Reels and Shorts."),
         ("Can the same creative run on DOOH and in creator videos?", "Sometimes brand assets can be reused, but each format has different viewing conditions, so adapt creative for each.")],
        others(GUIDES[2][0]) + ["/digital-billboards/", CBS, "/for-agencies/"]))
    out.append(guide(
        GUIDES[3][0], GUIDES[3][1], GUIDES[3][2], GUIDES[3][3],
        "Programmatic DOOH vs programmatic creator billboard slots",
        "How programmatic digital out-of-home buying works, and how media buyers can combine or shift DOOH budgets into creator video backgrounds.",
        "Programmatic DOOH buys digital screen inventory through automated platforms, often on a CPM basis with location and time targeting. Creator billboard slots buy background placements in creator videos, targeted by creator audience and niche.",
        [
            ("How programmatic DOOH works",
             ol(["A media buyer sets campaign parameters in a demand-side platform that supports DOOH.",
                 "Screens are targeted by location, venue type, time of day and available audience data.",
                 "Inventory is bought, often per 1,000 estimated impressions.",
                 "Creative is delivered to screens that match the targeting and specs.",
                 "Reporting covers plays and estimated impressions."])),
            ("Programmatic DOOH vs creator billboard slots",
             table(["Factor", "Programmatic DOOH", "Creator billboard slots"], [
                 ["Targeting", "Location, venue, time of day", "Creator niche, platform, audience interests and region"],
                 ["Context", "Public spaces and journeys", "Content the viewer chose to watch"],
                 ["Buying", "Automated, often CPM", "By creator, slot and number of videos or months"],
                 ["Creative review", "Media owner content rules", "Creator and brand scene review before publishing"],
                 ["Lifetime", "During the booked schedule", "While the video keeps being watched"],
             ])),
            ("Combining DOOH and creator billboard slots",
             ul(["<strong>Launch moments:</strong> use landmark DOOH for a visible local moment and creator slots for niche reach before and after.",
                 "<strong>Always-on niche reach:</strong> keep creator background slots running across recurring videos.",
                 "<strong>Retargeting paths:</strong> pair creator slots with trackable links or codes to measure response.",
                 "<strong>Budget tests:</strong> split a test budget and compare response by channel."])),
            ("Shifting part of a DOOH budget",
             P("If a campaign goal is niche reach, measurable response or longer content lifetime, planners can move part of the budget to creator background slots. Compare both with the "
               + A(T_DOOH, "DOOH vs creator calculator") + " and plan the creator side with the " + A(T_PLAN, "agency campaign planner") + ".")),
        ],
        [("What is programmatic DOOH?", "Buying digital out-of-home screen inventory through automated platforms, often on a CPM basis, with targeting such as location and time of day."),
         ("Can programmatic DOOH and creator slots run together?", "Yes. Many plans use DOOH for local visibility and creator slots for niche audiences and longer content lifetime."),
         ("How are creator billboard slots targeted?", "By choosing creators whose audience matches the brand, by platform, niche and audience region."),
         ("Where can agencies plan this?", "On the Billboard Slots for agencies page and with the agency campaign planner.")],
        others(GUIDES[3][0]) + ["/digital-billboards/", "/for-agencies/", T_DOOH]))
    return out


# ================================================================== agencies
AGENCY_CTA = """        <aside class="ad-bridge ad-partner" aria-labelledby="partner-h">
          <h2 id="partner-h">Become a Billboard Slots agency partner</h2>
          <p>Prepare a placed example for a client brand in seconds: upload a creator video and the brand's product image, and Billboard Slots places the product into a stable background scene. Then share the example in your proposal.</p>
          <div class="tg-actions">
            <a class="tg-btn tg-linkbtn" href="/#try">Try Billboard Slots on a client video</a>
            <a class="tg-btn tg-ghost tg-linkbtn" href="/for-brands/">How brands work with Billboard Slots</a>
          </div>
        </aside>
"""

AGENCY_TOOLS = [
    (T_DOOH, "DOOH vs creator billboard slots calculator", "Compare a street digital billboard budget with creator content billboard slots, and download a client slide as a PNG."),
    (T_PLAN, "Agency multi-creator campaign planner", "Split a client budget into media spend and agency fee, estimate creator slots and impressions, and export a media plan."),
    (T_BRIEF, "Agency campaign brief and IO generator", "Generate an agency-ready creator billboard brief and insertion order summary with approvals, usage rights and disclosure."),
]

TYPES = [
    ("influencer-agencies", "Influencer and creator marketing agencies", "Influencer Agencies: Creator Billboard Slots",
     "How influencer and creator marketing agencies can add background billboard slots to creator campaigns, package multi-creator inventory and pitch clients with placed examples.",
     "Influencer agencies already manage creator relationships, briefs and approvals. Background billboard slots add a placement format that sits inside the creator's scene across many videos.",
     ["Package recurring background slots alongside integrations and dedicated videos.",
      "Show clients a placed example in the creator's real setup before booking.",
      "Offer clients multi-creator packages across niches and platforms.",
      "Keep disclosure and brand-safety checks in the existing campaign workflow."],
     [["Creator sourcing", "Shortlist creators whose background surfaces are stable and visible", "Creator roster, niche fit, background visibility"],
      ["Client pitch", "Show placed examples and slot packages", "Media kit generator, placed example video"],
      ["Delivery", "Agree slots, videos, disclosure and approvals", "Brief and IO generator"],
      ["Reporting", "Collect views and responses per creator", "Platform analytics, trackable links"]]),
    ("media-buying-agencies", "Media buying and planning agencies", "Media Buying Agencies: Creator Billboard Slots",
     "How media buying and planning agencies can plan, compare and buy creator background billboard slots alongside DOOH, video and social inventory for clients.",
     "Media buying agencies plan channel mixes and buy inventory for clients. Creator billboard slots give planners a background placement format that can be compared with DOOH and video on reach, targeting and lifetime.",
     ["Compare street DOOH and creator slots on the same budget.",
      "Plan multi-creator buys by platform, niche and tier mix.",
      "Add creator background slots to cross-channel media plans.",
      "Use trackable links and codes for response measurement."],
     [["Planning", "Define audience, markets and channel mix", "DOOH vs creator calculator"],
      ["Allocation", "Set budget split, tier mix and agency fee", "Agency campaign planner"],
      ["Buying", "Agree creator slots, flights and usage rights", "Brief and IO generator"],
      ["Measurement", "Compare delivery and response by channel", "Views, links, codes"]]),
    ("ooh-dooh-agencies", "OOH and digital billboard agencies", "OOH and DOOH Agencies: Creator Billboard Slots",
     "How OOH and digital billboard agencies can extend campaigns into creator video backgrounds, offering clients creator content billboard slots alongside street and transit screens.",
     "OOH and DOOH agencies sell visibility in public spaces. Creator content billboard slots extend that billboard idea into the backgrounds of videos people choose to watch.",
     ["Offer clients a creator background option next to street and transit screens.",
      "Extend local DOOH campaigns to niche audiences online.",
      "Reuse billboard planning language: slots, flights, share of visibility.",
      "Compare budgets with a client-ready slide."],
     [["Client brief", "Map DOOH locations and online niche audiences", "Digital billboard city guides"],
      ["Comparison", "Show street vs creator slot planning estimates", "DOOH vs creator calculator"],
      ["Proposal", "Combine screens and creator slots in one plan", "Agency campaign planner"],
      ["Approvals", "Review scenes and creative with the client", "Brand safety playbook"]]),
    ("talent-management", "Creator talent management firms", "Talent Management: Creator Billboard Slots",
     "How creator talent managers can package background billboard slots for their roster, present slots to brands and agencies, and manage recurring placements.",
     "Talent managers represent creators and negotiate brand deals. Background slots let them offer brands a recurring placement in the creator's set without changing the content format.",
     ["List each creator's background surfaces: desk, shelf, wall frame, monitor, backdrop.",
      "Price recurring slot packages from the creator's typical views.",
      "Prepare placed examples for brand and agency conversations.",
      "Agree disclosure, exclusivity and usage rights per deal."],
     [["Inventory", "Catalogue background surfaces per creator", "Media kit generator"],
      ["Pricing", "Estimate slot packages from views and CPM assumptions", "Sponsorship calculator"],
      ["Sales", "Pitch brands and agencies with placed examples", "Pitch email generator"],
      ["Deal terms", "Confirm disclosure, usage and exclusivity", "FTC, ASA and EU disclosure playbook"]]),
    ("performance-marketing-agencies", "Performance and growth agencies", "Performance Agencies: Creator Billboard Slots",
     "How performance and growth agencies can test creator background billboard slots with trackable links, codes and landing pages, and compare results across creators.",
     "Performance agencies optimise spend against measurable responses. Creator background slots can be paired with trackable links, discount codes and dedicated landing pages to compare creators and niches.",
     ["Assign unique links or codes per creator.",
      "Test niches and platforms with small multi-creator flights.",
      "Compare response and cost per result across creators.",
      "Scale slots with creators that perform."],
     [["Setup", "Define conversion event and tracking", "Unique links, codes, landing pages"],
      ["Test", "Run a small multi-creator flight", "Agency campaign planner"],
      ["Analyse", "Compare views, clicks and conversions", "Analytics and attribution"],
      ["Scale", "Increase slots with stronger creators", "Recurring packages"]]),
    ("pr-creative-agencies", "PR, brand and creative agencies", "PR and Creative Agencies: Creator Billboard Slots",
     "How PR, brand and creative agencies can use creator background billboard slots for launches, product visibility and brand storytelling, with client approval workflows.",
     "PR, brand and creative agencies shape how products appear in culture and media. Creator background slots place the product naturally in creator scenes that audiences watch and share.",
     ["Support launches with product visibility in relevant creator scenes.",
      "Keep creative control through scene review and approvals.",
      "Match creators to brand tone and audience.",
      "Coordinate disclosure and usage rights with legal teams."],
     [["Concept", "Define the story and product role in the scene", "Campaign brief"],
      ["Creator fit", "Choose creators whose sets suit the brand", "Sponsor directory, niche guides"],
      ["Preview", "Review placed examples with the client", "Billboard Slots placement"],
      ["Launch", "Coordinate publishing, PR and disclosure", "Approval checklist"]]),
]

PLAYBOOKS = [
    ("multi-creator-buying", "Multi-creator buying", "How Agencies Buy Multi-Creator Billboard Slots",
     "A step-by-step workflow for agencies buying creator background billboard slots across multiple creators: planning, shortlisting, previews, terms, approvals and reporting."),
    ("agency-pricing-margins", "Agency pricing and margins", "Agency Pricing, Markup and Retainer Models",
     "How agencies can structure pricing, markup and retainers for creator billboard slot campaigns, with worked planning examples based on the numbers you enter."),
    ("client-pitch-playbook", "Client pitch playbook", "Pitching Creator Billboard Slots to Clients",
     "How agencies pitch Digital Creator Content Billboard Slots to clients: framing, placed examples, comparison slides, objection handling and next steps."),
    ("brand-safety-approvals", "Brand safety and approvals", "Brand Safety and Client Approval Workflows",
     "Brand safety, scene review and client approval workflow for agency-run creator billboard placements, with checklists for creators, scenes and content."),
    ("ftc-asa-disclosure", "Disclosure checklist", "FTC, ASA and EU Disclosure Checklist for Agencies",
     "Disclosure checklist for agency-run creator billboard placements under US FTC, UK ASA and CAP, and EU rules, with platform disclosure settings and review steps."),
    ("billboard-slots-vs-midroll", "Billboard slots vs mid-roll", "Creator Billboard Slots vs Mid-Roll Reads",
     "Compare creator background billboard slots with traditional mid-roll sponsor reads for agency media plans: format, viewer experience, lifetime, pricing approach and measurement."),
]
PB = {p[0]: f"/for-agencies/playbooks/{p[0]}/" for p in PLAYBOOKS}
TY = {t[0]: f"/for-agencies/{t[0]}/" for t in TYPES}


def agency_hub():
    body = ("        <section aria-labelledby=\"ag-tools-h\">\n          <h2 id=\"ag-tools-h\">Agency and media buyer tools</h2>\n"
            + bt.hub_cards(AGENCY_TOOLS) + "        </section>\n"
            + "        <section aria-labelledby=\"ag-types-h\">\n          <h2 id=\"ag-types-h\">Billboard Slots by agency type</h2>\n"
            + bt.hub_cards([(TY[t[0]], t[1], t[3]) for t in TYPES]) + "        </section>\n"
            + "        <section aria-labelledby=\"ag-pb-h\">\n          <h2 id=\"ag-pb-h\">Agency playbooks</h2>\n"
            + bt.hub_cards([(PB[p[0]], p[2], p[3]) for p in PLAYBOOKS]) + "        </section>\n" + AGENCY_CTA)
    sections = [
        ("Why agencies work with Billboard Slots",
         table(["Agency need", "How Billboard Slots helps"], [
             ["Multi-client creator inventory", "Background billboard slots can be planned across creators, niches and platforms for different clients"],
             ["White-label proposals", "Download client slides and media plans as PNG or PDF from the agency tools, and add your agency branding when editing"],
             ["Agency margin and retainer models", "Plan media spend and agency fees separately with the campaign planner"],
             ["Fast creative turnaround", "Place a brand product into a creator's existing video to preview the slot before booking"],
             ["Brand-safety approval workflow", "Review scenes and placed examples with clients before publishing"],
         ])),
        ("How an agency partnership works",
         ol(["<strong>Plan:</strong> define client goals, platforms and niches, and compare with other channels.",
             "<strong>Preview:</strong> create placed examples of the client's product in creator videos.",
             "<strong>Propose:</strong> build a media plan and client slide with the agency tools.",
             "<strong>Agree:</strong> confirm slots, flights, disclosure, usage rights and approvals in a brief and insertion order.",
             "<strong>Deliver and report:</strong> track views and responses per creator and report to the client."])),
        ("Comparing with digital billboards",
         P("Clients who ask about digital billboards can compare street DOOH with creator content billboard slots using the "
           + A("/digital-billboards/", "digital billboard slots guide") + " and the " + A(T_DOOH, "DOOH vs creator calculator") + ". The category is defined on the "
           + A(CBS, "Digital Creator Content Billboard Slots") + " page.")),
    ]
    return dict(path="/for-agencies/", name="For agencies", chip="For agencies", kind="agencyhub",
                title="Billboard Slots for Agencies: Creator Billboard Inventory",
                desc="For influencer, media buying, OOH, talent, performance and PR agencies: multi-creator background billboard slots, proposal tools and approval workflows.",
                h1="Billboard Slots for agencies",
                deck="Plan, preview and propose Digital Creator Content Billboard Slots for multiple clients with agency tools, playbooks and approval workflows.",
                definition="Billboard Slots for agencies helps influencer, media buying, OOH/DOOH, talent management, performance and PR agencies plan and present background billboard slots in creator videos for their clients.",
                sections=sections, body=body, faq=[
                    ("Which agencies is this for?", "Influencer and creator marketing agencies, media buying and planning agencies, OOH and DOOH agencies, talent management firms, performance and growth agencies, and PR, brand and creative agencies."),
                    ("Can agencies create client proposals?", "Yes. The agency campaign planner and DOOH vs creator calculator export PNG client slides and media plans, and the planner and brief generator support print or save as PDF."),
                    ("How do agencies preview a placement?", "Upload a creator video and the client's product image to Billboard Slots, which places the product into a stable background scene for review."),
                    ("How do agencies get in touch?", "Start by creating a placed example with the Try it flow on the homepage, or read how brands work with Billboard Slots."),
                ], related=[CBS, "/digital-billboards/", "/tools/", "/for-brands/"])


def type_page(t):
    s, name, title, desc, intro, benefits, rows = t
    others = [TY[o[0]] for o in TYPES if o[0] != s][:3]
    sections = [
        (f"How {name.lower()} use creator billboard slots", P(e(intro)) + ul([e(b) for b in benefits])),
        ("Workflow by stage", table(["Stage", "What the agency does", "Useful inputs and tools"], [[e(a), e(b), e(c)] for a, b, c in rows])),
        ("Agency tools", tool_links_p()),
        ("Relevant playbooks", ul([A(PB[p[0]], p[2]) for p in PLAYBOOKS])),
    ]
    return dict(path=TY[s], name=name[0].upper() + name[1:], chip="For agencies", kind="agency", parent=FA,
                title=title, desc=desc, h1=f"Billboard Slots for {name.lower()}",
                deck=intro, definition=intro,
                sections=sections, body=AGENCY_CTA, faq=[
                    (f"What are creator billboard slots for {name.lower()}?", "They are brand products or logos placed in the background of creator videos, such as studio walls, desk setups and podcast backdrops, across an agreed number of videos."),
                    ("Can we present these to clients under our own proposal?", "Yes. Export client slides and media plans from the agency tools and add your agency branding when editing the exported files."),
                    ("How do we handle disclosure?", "Follow the disclosure rules for the client's market and platform settings. The FTC, ASA and EU disclosure playbook lists the checks."),
                    ("Which tools help plan a campaign?", "The DOOH vs creator calculator, the agency multi-creator campaign planner and the brief and insertion order generator."),
                ], related=["/for-agencies/"] + others + [T_PLAN])


def playbook(p):
    s, name, title, desc = p
    path = PB[s]
    if s == "multi-creator-buying":
        sections = [
            ("Step-by-step multi-creator buying workflow",
             ol(["<strong>Brief:</strong> capture client goals, audience, platforms, markets, flight dates and brand-safety rules.",
                 "<strong>Budget split:</strong> separate media spend from agency fee and decide the tier mix.",
                 "<strong>Shortlist:</strong> choose creators by niche, platform, typical views and visible background surfaces.",
                 "<strong>Preview:</strong> create placed examples of the client's product in shortlisted creators' videos.",
                 "<strong>Negotiate:</strong> agree slots, number of videos, price, disclosure, usage rights and exclusivity.",
                 "<strong>Approve:</strong> run scene review with the client before publishing.",
                 "<strong>Publish and track:</strong> confirm disclosure, collect links and record views.",
                 "<strong>Report:</strong> summarise delivery and response per creator and recommend next flights."])),
            ("Planning table",
             table(["Input", "Question to answer", "Tool"], [
                 ["Client budget", "How much is available in total?", A(T_PLAN, "Campaign planner")],
                 ["Agency fee", "What fee or markup applies?", A(T_PLAN, "Campaign planner")],
                 ["Tier mix", "Micro, mid or macro creators?", A(T_PLAN, "Campaign planner")],
                 ["Channel comparison", "How does this compare with DOOH?", A(T_DOOH, "DOOH vs creator calculator")],
                 ["Terms", "What approvals, rights and disclosure apply?", A(T_BRIEF, "Brief and IO generator")],
             ])),
            ("Checklist before booking",
             ul(["Client brief approved", "Budget split agreed", "Creators shortlisted with background surfaces reviewed", "Placed examples prepared", "Disclosure and usage rights agreed", "Approval rounds scheduled"])),
        ]
    elif s == "agency-pricing-margins":
        sections = [
            ("Common agency pricing models",
             table(["Model", "How it works", "Best for"], [
                 ["Percentage fee", "Agency fee is a percentage of media spend", "Campaign-based buys"],
                 ["Markup", "Agency adds a margin on creator costs before quoting the client", "Reselling creator inventory"],
                 ["Retainer", "Fixed monthly fee for planning and managing ongoing slots", "Always-on multi-creator programmes"],
                 ["Project fee", "Fixed fee for a defined campaign scope", "One-off launches"],
                 ["Hybrid", "Retainer plus a smaller campaign fee", "Long-term clients with periodic launches"],
             ])),
            ("Worked planning example",
             P("Example using round numbers for illustration: a client budget of $20,000 with a 15% agency management fee gives an agency fee of $3,000 and working media spend of $17,000. Enter your own figures in the "
               + A(T_PLAN, "agency campaign planner") + " to calculate media spend, fee, estimated slots and impressions.")),
            ("Margin checklist",
             ul(["State whether fees are included in or added to the client budget.",
                 "Separate creator costs, production, usage rights and agency fees in proposals.",
                 "Agree payment schedule and cancellation terms.",
                 "Review margins per client and per campaign after delivery."])),
        ]
    elif s == "client-pitch-playbook":
        sections = [
            ("Pitch structure",
             ol(["<strong>Client goal:</strong> restate the audience and objective.",
                 "<strong>The format:</strong> explain creator background billboard slots in one sentence.",
                 "<strong>Show, don't tell:</strong> present a placed example in a real creator setup.",
                 "<strong>Compare:</strong> show the DOOH vs creator comparison slide for the same budget.",
                 "<strong>Plan:</strong> present creators, tier mix, slots, flight and estimated impressions.",
                 "<strong>Controls:</strong> explain brand safety, approvals and disclosure.",
                 "<strong>Next step:</strong> propose a test flight and reporting plan."])),
            ("Common client questions",
             table(["Question", "How to answer"], [
                 ["Will viewers notice it?", "Background slots stay visible in the scene across the video without interrupting it; show a placed example."],
                 ["How is it different from a billboard?", "It appears in content viewers choose to watch, targeted by creator audience rather than location."],
                 ["How is it disclosed?", "Through platform disclosure settings and clear labels, following local rules."],
                 ["How do we measure it?", "Platform views plus trackable links, codes and landing pages."],
             ])),
            ("Pitch assets", tool_links_p() + P("Also useful: " + A("/tools/media-kit-generator/", "media kit generator") + " and " + A("/sponsors/", "brand sponsor directory") + ".")),
        ]
    elif s == "brand-safety-approvals":
        sections = [
            ("Approval workflow",
             ol(["<strong>Brand rules:</strong> collect client do's and don'ts, restricted categories and tone.",
                 "<strong>Creator review:</strong> check recent content, audience fit and past sponsorships.",
                 "<strong>Scene review:</strong> check the background surface, nearby objects and on-screen text.",
                 "<strong>Placement preview:</strong> review the placed example for size, position and realism.",
                 "<strong>Client approval:</strong> record approval or requested changes.",
                 "<strong>Final check:</strong> confirm disclosure and publishing details before release."])),
            ("Brand safety checklist",
             table(["Area", "Check"], [
                 ["Creator", "Content history fits the brand; no conflicting sponsors"],
                 ["Scene", "Background is stable, uncluttered and appropriate"],
                 ["Neighbours", "No competing brands or unsuitable items near the slot"],
                 ["Product", "Placement looks natural and is not misleading"],
                 ["Disclosure", "Paid partnership is disclosed as required"],
                 ["Approvals", "Client sign-off recorded with date and version"],
             ])),
            ("Tools", P("Capture brand-safety rules in the " + A(T_BRIEF, "agency brief and IO generator") + ". Read more in " + A("/blog/brand-safety-creator-product-placement/", "brand safety in creator product placement") + ".")),
        ]
    elif s == "ftc-asa-disclosure":
        sections = [
            ("Disclosure checklist by region",
             table(["Region", "Key expectation", "Agency check"], [
                 ["US (FTC)", "Material connections between brands and endorsers should be disclosed clearly", "Confirm a clear disclosure and platform paid partnership label"],
                 ["UK (ASA and CAP)", "Ads should be obviously identifiable; influencer ads need clear labels such as 'Ad'", "Check labels are prominent and upfront on each platform"],
                 ["EU", "Unfair commercial practices rules and national guidance require advertising to be identifiable", "Check local guidance in each target market"],
                 ["Global campaigns", "Apply the strictest relevant rule across markets", "Use a disclosure plan per market and platform"],
             ]) + P("This is an informational checklist, not legal advice. Check current regulator guidance and platform policies.")),
            ("Agency review steps",
             ul(["Confirm the commercial relationship and who is responsible for disclosure.",
                 "Agree disclosure wording and placement for each platform.",
                 "Turn on platform paid partnership or branded content settings.",
                 "Review published posts and keep records of approvals."])),
            ("Further reading", P(A("/blog/disclosure-rules-for-product-placement/", "Disclosure rules for product placement") + " and " + A("/blog/ftc-asa-eu-disclosure-differences/", "FTC, ASA and EU disclosure differences") + ".")),
        ]
    else:
        sections = [
            ("Side-by-side comparison",
             table(["Factor", "Creator billboard slot", "Mid-roll sponsor read"], [
                 ["Format", "Product or logo in the background scene", "Spoken or presented sponsor segment"],
                 ["Viewer experience", "Stays in the scene without interrupting", "Interrupts content for the segment"],
                 ["Repetition", "Can appear across many videos in the same setup", "Usually one segment per video"],
                 ["Pricing approach", "Often planned as recurring slot packages", "Often planned per segment from views and CPM"],
                 ["Measurement", "Views plus links or codes", "Views plus links, codes or segment retention"],
             ])),
            ("When each fits a media plan",
             ul(["<strong>Billboard slots:</strong> ongoing visibility, product presence and recurring packages.",
                 "<strong>Mid-roll reads:</strong> detailed product explanation, offers and calls to action.",
                 "<strong>Combined:</strong> background slot for presence plus a read for explanation."])),
            ("Planning", P("Compare formats with creators' own numbers in the " + A("/tools/sponsorship-calculator/", "sponsorship calculator") + " and see " + A("/compare/background-ads-vs-midroll-sponsors/", "background ads vs mid-roll sponsors") + ".")),
        ]
    others = [PB[o[0]] for o in PLAYBOOKS if o[0] != s][:3]
    return dict(path=path, name=name, chip="Agency playbook", kind="playbook", parent=FA,
                title=title, desc=desc, h1=title[0].upper() + title[1:].lower() if s != "ftc-asa-disclosure" else "FTC, ASA and EU disclosure checklist for agencies",
                deck=desc, definition=desc,
                sections=sections, body=tool_links_block(), faq=[
                    ("Who is this playbook for?", "Agencies planning or running creator background billboard slot campaigns for clients, including influencer, media buying, OOH, talent, performance and PR agencies."),
                    ("Which tools support this workflow?", "The DOOH vs creator calculator, the agency multi-creator campaign planner and the agency brief and insertion order generator."),
                    ("Are planning figures guaranteed?", "No. Calculator outputs are illustrative planning estimates based on the numbers you enter."),
                ], related=["/for-agencies/"] + others + [CBS])


def tool_links_block():
    return '        <div class="article-body lp-body">\n          ' + tool_links_p() + "\n        </div>\n"


# ================================================================== tools
CITY_OPTS = '<option value="">Choose a city or market (optional)</option>' + "".join(
    f'<option value="{s}">{e(n)}</option>' for s, n, *_ in CITIES) + '<option value="other">Other market</option>'

PLAT_OPTS = '<option value="">Choose a platform (optional)</option>' + "".join(
    f'<option value="{v}">{t}</option>' for v, t in [("youtube", "YouTube"), ("tiktok", "TikTok"), ("instagram", "Instagram"), ("podcast", "Podcasts"), ("twitch", "Twitch"), ("newsletter", "Newsletters")])

NICHE_OPTS = '<option value="">Choose a niche (optional)</option>' + "".join(
    f'<option value="{v}">{t}</option>' for v, t in [("tech", "Tech"), ("finance", "Finance"), ("business", "Business"), ("gaming", "Gaming"), ("fitness", "Fitness"), ("beauty", "Beauty"), ("food", "Food"), ("travel", "Travel"), ("education", "Education"), ("lifestyle", "Lifestyle")])

JS_COMMON = r"""
          function $(id) { return document.getElementById(id); }
          function num(id) { var v = $(id).value.trim(); if (v === '') return null; var n = Number(v); return isFinite(n) ? n : NaN; }
          function intf(n) { return new Intl.NumberFormat('en-US', { maximumFractionDigits: 0 }).format(n); }
          function money(n) { return new Intl.NumberFormat('en-US', { style: 'currency', currency: 'USD', maximumFractionDigits: 0 }).format(n); }
          function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
          function copyText(text, done) {
            if (navigator.clipboard && navigator.clipboard.writeText) { navigator.clipboard.writeText(text).then(done, function () { window.prompt('Copy this', text); done(); }); }
            else { window.prompt('Copy this', text); done(); }
          }
          function download(c, name, done, fail) {
            c.toBlob(function (b) {
              if (!b) { fail(); return; }
              var a = document.createElement('a'); a.href = URL.createObjectURL(b); a.download = name;
              document.body.appendChild(a); a.click(); document.body.removeChild(a);
              setTimeout(function () { URL.revokeObjectURL(a.href); }, 2000);
              done();
            }, 'image/png');
          }
          function whenFonts(fn) { if (document.fonts && document.fonts.ready) { document.fonts.ready.then(fn, fn); } else fn(); }
          function slideHeader(x, W, title, sub) {
            x.fillStyle = '#ffffff'; x.fillRect(0, 0, W, x.canvas.height);
            var g = x.createLinearGradient(0, 0, W, 0); g.addColorStop(0, '#8e2fe3'); g.addColorStop(1, '#e0219a');
            x.fillStyle = g; x.fillRect(0, 0, W, 170);
            x.fillStyle = '#ffffff'; x.font = '600 50px Fredoka, Inter, sans-serif'; x.fillText(title, 60, 92, W - 120);
            x.font = '500 26px Inter, sans-serif'; x.fillText(sub, 60, 138, W - 120);
          }
          function slideFooter(x, W, H, note) {
            x.fillStyle = '#4a3d5c'; x.font = '400 20px Inter, sans-serif'; x.fillText(note, 60, H - 62, W - 120);
            x.fillStyle = '#6d1fc0'; x.font = '600 24px Inter, sans-serif'; x.fillText('billboardslots.com', 60, H - 26);
          }
          function wrap(x, text, maxW) {
            var words = String(text).split(/\s+/), lines = [], line = '';
            words.forEach(function (w) { var t = line ? line + ' ' + w : w; if (x.measureText(t).width > maxW && line) { lines.push(line); line = w; } else line = t; });
            if (line) lines.push(line); return lines;
          }
          function setSelect(id, v) { var el = $(id); if ([].some.call(el.options, function (o) { return o.value === v; })) el.value = v; }
          function setNum(id, v) { if (v !== null && v.trim() !== '' && isFinite(Number(v))) $(id).value = v; }
"""

DOOH_BODY = """        <section class="lp-calc" aria-labelledby="dc-h">
          <h2 id="dc-h">Compare a digital billboard budget with creator billboard slots</h2>
          <div class="lp-calc-grid">
            <div class="lp-fields tg-fields">
              <label>Campaign budget ($)
                <input id="dc-budget" type="number" inputmode="decimal" min="0" step="any" placeholder="e.g. 10000" />
              </label>
              <label>Target city or market <span class="tg-note" style="font-weight:400">optional</span>
                <select id="dc-city">""" + CITY_OPTS + """</select>
              </label>
              <label>Other market name <span class="tg-note" style="font-weight:400">optional</span>
                <input id="dc-market" type="text" maxlength="60" placeholder="e.g. Nordics or nationwide" />
              </label>
              <label>Street DOOH est. CPM ($)
                <input id="dc-dooh" type="number" inputmode="decimal" min="0" step="any" placeholder="e.g. 12" />
              </label>
              <label>Creator billboard est. CPM ($)
                <input id="dc-creator" type="number" inputmode="decimal" min="0" step="any" placeholder="e.g. 8" />
              </label>
              <label>Campaign weeks
                <input id="dc-weeks" type="number" inputmode="numeric" min="1" step="1" placeholder="e.g. 4" />
              </label>
              <label>Target platform <span class="tg-note" style="font-weight:400">optional</span>
                <select id="dc-platform">""" + PLAT_OPTS + """</select>
              </label>
              <label>Target niche <span class="tg-note" style="font-weight:400">optional</span>
                <select id="dc-niche">""" + NICHE_OPTS + """</select>
              </label>
              <div class="tg-actions tg-noprint">
                <button type="button" class="tg-btn" id="dc-png">Download client slide (PNG)</button>
                <button type="button" class="tg-btn tg-ghost" id="dc-share">Copy shareable comparison link</button>
                <button type="button" class="lp-reset" id="dc-reset">Clear</button>
              </div>
              <p class="tg-status" id="dc-status" role="status"></p>
            </div>
            <div class="lp-out" aria-live="polite" id="dc-out">
              <p class="tg-out-title" id="dc-title">Side-by-side comparison</p>
              <p class="tg-note" id="dc-msg">Enter a budget and both CPM assumptions to see the comparison.</p>
              <div class="ad-compare">
                <div class="ad-card">
                  <h3>Street digital billboard (DOOH)</h3>
                  <dl>
                    <div><dt>Estimated impressions</dt><dd id="dc-d-imp">–</dd></div>
                    <div><dt>Reach efficiency (impressions per $1,000)</dt><dd id="dc-d-eff">–</dd></div>
                    <div><dt>Est. impressions per week</dt><dd id="dc-d-week">–</dd></div>
                    <div><dt>Lifetime</dt><dd>Fixed loop: ends when the booked flight ends</dd></div>
                    <div><dt>Targeting precision</dt><dd>Location and time of day</dd></div>
                    <div><dt>Attribution</dt><dd>Estimated impressions; limited direct response tracking</dd></div>
                  </dl>
                </div>
                <div class="ad-card ad-card-hl">
                  <h3>Digital Creator Content Billboard Slots</h3>
                  <dl>
                    <div><dt>Estimated impressions</dt><dd id="dc-c-imp">–</dd></div>
                    <div><dt>Reach efficiency (impressions per $1,000)</dt><dd id="dc-c-eff">–</dd></div>
                    <div><dt>Est. impressions per week</dt><dd id="dc-c-week">–</dd></div>
                    <div><dt>Lifetime</dt><dd>Evergreen video tail: videos can keep being watched after publishing</dd></div>
                    <div><dt>Targeting precision</dt><dd>Creator niche, platform and audience interests</dd></div>
                    <div><dt>Attribution</dt><dd>Platform views plus trackable links, codes and landing pages</dd></div>
                  </dl>
                </div>
              </div>
              <p class="rq-label"><strong>Illustrative market planning ranges for budgeting (not cited studies).</strong> Results are calculated only from the budget and CPM assumptions you enter.</p>
              <p class="tg-made">billboardslots.com</p>
            </div>
          </div>
        </section>
        <script>
        (function () {""" + JS_COMMON + r"""
          var ids = { budget: 'dc-budget', city: 'dc-city', market: 'dc-market', dooh: 'dc-dooh', creator: 'dc-creator', weeks: 'dc-weeks', platform: 'dc-platform', niche: 'dc-niche' };
          var state = {};
          function selText(id) { var el = $(id); return el.value ? el.options[el.selectedIndex].text : ''; }
          function marketName() { var m = $('dc-market').value.trim(); if (m) return m; var c = $('dc-city').value; return c && c !== 'other' ? selText('dc-city') : ''; }
          function calc() {
            var b = num('dc-budget'), d = num('dc-dooh'), c = num('dc-creator'), w = num('dc-weeks');
            var msg = $('dc-msg');
            var bad = [b, d, c, w].some(function (x) { return x !== null && (isNaN(x) || x < 0); }) || (d !== null && d === 0) || (c !== null && c === 0);
            var di = null, ci = null;
            if (bad) msg.textContent = 'Please enter positive numbers, with CPM assumptions above zero.';
            else if (b === null || d === null || c === null) msg.textContent = 'Enter a budget and both CPM assumptions to see the comparison.';
            else { di = b / d * 1000; ci = b / c * 1000; msg.textContent = 'Illustrative planning estimates: impressions = budget ÷ CPM × 1,000.'; }
            $('dc-d-imp').textContent = di === null ? '–' : intf(di);
            $('dc-c-imp').textContent = ci === null ? '–' : intf(ci);
            $('dc-d-eff').textContent = di === null ? '–' : intf(1000000 / d);
            $('dc-c-eff').textContent = ci === null ? '–' : intf(1000000 / c);
            var wk = w !== null && w > 0 ? w : null;
            $('dc-d-week').textContent = di === null || wk === null ? '–' : intf(di / wk);
            $('dc-c-week').textContent = ci === null || wk === null ? '–' : intf(ci / wk);
            var mn = marketName();
            var extra = [selText('dc-platform'), selText('dc-niche')].filter(Boolean).join(' · ');
            $('dc-title').textContent = 'Side-by-side comparison' + (mn ? ': ' + mn : '') + (b !== null && !isNaN(b) ? ' · ' + money(b) + ' budget' : '') + (extra ? ' · ' + extra : '');
            state = { di: di, ci: ci, b: b, d: d, c: c, w: wk, mn: mn, extra: extra };
            writeUrl();
          }
          function writeUrl() {
            var q = new URLSearchParams();
            Object.keys(ids).forEach(function (k) { var v = $(ids[k]).value.trim(); if (v !== '') q.set(k, v); });
            var s = q.toString();
            history.replaceState(null, '', location.pathname + (s ? '?' + s : ''));
          }
          function readUrl() {
            var q = new URLSearchParams(location.search);
            Object.keys(ids).forEach(function (k) {
              if (!q.has(k)) return;
              var el = $(ids[k]), v = q.get(k);
              if (el.tagName === 'SELECT') setSelect(ids[k], v); else if (el.type === 'number') setNum(ids[k], v); else el.value = v;
            });
          }
          function drawSlide() {
            var W = 1200, H = 675, cv = document.createElement('canvas'); cv.width = W; cv.height = H;
            var x = cv.getContext('2d');
            var sub = [(state.mn ? 'Market: ' + state.mn : ''), (state.b !== null && !isNaN(state.b) ? 'Budget: ' + money(state.b) : ''), (state.w ? state.w + ' weeks' : ''), state.extra].filter(Boolean).join('   ·   ') || 'Street DOOH vs creator content billboard slots';
            slideHeader(x, W, 'Digital billboard vs creator billboard slots', sub);
            var cols = [[60, 'Street digital billboard (DOOH)', '#faf6fc', state.di, state.d, 'Fixed loop: ends with the flight', 'Location and time of day', 'Estimated impressions'],
                        [620, 'Creator content billboard slots', '#f3fbd6', state.ci, state.c, 'Evergreen video tail after publishing', 'Creator niche, platform, audience', 'Views plus links, codes, landing pages']];
            cols.forEach(function (c) {
              var X = c[0];
              x.fillStyle = c[2]; x.fillRect(X, 200, 520, 380);
              x.fillStyle = '#1d1428'; x.font = '700 26px Inter, sans-serif'; x.fillText(c[1], X + 24, 240, 472);
              x.fillStyle = '#4a3d5c'; x.font = '500 20px Inter, sans-serif'; x.fillText('Estimated impressions' + (c[4] ? ' (CPM ' + money(c[4]) + ')' : ''), X + 24, 282);
              x.fillStyle = '#6d1fc0'; x.font = '700 54px Inter, sans-serif'; x.fillText(c[3] === null ? '–' : intf(c[3]), X + 24, 340);
              x.fillStyle = '#4a3d5c'; x.font = '500 20px Inter, sans-serif'; x.fillText('Reach efficiency per $1,000', X + 24, 382);
              x.fillStyle = '#1d1428'; x.font = '600 26px Inter, sans-serif'; x.fillText(c[3] === null ? '–' : intf(1000000 / c[4]), X + 24, 414);
              x.fillStyle = '#1d1428'; x.font = '500 20px Inter, sans-serif';
              x.fillText('Lifetime: ' + c[5], X + 24, 462, 472);
              x.fillText('Targeting: ' + c[6], X + 24, 496, 472);
              x.fillText('Attribution: ' + c[7], X + 24, 530, 472);
            });
            slideFooter(x, W, H, 'Illustrative planning estimates from the budget and CPM assumptions entered. Not cited studies.');
            return cv;
          }
          $('dc-png').addEventListener('click', function () {
            whenFonts(function () { try { download(drawSlide(), 'dooh-vs-creator-billboard-slots.png', function () { $('dc-status').textContent = 'Client slide PNG downloaded.'; }, function () { $('dc-status').textContent = 'Could not create the PNG.'; }); } catch (err) { $('dc-status').textContent = 'Could not create the PNG.'; } });
          });
          $('dc-share').addEventListener('click', function () { writeUrl(); copyText(location.href, function () { $('dc-status').textContent = 'Shareable comparison link copied.'; }); });
          $('dc-reset').addEventListener('click', function () { Object.keys(ids).forEach(function (k) { $(ids[k]).value = ''; }); $('dc-status').textContent = ''; calc(); });
          Object.keys(ids).forEach(function (k) { $(ids[k]).addEventListener('input', calc); $(ids[k]).addEventListener('change', calc); });
          readUrl();
          calc();
        })();
        </script>
"""

PLAN_BODY = """        <section class="lp-calc" aria-labelledby="ap-h" id="ap-plan">
          <h2 id="ap-h">Plan a multi-creator billboard slot campaign</h2>
          <div class="lp-calc-grid">
            <div class="lp-fields tg-fields tg-noprint">
              <label>Agency name <span class="tg-note" style="font-weight:400">optional, shown on the media plan</span>
                <input id="ap-agency" type="text" maxlength="60" placeholder="e.g. Northside Media" />
              </label>
              <label>Client or brand name <span class="tg-note" style="font-weight:400">optional</span>
                <input id="ap-client" type="text" maxlength="60" placeholder="e.g. Client brand" />
              </label>
              <label>Client budget ($)
                <input id="ap-budget" type="number" inputmode="decimal" min="0" step="any" placeholder="e.g. 20000" />
              </label>
              <label>Agency management fee (%)
                <input id="ap-fee" type="number" inputmode="decimal" min="0" max="100" step="any" placeholder="e.g. 15" />
              </label>
              <label>Primary platform
                <select id="ap-platform">""" + PLAT_OPTS.replace("Choose a platform (optional)", "Choose a platform") + """</select>
              </label>
              <label>Target niche
                <select id="ap-niche">""" + NICHE_OPTS.replace("Choose a niche (optional)", "Choose a niche") + """</select>
              </label>
              <fieldset class="tg-checks">
                <legend>Creator tier mix</legend>
                <label><input type="checkbox" id="ap-micro" value="micro" /> Micro creators (10K–50K followers)</label>
                <label><input type="checkbox" id="ap-mid" value="mid" /> Mid creators (50K–250K followers)</label>
                <label><input type="checkbox" id="ap-macro" value="macro" /> Macro creators (250K–1M followers)</label>
              </fieldset>
              <label>Target CPM ($, price per 1,000 views)
                <input id="ap-cpm" type="number" inputmode="decimal" min="0" step="any" placeholder="e.g. 10" />
              </label>
              <label>Average views per creator video <span class="tg-note" style="font-weight:400">optional, used to estimate slots</span>
                <input id="ap-views" type="number" inputmode="numeric" min="1" step="1" placeholder="e.g. 25000" />
              </label>
              <div class="tg-actions">
                <button type="button" class="tg-btn" id="ap-png">Download media plan (PNG)</button>
                <button type="button" class="tg-btn tg-ghost" id="ap-print">Print / Save PDF</button>
                <button type="button" class="tg-btn tg-ghost" id="ap-share">Copy shareable plan link</button>
                <button type="button" class="lp-reset" id="ap-reset">Clear</button>
              </div>
              <p class="tg-status" id="ap-status" role="status"></p>
            </div>
            <div class="lp-out" aria-live="polite" id="ap-out">
              <p class="tg-out-title" id="ap-title">Campaign plan</p>
              <dl>
                <div><dt>Working media spend</dt><dd id="ap-o-media">–</dd></div>
                <div><dt>Agency fee</dt><dd id="ap-o-fee">–</dd></div>
                <div><dt>Estimated total impressions</dt><dd id="ap-o-imp">–</dd></div>
                <div><dt>Estimated creator slots</dt><dd id="ap-o-slots">–</dd></div>
                <div><dt>Per-slot budget</dt><dd id="ap-o-perslot">–</dd></div>
              </dl>
              <p class="tg-note" id="ap-msg">Enter a client budget and target CPM to see the plan.</p>
              <div class="tg-pitch" id="ap-summary-wrap">
                <h3>Client proposal summary</h3>
                <pre class="tg-text" id="ap-summary">Enter a client budget and target CPM to generate the proposal summary.</pre>
              </div>
              <div id="ap-tiers"></div>
              <p class="rq-label"><strong>Illustrative market planning ranges for budgeting (not cited studies).</strong> Estimates use only the figures you enter.</p>
              <p class="tg-made">billboardslots.com</p>
            </div>
          </div>
        </section>
        <script>
        (function () {""" + JS_COMMON + r"""
          var ids = { agency: 'ap-agency', client: 'ap-client', budget: 'ap-budget', fee: 'ap-fee', platform: 'ap-platform', niche: 'ap-niche', cpm: 'ap-cpm', views: 'ap-views' };
          var tiers = { micro: ['ap-micro', 'Micro', 25000], mid: ['ap-mid', 'Mid', 120000], macro: ['ap-macro', 'Macro', 500000] };
          var st = {};
          function selText(id) { var el = $(id); return el.value ? el.options[el.selectedIndex].text : ''; }
          function chosen() { return Object.keys(tiers).filter(function (k) { return $(tiers[k][0]).checked; }); }
          function calc() {
            var b = num('ap-budget'), f = num('ap-fee'), cpm = num('ap-cpm'), v = num('ap-views');
            var msg = $('ap-msg');
            var bad = [b, f, cpm, v].some(function (x) { return x !== null && (isNaN(x) || x < 0); }) || (f !== null && f > 100) || (cpm !== null && cpm === 0) || (v !== null && v === 0);
            var fee = null, media = null, imp = null, slots = null, per = null, lines = [];
            var ch = chosen();
            if (bad) msg.textContent = 'Please enter positive numbers; the fee must be between 0 and 100, and CPM and views above zero.';
            else if (b === null || cpm === null) msg.textContent = 'Enter a client budget and target CPM to see the plan.';
            else {
              fee = f === null ? 0 : b * f / 100;
              media = b - fee;
              imp = media / cpm * 1000;
              if (v !== null) { per = v / 1000 * cpm; slots = per > 0 ? media / per : null; }
              else if (ch.length) {
                var alloc = media / ch.length;
                var tot = 0;
                ch.forEach(function (k) { var ps = tiers[k][2] / 1000 * cpm; var n = alloc / ps; tot += n; lines.push([tiers[k][1], alloc, ps, n]); });
                slots = tot;
              }
              msg.textContent = v !== null ? 'Slots = media spend ÷ (average views ÷ 1,000 × CPM).' : (ch.length ? 'Slots estimated from illustrative tier midpoints of typical reach; add average views for your own estimate.' : 'Add average views per creator video or choose a tier mix to estimate slots.');
              if (f === null) msg.textContent += ' No agency fee entered, so the full budget is treated as media spend.';
            }
            $('ap-o-media').textContent = media === null ? '–' : money(media);
            $('ap-o-fee').textContent = fee === null ? '–' : money(fee) + (f !== null ? ' (' + f + '%)' : '');
            $('ap-o-imp').textContent = imp === null ? '–' : intf(imp);
            $('ap-o-slots').textContent = slots === null ? '–' : (slots >= 10 ? intf(slots) : (Math.round(slots * 10) / 10).toString());
            if (per !== null) $('ap-o-perslot').textContent = money(per);
            else if (lines.length) { var ps = lines.map(function (l) { return l[2]; }); $('ap-o-perslot').textContent = money(Math.min.apply(null, ps)) + ' – ' + money(Math.max.apply(null, ps)); }
            else $('ap-o-perslot').textContent = '–';
            $('ap-tiers').innerHTML = lines.length ? '<p class="tg-out-title">Tier allocation (illustrative)</p><ul>' + lines.map(function (l) { return '<li>' + esc(l[0]) + ': ' + money(l[1]) + ' ≈ ' + (Math.round(l[3] * 10) / 10) + ' slots at about ' + money(l[2]) + ' per slot</li>'; }).join('') + '</ul>' : '';
            var who = [$('ap-agency').value.trim(), $('ap-client').value.trim()].filter(Boolean).join(' for ');
            $('ap-title').textContent = 'Campaign plan' + (who ? ': ' + who : '');
            var sum = [];
            if (media !== null) {
              if (who) sum.push('Prepared by/for: ' + who);
              sum.push('Client budget: ' + money(b));
              sum.push('Agency fee: ' + money(fee) + (f !== null ? ' (' + f + '%)' : ''));
              sum.push('Working media spend: ' + money(media));
              if (selText('ap-platform')) sum.push('Primary platform: ' + selText('ap-platform'));
              if (selText('ap-niche')) sum.push('Target niche: ' + selText('ap-niche'));
              if (ch.length) sum.push('Creator tier mix: ' + ch.map(function (k) { return tiers[k][1]; }).join(', '));
              sum.push('Target CPM: ' + money(cpm));
              sum.push('Estimated total impressions: ' + intf(imp));
              if (slots !== null) sum.push('Estimated creator slots: ' + (Math.round(slots * 10) / 10));
              sum.push('Placement: background billboard slots in creator videos (studio walls, desk setups, podcast backdrops, gaming frames, lifestyle sets).');
              sum.push('Next steps: shortlist creators, preview placed examples, agree disclosure, usage rights and approvals.');
              sum.push('Illustrative planning estimates, not a quote.');
            }
            $('ap-summary').textContent = sum.length ? sum.join('\n') : 'Enter a client budget and target CPM to generate the proposal summary.';
            st = { media: media, fee: fee, imp: imp, slots: slots, b: b, f: f, cpm: cpm, who: who, ch: ch, per: $('ap-o-perslot').textContent };
            writeUrl();
          }
          function writeUrl() {
            var q = new URLSearchParams();
            Object.keys(ids).forEach(function (k) { var v = $(ids[k]).value.trim(); if (v !== '') q.set(k, v); });
            var ch = chosen(); if (ch.length) q.set('tiers', ch.join(','));
            var s = q.toString();
            history.replaceState(null, '', location.pathname + (s ? '?' + s : ''));
          }
          function readUrl() {
            var q = new URLSearchParams(location.search);
            Object.keys(ids).forEach(function (k) {
              if (!q.has(k)) return;
              var el = $(ids[k]), v = q.get(k);
              if (el.tagName === 'SELECT') setSelect(ids[k], v); else if (el.type === 'number') setNum(ids[k], v); else el.value = v;
            });
            if (q.has('tiers')) { var t = q.get('tiers').split(','); Object.keys(tiers).forEach(function (k) { $(tiers[k][0]).checked = t.indexOf(k) >= 0; }); }
          }
          function drawPlan() {
            var W = 1200, H = 760, cv = document.createElement('canvas'); cv.width = W; cv.height = H;
            var x = cv.getContext('2d');
            slideHeader(x, W, 'Creator billboard slots media plan', st.who || [selText('ap-platform'), selText('ap-niche')].filter(Boolean).join(' · ') || 'Multi-creator campaign plan');
            var rows = [['Client budget', st.b === null || st.b === undefined || isNaN(st.b) ? '–' : money(st.b)],
                        ['Agency fee', st.fee === null ? '–' : money(st.fee) + (st.f !== null && st.f !== undefined ? ' (' + st.f + '%)' : '')],
                        ['Working media spend', st.media === null ? '–' : money(st.media)],
                        ['Target CPM', st.cpm === null || st.cpm === undefined || isNaN(st.cpm) ? '–' : money(st.cpm)],
                        ['Estimated total impressions', st.imp === null ? '–' : intf(st.imp)],
                        ['Estimated creator slots', st.slots === null ? '–' : String(Math.round(st.slots * 10) / 10)],
                        ['Per-slot budget', st.per || '–'],
                        ['Platform · niche', [selText('ap-platform'), selText('ap-niche')].filter(Boolean).join(' · ') || '–'],
                        ['Creator tier mix', st.ch && st.ch.length ? st.ch.map(function (k) { return tiers[k][1]; }).join(', ') : '–']];
            rows.forEach(function (r, i) {
              var y = 215 + i * 50;
              x.fillStyle = i % 2 ? '#ffffff' : '#faf6fc'; x.fillRect(50, y - 32, W - 100, 48);
              x.fillStyle = '#4a3d5c'; x.font = '500 24px Inter, sans-serif'; x.fillText(r[0], 70, y, 500);
              x.fillStyle = '#1d1428'; x.font = '700 26px Inter, sans-serif'; x.fillText(r[1], 640, y, 490);
            });
            slideFooter(x, W, H, 'Illustrative planning estimates from the figures entered. Not a quote or cited study.');
            return cv;
          }
          $('ap-png').addEventListener('click', function () {
            whenFonts(function () { try { download(drawPlan(), 'agency-creator-billboard-media-plan.png', function () { $('ap-status').textContent = 'Media plan PNG downloaded.'; }, function () { $('ap-status').textContent = 'Could not create the PNG.'; }); } catch (err) { $('ap-status').textContent = 'Could not create the PNG.'; } });
          });
          $('ap-print').addEventListener('click', function () { window.print(); });
          $('ap-share').addEventListener('click', function () { writeUrl(); copyText(location.href, function () { $('ap-status').textContent = 'Shareable plan link copied.'; }); });
          $('ap-reset').addEventListener('click', function () { Object.keys(ids).forEach(function (k) { $(ids[k]).value = ''; }); Object.keys(tiers).forEach(function (k) { $(tiers[k][0]).checked = false; }); $('ap-status').textContent = ''; calc(); });
          Object.keys(ids).forEach(function (k) { $(ids[k]).addEventListener('input', calc); $(ids[k]).addEventListener('change', calc); });
          Object.keys(tiers).forEach(function (k) { $(tiers[k][0]).addEventListener('change', calc); });
          readUrl();
          calc();
        })();
        </script>
"""

SURF_OPTS = '<option value="">Choose a placement surface</option>' + "".join(
    f'<option value="{v}">{t}</option>' for v, t in [("studio", "Studio wall"), ("desk", "Desk setup"), ("podcast", "Podcast backdrop"), ("gaming", "Gaming frame"), ("kitchen", "Kitchen / lifestyle set"), ("gym", "Gym / fitness set")])

BRIEF_BODY = """        <section class="lp-calc" aria-labelledby="ab-h">
          <h2 id="ab-h">Build a creator billboard campaign brief and insertion order</h2>
          <div class="lp-calc-grid">
            <div class="lp-fields tg-fields tg-noprint">
              <label>Agency name
                <input id="ab-agency" type="text" maxlength="80" placeholder="e.g. Northside Media" />
              </label>
              <label>Client or brand name
                <input id="ab-client" type="text" maxlength="80" placeholder="e.g. Client brand" />
              </label>
              <label>Campaign goal
                <textarea id="ab-goal" maxlength="400" placeholder="e.g. Launch awareness among home coffee enthusiasts"></textarea>
              </label>
              <label>Placement surface
                <select id="ab-surface">""" + SURF_OPTS + """</select>
              </label>
              <fieldset class="tg-checks">
                <legend>Platforms</legend>
                <label><input type="checkbox" class="ab-plat" value="YouTube" /> YouTube</label>
                <label><input type="checkbox" class="ab-plat" value="TikTok" /> TikTok</label>
                <label><input type="checkbox" class="ab-plat" value="Instagram" /> Instagram</label>
                <label><input type="checkbox" class="ab-plat" value="Podcasts" /> Podcasts</label>
                <label><input type="checkbox" class="ab-plat" value="Twitch" /> Twitch</label>
                <label><input type="checkbox" class="ab-plat" value="Newsletters" /> Newsletters</label>
              </fieldset>
              <label>Flight start
                <input id="ab-start" type="date" />
              </label>
              <label>Flight end
                <input id="ab-end" type="date" />
              </label>
              <label>Number of creators <span class="tg-note" style="font-weight:400">optional</span>
                <input id="ab-creators" type="number" inputmode="numeric" min="1" step="1" placeholder="e.g. 5" />
              </label>
              <label>Key brand-safety do's
                <textarea id="ab-dos" maxlength="500" placeholder="e.g. Keep the product fully visible; use a tidy, well-lit background"></textarea>
              </label>
              <label>Key brand-safety don'ts
                <textarea id="ab-donts" maxlength="500" placeholder="e.g. No competing brands in frame; no unsafe use of the product"></textarea>
              </label>
              <label>Disclosure region
                <select id="ab-region">
                  <option value="">Choose a disclosure region</option>
                  <option value="us">US (FTC)</option>
                  <option value="uk">UK (ASA / CAP)</option>
                  <option value="eu">EU</option>
                  <option value="global">Global</option>
                </select>
              </label>
              <div class="tg-actions">
                <button type="button" class="tg-btn" id="ab-copy">Copy brief</button>
                <button type="button" class="tg-btn tg-ghost" id="ab-print">Print / Save PDF</button>
                <button type="button" class="tg-btn tg-ghost" id="ab-share">Copy shareable template link</button>
                <button type="button" class="lp-reset" id="ab-reset">Clear</button>
              </div>
              <p class="tg-status" id="ab-status" role="status"></p>
            </div>
            <div class="lp-out" aria-live="polite">
              <div class="tg-mk" id="ab-doc">
                <div class="tg-mk-top"><h3 id="ab-title">Creator billboard campaign brief</h3><p id="ab-sub">Insertion order summary</p></div>
                <div class="tg-mk-body"><pre class="tg-text" id="ab-out">Fill in the brief details to generate the campaign brief and insertion order summary.</pre><p class="tg-mk-foot">Prepared with billboardslots.com</p></div>
              </div>
            </div>
          </div>
        </section>
        <script>
        (function () {""" + JS_COMMON + r"""
          var ids = { agency: 'ab-agency', client: 'ab-client', goal: 'ab-goal', surface: 'ab-surface', start: 'ab-start', end: 'ab-end', creators: 'ab-creators', dos: 'ab-dos', donts: 'ab-donts', region: 'ab-region' };
          var DISC = {
            us: 'US FTC: disclose the material connection clearly, e.g. with the platform paid partnership label and a clear "#ad" or "Sponsored by [brand]" note where viewers see it.',
            uk: 'UK ASA/CAP: the placement must be obviously identifiable as advertising, e.g. labelled "Ad" upfront, with the platform paid partnership label turned on.',
            eu: 'EU: advertising must be identifiable under unfair commercial practices rules and national guidance; label the paid partnership clearly and follow local rules.',
            global: 'Global: apply the strictest relevant disclosure rule in each target market and turn on platform paid partnership labels.'
          };
          var SURF = { studio: 'Studio wall', desk: 'Desk setup', podcast: 'Podcast backdrop', gaming: 'Gaming frame', kitchen: 'Kitchen / lifestyle set', gym: 'Gym / fitness set' };
          function plats() { return [].filter.call(document.querySelectorAll('.ab-plat'), function (c) { return c.checked; }).map(function (c) { return c.value; }); }
          function val(k) { return $(ids[k]).value.trim(); }
          function fmtDate(s) { if (!s) return ''; var d = new Date(s + 'T00:00:00'); return isNaN(d) ? s : d.toLocaleDateString('en-GB', { day: 'numeric', month: 'short', year: 'numeric' }); }
          function build() {
            var any = Object.keys(ids).some(function (k) { return val(k) !== ''; }) || plats().length;
            if (!any) return 'Fill in the brief details to generate the campaign brief and insertion order summary.';
            var L = [];
            L.push('CREATOR BILLBOARD CAMPAIGN BRIEF & INSERTION ORDER SUMMARY');
            L.push('');
            L.push('Agency: ' + (val('agency') || '[Agency name]'));
            L.push('Client / brand: ' + (val('client') || '[Client or brand]'));
            L.push('Campaign goal: ' + (val('goal') || '[Campaign goal]'));
            L.push('');
            L.push('1. PLACEMENT');
            L.push('- Format: Digital Creator Content Billboard Slot (brand product or logo in the creator background)');
            L.push('- Surface: ' + (SURF[val('surface')] || '[Placement surface]'));
            L.push('- Platforms: ' + (plats().join(', ') || '[Platforms]'));
            L.push('- Creators: ' + (val('creators') || '[Number of creators]'));
            L.push('- Specs: keep the placement inside a stable background area, fully visible, in the native video format (16:9 for YouTube and podcast video, 9:16 for TikTok, Reels and Shorts).');
            L.push('');
            L.push('2. FLIGHT');
            L.push('- Start: ' + (fmtDate(val('start')) || '[Start date]'));
            L.push('- End: ' + (fmtDate(val('end')) || '[End date]'));
            L.push('');
            L.push('3. BRAND SAFETY');
            L.push("- Do: " + (val('dos') || '[Brand-safety do\'s]'));
            L.push("- Don't: " + (val('donts') || '[Brand-safety don\'ts]'));
            L.push('');
            L.push('4. APPROVAL CHECKPOINTS');
            L.push('- Creator shortlist approved by client');
            L.push('- Scene review of the background surface and nearby items');
            L.push('- Placed example reviewed and approved before publishing');
            L.push('- Final check of disclosure and publishing details');
            L.push('');
            L.push('5. USAGE RIGHTS CHECKLIST');
            L.push('- [ ] Organic use on creator channels for the flight');
            L.push('- [ ] Brand reposting on owned channels');
            L.push('- [ ] Paid amplification / whitelisting, if agreed');
            L.push('- [ ] Term, territory and exclusivity');
            L.push('');
            L.push('6. DISCLOSURE');
            L.push('- ' + (DISC[val('region')] || '[Choose a disclosure region]'));
            L.push('');
            L.push('7. REPORTING');
            L.push('- Views per creator video, live links, and trackable links or codes where used.');
            L.push('');
            L.push('Fees, payment terms and signatures: [to be completed by the agency and client]');
            return L.join('\n');
          }
          function render() {
            $('ab-out').textContent = build();
            var t = [val('agency'), val('client')].filter(Boolean).join(' × ');
            $('ab-title').textContent = t ? t + ': creator billboard brief' : 'Creator billboard campaign brief';
            writeUrl();
          }
          function writeUrl() {
            var q = new URLSearchParams();
            Object.keys(ids).forEach(function (k) { var v = val(k); if (v !== '') q.set(k, v); });
            var p = plats(); if (p.length) q.set('platforms', p.join(','));
            var s = q.toString();
            history.replaceState(null, '', location.pathname + (s ? '?' + s : ''));
          }
          function readUrl() {
            var q = new URLSearchParams(location.search);
            Object.keys(ids).forEach(function (k) {
              if (!q.has(k)) return;
              var el = $(ids[k]), v = q.get(k);
              if (el.tagName === 'SELECT') setSelect(ids[k], v); else if (el.type === 'number') setNum(ids[k], v); else el.value = v;
            });
            if (q.has('platforms')) { var p = q.get('platforms').split(','); document.querySelectorAll('.ab-plat').forEach(function (c) { c.checked = p.indexOf(c.value) >= 0; }); }
          }
          $('ab-copy').addEventListener('click', function () { copyText(build(), function () { $('ab-status').textContent = 'Brief copied.'; }); });
          $('ab-print').addEventListener('click', function () { window.print(); });
          $('ab-share').addEventListener('click', function () { writeUrl(); copyText(location.href, function () { $('ab-status').textContent = 'Shareable template link copied.'; }); });
          $('ab-reset').addEventListener('click', function () { Object.keys(ids).forEach(function (k) { $(ids[k]).value = ''; }); document.querySelectorAll('.ab-plat').forEach(function (c) { c.checked = false; }); $('ab-status').textContent = ''; render(); });
          Object.keys(ids).forEach(function (k) { $(ids[k]).addEventListener('input', render); $(ids[k]).addEventListener('change', render); });
          document.querySelectorAll('.ab-plat').forEach(function (c) { c.addEventListener('change', render); });
          readUrl();
          render();
        })();
        </script>
"""


def tool_pages():
    return [
        dict(path=T_DOOH, name="DOOH vs creator calculator", chip="Agency tool", kind="tool", parent=TOOLS,
             app="DOOH vs creator billboard slots ROI calculator",
             title="Digital Billboard vs Creator Billboard Slots Calculator",
             desc="Compare a street digital billboard (DOOH) budget with Digital Creator Content Billboard Slots: estimated impressions, reach efficiency, lifetime, targeting and attribution.",
             h1="Digital billboard (DOOH) vs creator billboard slots calculator",
             deck="Enter a campaign budget and your own CPM assumptions to compare street digital billboards with creator content billboard slots, then download a client slide.",
             definition="This calculator estimates impressions for the same budget on street digital billboards and creator background billboard slots from the CPM assumptions you enter, and compares lifetime, targeting and attribution.",
             sections=[("How the comparison is calculated", P("Estimated impressions = campaign budget ÷ CPM × 1,000, for each option. Reach efficiency is estimated impressions per $1,000 of budget. Results are illustrative planning estimates based on your inputs.")
                        + P("Open this page from a city guide to prefill the market, for example from " + A("/digital-billboards/cities/times-square/", "Times Square digital billboards") + ". Agencies can continue with the "
                            + A(T_PLAN, "agency campaign planner") + " and " + A("/for-agencies/", "Billboard Slots for agencies") + "."))],
             body=DOOH_BODY, faq=[
                 ("Where do the CPM values come from?", "You enter your own CPM assumptions for street DOOH and creator billboard slots, for example from quotes or past campaigns."),
                 ("Can I prefill a city?", "Yes. Add ?city=times-square or another city slug to the link, or open the calculator from a city guide."),
                 ("Can I download the comparison?", "Yes. Download client slide (PNG) creates a branded comparison slide with a billboardslots.com footer."),
                 ("Are results guaranteed?", "No. They are illustrative planning estimates based on the budget and CPM assumptions entered."),
             ], related=[T_PLAN, T_BRIEF, "/digital-billboards/", "/for-agencies/"]),
        dict(path=T_PLAN, name="Agency campaign planner", chip="Agency tool", kind="tool", parent=TOOLS,
             app="Agency multi-creator billboard campaign planner",
             title="Agency Multi-Creator Billboard Campaign Planner",
             desc="Plan multi-creator billboard slot campaigns: split client budget into media spend and agency fee, estimate creator slots and impressions, and export a media plan.",
             h1="Agency multi-creator billboard campaign planner",
             deck="Split a client budget into working media spend and agency fee, estimate creator slots and impressions, and export a client-ready media plan.",
             definition="This planner calculates working media spend and agency fee from a client budget and fee percentage, estimates impressions from a target CPM, and estimates creator slots from average views or a tier mix.",
             sections=[("How the plan is calculated", P("Agency fee = client budget × fee %. Working media spend = client budget − agency fee. Estimated impressions = media spend ÷ target CPM × 1,000. Slots are estimated from average views per creator video when entered, otherwise from illustrative tier midpoints for the selected tier mix.")
                        + P("Turn the plan into a brief with the " + A(T_BRIEF, "agency brief and IO generator") + ", or compare channels with the " + A(T_DOOH, "DOOH vs creator calculator") + "."))],
             body=PLAN_BODY, faq=[
                 ("Is the agency fee included in the client budget?", "In this planner the fee is treated as part of the client budget, so media spend is the budget minus the fee. If no fee is entered, the full budget is treated as media spend."),
                 ("How are creator slots estimated?", "From the average views per creator video you enter, or from illustrative tier midpoints if you choose a tier mix instead."),
                 ("Can I export the media plan?", "Yes. Download it as a PNG, print or save it as a PDF, or copy a shareable plan link."),
             ], related=[T_DOOH, T_BRIEF, "/for-agencies/", PB["agency-pricing-margins"]])
        ,
        dict(path=T_BRIEF, name="Agency brief generator", chip="Agency tool", kind="tool", parent=TOOLS,
             app="Agency creator billboard campaign brief and insertion order generator",
             title="Agency Creator Billboard Brief and IO Generator",
             desc="Generate an agency-ready creator billboard campaign brief and insertion order summary with placement specs, flight dates, brand safety, approvals, usage rights and disclosure.",
             h1="Agency creator billboard campaign brief and IO generator",
             deck="Turn campaign details into a structured brief and insertion order summary covering placement, approvals, usage rights and disclosure.",
             definition="This generator builds a structured creator billboard campaign brief and insertion order summary from the agency, client, goal, placement surface, platforms, flight dates, brand-safety rules and disclosure region you enter.",
             sections=[("What the brief includes", ul(["Campaign overview: agency, client and goal", "Placement specs: surface, platforms and creators", "Flight dates", "Brand-safety do's and don'ts", "Approval checkpoints", "Usage rights checklist", "Disclosure language for the chosen region", "Reporting"])
                        + P("Plan budgets first with the " + A(T_PLAN, "agency campaign planner") + ", and review disclosure rules in the " + A(PB["ftc-asa-disclosure"], "FTC, ASA and EU disclosure playbook") + ". The brief is an informational template, not legal advice."))],
             body=BRIEF_BODY, faq=[
                 ("Can I copy the brief?", "Yes. Copy brief copies the full brief text, and Print / Save PDF prints the brief document."),
                 ("Can I share a template?", "Yes. Copy shareable template link copies a link that restores the brief details."),
                 ("Is the disclosure language legal advice?", "No. It is an informational summary; check current regulator guidance and platform policies."),
             ], related=[T_PLAN, T_DOOH, "/for-agencies/", PB["brand-safety-approvals"]]),
    ]


# ================================================================== category pillar
def category_pillar():
    surfaces = [
        ["Studio wall", "The wall behind the creator in a studio or home office", "16:9 and 9:16", "Tech, education, business and commentary creators"],
        ["Desk setup", "Desk surface, shelves and monitor area", "16:9 and 9:16", "Tech reviewers, productivity and finance creators"],
        ["Podcast backdrop", "Backdrop, shelving and table area behind hosts", "16:9 multi-camera video", "Video podcasts and interview shows"],
        ["Gaming frame", "Shelves, LED panels and wall frames around a gaming setup", "16:9 streams and videos", "Gaming creators and streamers"],
        ["Kitchen or lifestyle set", "Counters, shelves and walls", "9:16 and 16:9", "Cooking, home and lifestyle creators"],
        ["Gym or fitness set", "Walls, racks and equipment areas", "9:16 and 16:9", "Fitness and wellness creators"],
    ]
    sections = [
        ("What Digital Creator Content Billboard Slots are",
         P("A Digital Creator Content Billboard Slot is a fixed, bookable spot in the background of a creator's videos, such as a studio wall, desk corner, shelf or podcast backdrop, where a brand's product or logo appears naturally. Like a billboard, it sits in the scene rather than interrupting the content. Unlike a street billboard, it appears inside videos the viewer chose to watch, and it can stay visible whenever those videos are watched.")
         + P("Billboard Slots places a real brand product into a stable background scene of a video the creator already made, so creators, brands and agencies can preview the slot before agreeing it.")),
        ("The 6 core creator background surfaces",
         table(["Surface", "Where it is", "Common video format", "Typical creator types"], [[e(a) for a in r] for r in surfaces])),
        ("How agencies and brands buy creator billboard slots",
         ol(["Define the audience, platforms and campaign goal.",
             "Shortlist creators with visible, stable background surfaces.",
             "Preview the placement with a placed example.",
             "Agree slots, number of videos or months, price, disclosure and usage rights.",
             "Review scenes and approve with the brand or client.",
             "Publish, confirm disclosure and track views and responses."])
         + P("Agencies can use the " + A(T_PLAN, "agency campaign planner") + " and " + A(T_BRIEF, "brief and IO generator") + ", and see partner options on " + A("/for-agencies/", "Billboard Slots for agencies") + ".")),
        ("Creator billboard slots vs physical DOOH and mid-roll reads",
         table(["Factor", "Creator billboard slot", "Physical digital billboard (DOOH)", "Mid-roll sponsor read"], [
             ["Where it appears", "Creator video background", "Public screens on streets and transit", "Sponsor segment inside the video"],
             ["Targeting", "Creator niche, platform and audience", "Location and time of day", "Creator audience"],
             ["Viewer experience", "Part of the scene", "Seen while passing", "Interrupts the content"],
             ["Lifetime", "While the video keeps being watched", "During the booked flight", "While the video keeps being watched"],
             ["Measurement", "Views, links, codes, landing pages", "Estimated impressions", "Views, links, codes"],
         ])
         + P("Compare budgets with the " + A(T_DOOH, "DOOH vs creator calculator") + " or read the " + A("/digital-billboards/", "digital billboard slots guide") + ".")),
        ("Measurement and attribution",
         ul(["<strong>Delivery:</strong> views on each video carrying the slot, collected over time.",
             "<strong>Response:</strong> trackable links, discount codes and dedicated landing pages per creator.",
             "<strong>Brand measures:</strong> brand lift or search interest studies where the budget allows.",
             "<strong>Reporting:</strong> results per creator, platform and surface, compared with other channels."])
         + P("Read more: " + A("/blog/attribution-for-product-placement/", "attribution for product placement") + " and " + A("/blog/measuring-product-placement-in-creator-content/", "measuring product placement in creator content") + ".")),
        ("Disclosure",
         P("Paid placements should be disclosed according to local rules, such as FTC guidance in the US and ASA/CAP rules in the UK, and platform paid partnership settings. See the "
           + A(PB["ftc-asa-disclosure"], "FTC, ASA and EU disclosure checklist for agencies") + ".")),
        ("Explore",
         ul([A("/for-agencies/", "Billboard Slots for agencies"), A("/digital-billboards/", "Digital billboard slots guide"), A("/tools/", "Free tools for creators and agencies"),
             A("/rates/", "Sponsorship rate and CPM benchmarks"), A("/sponsors/", "Brand sponsor directory")])),
    ]
    return dict(path=CBS, name="Creator billboard slots", chip="Category guide", kind="category",
                title="Digital Creator Content Billboard Slots: The Guide",
                desc="What Digital Creator Content Billboard Slots are: the 6 creator background surfaces, how agencies and brands buy them, comparisons with DOOH and mid-roll, and measurement.",
                h1="Digital Creator Content Billboard Slots",
                deck="The reference guide to background billboard slots in creator videos: surfaces, buying, comparisons and measurement.",
                definition="Digital Creator Content Billboard Slots are bookable spots in the background of creator videos, such as studio walls, desk setups, podcast backdrops and gaming frames, where a brand's product or logo appears naturally across the creator's content.",
                sections=sections, body=None, faq=[
                    ("What is a Digital Creator Content Billboard Slot?", "A bookable spot in the background of a creator's videos where a brand's product or logo appears naturally, similar to a billboard inside content the viewer chose to watch."),
                    ("Which background surfaces are used?", "Studio walls, desk setups, podcast backdrops, gaming frames, kitchen or lifestyle sets, and gym or fitness sets."),
                    ("How is it different from a digital billboard?", "A digital billboard is a fixed public screen. A creator billboard slot appears in creator videos and reaches that creator's audience, including after publishing."),
                    ("How is it different from a mid-roll read?", "A mid-roll read is a sponsor segment that interrupts the video. A background slot stays in the scene without interrupting."),
                    ("How do agencies buy creator billboard slots?", "By shortlisting creators, previewing placements, agreeing slots, videos, disclosure and usage rights, approving scenes and tracking results."),
                ], related=["/for-agencies/", "/digital-billboards/", "/tools/", "/rates/", "/sponsors/"])


def all_pages():
    pages = [db_hub()] + db_guides() + [city_page(c) for c in CITIES]
    pages += [agency_hub()] + [type_page(t) for t in TYPES] + [playbook(p) for p in PLAYBOOKS]
    pages += tool_pages()
    pages += [category_pillar()]
    return pages


# ================================================================== rendering
NAMES = {}
_orig_names = bt.names


def render(p):
    out = bt.render(p)
    if p["kind"] == "playbook":
        # breadcrumbs: Home / For agencies / Agency playbooks / Playbook
        old_html = '<a href="/for-agencies/">For agencies</a> / ' + e(p["name"])
        new_html = '<a href="/for-agencies/">For agencies</a> / <a href="/for-agencies/#ag-pb-h">Agency playbooks</a> / ' + e(p["name"])
        assert old_html in out, p["path"]
        out = out.replace(old_html, new_html, 1)
        m = re.search(r'<script type="application/ld\+json">\n(.*?)\n    </script>', out, re.S)
        ld = json.loads(m.group(1))
        for g in ld["@graph"]:
            if g.get("@type") == "BreadcrumbList":
                its = g["itemListElement"]
                its.insert(2, {"@type": "ListItem", "position": 3, "name": "Agency playbooks", "item": SITE + "/for-agencies/#ag-pb-h"})
                for i, it in enumerate(its):
                    it["position"] = i + 1
        out = out[:m.start(1)] + json.dumps(ld, indent=2, ensure_ascii=False) + out[m.end(1):]
    return out


# ================================================================== wiring
GROWTH_LINKS = [("/rates/", "Sponsorship rates"), ("/sponsors/", "Sponsor directory"), ("/niches/", "Creator niches"), ("/compare/", "Comparisons")]
NEW_LINKS = [("/for-agencies/", "For agencies"), ("/digital-billboards/", "Digital billboards"), (CBS, "Creator billboard slots")]


def add_links():
    n = 0
    anchor = '<a href="/compare/">Comparisons</a>'
    add = "\n          ".join(f'<a href="{h}">{t}</a>' for h, t in NEW_LINKS)
    files = list(PUB.rglob("*.html")) + [ROOT / "client" / "index.html"]
    for f in files:
        if f == PUB / "whitepaper" / "index.html":
            continue
        s = f.read_text(encoding="utf-8")
        o = s
        if anchor not in s:
            anchor2 = '<a href="/tools/creator-rate-calculator/">Rate calculator</a>'
            if anchor2 in s and 'href="/rates/"' not in s.split('<div class="footer-links">')[-1]:
                s = s.replace(anchor2, anchor2 + "\n          " + "\n          ".join(f'<a href="{h}">{t}</a>' for h, t in GROWTH_LINKS), 1)
        if anchor not in s:
            anchor = '<a href="/tools/creator-rate-calculator/">Rate calculator</a>'
        if 'href="/for-agencies/"' not in s.split('<div class="footer-links">')[-1] and anchor in s:
            s = s.replace(anchor, anchor + "\n          " + add, 1)
        if f == ROOT / "client" / "index.html":
            a2 = '<li><a href="/sponsors/">Brand sponsor directory for creators</a></li>'
            if 'href="/for-agencies/"' not in s and a2 in s:
                s = s.replace(a2, a2 + '<li><a href="/for-agencies/">Billboard Slots for agencies</a></li><li><a href="/digital-billboards/">Digital billboard slots guide</a></li><li><a href="/creator-billboard-slots/">Digital Creator Content Billboard Slots</a></li>', 1)
        if s != o:
            f.write_text(s, encoding="utf-8"); n += 1
    app = ROOT / "client" / "src" / "App.jsx"
    s = app.read_text(encoding="utf-8"); o = s
    fa = '<a href={BASE + "compare/"}>Comparisons</a>'
    if 'BASE + "for-agencies/"' not in s and fa in s:
        s = s.replace(fa, fa + "\n          " + "\n          ".join(f'<a href={{BASE + "{h[1:]}"}}>{t}</a>' for h, t in NEW_LINKS), 1)
    a3 = '            <li><a href={BASE + "sponsors/"}>Brand sponsor directory for creators</a></li>\n'
    if 'Billboard Slots for agencies</a></li>' not in s and a3 in s:
        s = s.replace(a3, a3 + '            <li><a href={BASE + "for-agencies/"}>Billboard Slots for agencies</a></li>\n'
                      '            <li><a href={BASE + "digital-billboards/"}>Digital billboard slots: costs, cities and buying guide</a></li>\n'
                      '            <li><a href={BASE + "creator-billboard-slots/"}>Digital Creator Content Billboard Slots guide</a></li>\n', 1)
    if s != o:
        app.write_text(s, encoding="utf-8"); n += 1
    return n


def tools_hub():
    f = PUB / "tools" / "index.html"
    s = f.read_text(encoding="utf-8"); o = s
    if 'id="agency-tools-h"' not in s:
        block = ('        <section aria-labelledby="agency-tools-h">\n          <h2 id="agency-tools-h">Agency &amp; media buyer tools</h2>\n'
                 + bt.hub_cards(AGENCY_TOOLS) + "        </section>\n")
        marker = '        <div class="article-body lp-body">\n          <h2>Guides by creator niche</h2>'
        assert marker in s
        s = s.replace(marker, block + marker, 1)
    s = s.replace("<h2 id=\"tools-h\">Creator tools</h2>", "<h2 id=\"tools-h\">Creator tools</h2>")
    if 'href="/for-agencies/">For agencies' not in s.split('<section class="lp-links"')[-1]:
        s = s.replace('        <section class="lp-links" aria-labelledby="explore-h">\n          <h2 id="explore-h">Explore more</h2>\n          <ul>\n',
                      '        <section class="lp-links" aria-labelledby="explore-h">\n          <h2 id="explore-h">Explore more</h2>\n          <ul>\n'
                      '            <li><a href="/for-agencies/">For agencies</a></li>\n            <li><a href="/digital-billboards/">Digital billboards</a></li>\n            <li><a href="/creator-billboard-slots/">Creator billboard slots</a></li>\n', 1)
    s = s.replace("<title>Free Creator Tools: Sponsorship Calculator, Media Kit, Pitch</title>", "<title>Free Creator and Agency Tools: Calculators, Media Kit, Pitch</title>")
    s = s.replace('content="Free Creator Tools: Sponsorship Calculator, Media Kit, Pitch"', 'content="Free Creator and Agency Tools: Calculators, Media Kit, Pitch"')
    if s != o:
        f.write_text(s, encoding="utf-8")
    return s != o


def sitemap(paths):
    sm_path = PUB / "sitemap.xml"
    sm = sm_path.read_text(encoding="utf-8")
    existing = set(re.findall(r"<loc>(.*?)</loc>", sm))
    add = []
    for pth in paths:
        u = SITE + pth
        if u not in existing:
            add += ["  <url>", f"    <loc>{u}</loc>", f"    <lastmod>{DATE}</lastmod>", "  </url>"]
            existing.add(u)
    for u in [SITE + "/", SITE + "/tools/"]:
        sm = re.sub(r"<loc>" + re.escape(u) + r"</loc>\s*<lastmod>[^<]*</lastmod>", f"<loc>{u}</loc>\n    <lastmod>{DATE}</lastmod>", sm)
    if add:
        sm = sm.replace("</urlset>", "\n".join(add) + "\n</urlset>")
    sm_path.write_text(sm, encoding="utf-8")
    return len(re.findall(r"<loc>", sm))


def llms(pages):
    f = PUB / "llms.txt"
    txt = f.read_text(encoding="utf-8")
    start = "## Digital Creator Content Billboard Slots, agencies and digital billboards"
    if start in txt:
        txt = txt[:txt.index(start)] + txt[txt.index("## Blog"):]
    block = [start, "",
             "Billboard Slots is also the reference for Digital Creator Content Billboard Slots: brand products or logos placed in creator video backgrounds, bought by creators, brands and agencies, and a creator-content alternative to street digital billboard (DOOH) slots.", ""]
    order = ["category", "agencyhub", "agency", "playbook", "tool", "dbhub", "guide", "city"]
    for k in order:
        for p in pages:
            if p["kind"] == k:
                block.append(f"- [{p['h1']}]({SITE}{p['path']}): {p['desc']}")
    block += ["", "- Agency and media buyer tools on the [tools hub](https://billboardslots.com/tools/): the DOOH vs creator calculator downloads a client slide PNG, accepts ?city= links and copies a shareable comparison link; the agency campaign planner downloads a media plan PNG, prints or saves a PDF and copies a shareable plan link; the brief generator copies the brief, prints or saves a PDF and copies a shareable template link.", ""]
    txt = txt.replace("\n## Blog\n", "\n" + "\n".join(block) + "\n## Blog\n", 1)
    f.write_text(txt, encoding="utf-8")


CSS = """
/* Agency and digital billboards */
.ad-bridge { border: 2px solid #8e2fe3; border-radius: 18px; background: linear-gradient(180deg, #faf6fc, #fff); padding: 20px 22px; margin: 8px 0 28px; }
.ad-bridge h2 { margin: 0 0 8px; font-size: 24px; }
.ad-bridge p { margin: 0 0 6px; }
.ad-partner { border-color: #c9f23a; background: linear-gradient(180deg, #f8fde6, #fff); }
.ad-quick { margin: 8px 0 28px; }
.ad-quick-grid { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 12px; }
.ad-quick-grid label, .ad-search-label { display: flex; flex-direction: column; gap: 6px; font-weight: 600; font-size: 15px; }
.ad-search-label { margin-bottom: 6px; }
.ad-quick-grid input, .sp-search input { font: inherit; font-weight: 400; padding: 11px 12px; border: 1.5px solid var(--line); border-radius: 10px; background: #fff; width: 100%; min-width: 0; box-sizing: border-box; }
.ad-quick-grid input::placeholder, .sp-search input::placeholder { color: #9a90a8; opacity: 1; }
.ad-compare { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 12px; margin: 12px 0; }
.ad-card { border: 1px solid var(--line); border-radius: 14px; padding: 14px; background: #fff; min-width: 0; }
.ad-card-hl { border-color: #c9f23a; background: #fbfeef; }
.ad-card h3 { margin: 0 0 6px; font-size: 17px; }
.ad-card dl { margin: 0; }
.ad-card dl > div { padding: 8px 0; border-bottom: 1px solid var(--line); }
.ad-card dl > div:last-child { border-bottom: none; }
.ad-card dt { font-size: 13px; color: var(--ink-2, #4a3d5c); }
.ad-card dd { margin: 2px 0 0; font-weight: 600; overflow-wrap: anywhere; }
.lp-fields input[type="date"] { min-height: 46px; }
@media (max-width: 700px) {
  .ad-quick-grid, .ad-compare { grid-template-columns: minmax(0, 1fr); }
}
@media print {
  .ad-bridge, #ap-tiers ul { break-inside: avoid; }
  .tg-mk { break-inside: avoid; }
}
"""


def css():
    f = PUB / "tools.css"
    s = f.read_text(encoding="utf-8")
    if "/* Agency and digital billboards */" not in s:
        f.write_text(s.rstrip() + "\n" + CSS, encoding="utf-8")


def main():
    pages = all_pages()
    bt.names = lambda: dict(_orig_names(), **{p["path"]: p["name"] for p in pages})
    for p in pages:
        assert len(p["title"]) <= 60, (p["path"], len(p["title"]), p["title"])
        if len(p["desc"]) > 165:
            print("long desc", len(p["desc"]), p["path"])
        d = PUB / p["path"].strip("/")
        d.mkdir(parents=True, exist_ok=True)
        (d / "index.html").write_text(render(p), encoding="utf-8")
    css()
    kinds = {}
    for p in pages:
        kinds[p["kind"]] = kinds.get(p["kind"], 0) + 1
    print("new pages:", len(pages), kinds)
    print("tools hub updated:", tools_hub())
    print("links wired:", add_links())
    llms(pages)
    print("sitemap urls:", sitemap([p["path"] for p in pages]))


if __name__ == "__main__":
    main()
