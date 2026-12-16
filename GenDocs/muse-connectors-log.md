# Muse App Connector Catalog

[한국어](muse-connectors-log.ko.md)

> This project was built 100% by AI.

This document lists the 346 app connectors registered in the system, grouped by purpose.
Each connector is a dedicated toolset that connects a service so Muse can use it.
The descriptions are taken from the original system connector documents.

## Pricing classification criteria

Pricing was classified by researching each service's pricing policy as of 2026-12-15.
A service with a free plan that can be used indefinitely is classified as free.
A service that only gives free credits or a trial period and then requires payment is classified as paid.
Some services are classified as paid even though the app itself has a free plan.
That applies when API or MCP calls cost money or require paid credits or a paid plan.
A service with a free API allowance that renews monthly or daily is classified as free.
Booking, shopping, and payment services are classified as free when using them is itself free.
A note says that paying for goods and services is separate.
Services whose pricing policy could not be confirmed are left as unknown rather than guessed.

The result is 247 free, 96 paid, and 3 unknown.
Pricing policies can change, so it is best to check each service's pricing page again before actually connecting it.
Within each topic, entries are listed in the order free, paid, then unknown.

## Travel & bookings (68)

57 free, 11 paid, 0 unknown.

| Connector | Price | What it does | Classification basis |
| --- | --- | --- | --- |
| ALL Accor (`accor`) | Free | Search Accor hotels, room rates and member prices, with links to book on ALL.com. | Goods/services paid for separately |
| Agent Field Trip (`agent_field_trip`) | Free | Explore art and creative projects with Agent Field Trip. | Free to use without an account [Source](https://agentfieldtrip.com/faq) |
| Agoda (`agoda`) | Free | - `/opt/hatch/bin/agoda` searches places to stay, flights, tours, attraction tickets and experiences. Booking continues on Agoda's website through a returned... | Goods/services paid for separately |
| Akechi (`akechi`) | Free | Shop the Akechi catalog by name, brand, category, dietary tag, or SKU; get full product details including ingredients and pack size; price a US delivery with... | Goods/services paid for separately |
| 2LNR (`app_2lnr`) | Free | 2LNR helps you find upgrade and award space before you book or while you plan. Ask about systemwide upgrade availability on a route, saver award seats in Bus... | Free plan [Source](https://2lnr.com/pricing) |
| AutoMotion (`automotion`) | Free | Find nearby dealers and auto service, tire, glass and rental locations, check open appointment times and rental car prices, and book service appointments or... | Goods/services paid for separately |
| Boat Trips Club (`boat_trips_club`) | Free | Explore boat tours, catamarans and yacht charters with Boat Trips Club. | Goods/services paid for separately [Source](https://boattripsclub.com/) |
| Calendly (`calendly`) | Free | - Calendly holds the user's own booking links, event types and booked meetings. Use `/opt/hatch/bin/calendly`, which reaches the account the user connects th... | API and MCP available even on the free plan, free within call limits [Source](https://digitaloperationsinstitute.com/tools/calendly) |
| Car Rental Brain (`car_rental_brain`) | Free | Compare airport car rental costs, supplier terms and desk hours. | Goods/services paid for separately [Source](https://carrentalbrain.com/) |
| ChargingNear.me (`chargingnear_me`) | Free | ChargingNear.me gives your assistant access to U.S. public EV charging data with no sign-in or API key required. Ask it to find chargers near any U.S. city,... | Free without login or API key |
| crosswalk (`crosswalk`) | Free | Crosswalk connects Muse to a shared messaging layer where your notes, inbox, tasks, files, and crosswalks stay in sync across your AI tools. Ask what's new,... | Completely free, no paid plan [Source](https://crosswalk.to/agents/context-link-vs-crosswalk) |
| Despegar (`despegar`) | Free | - `/opt/hatch/bin/despegar` searches and compares flight itineraries, flexible dates, monthly trends and destination deals. | Goods/services paid for separately |
| DoorDash (`doordash_mcp`) | Free | - Use DoorDash to order food, groceries, and retail items for delivery or pickup. | Goods/services paid for separately |
| Duffel (`duffel`) | Free | - Confirm Duffel is returned by `muse.connector_search` for this task before running any Duffel command, including `--help`. If it is absent, use Flight Book... | Goods/services paid for separately |
| easyJet (`easyjet`) | Free | - `/opt/hatch/bin/easyjet` searches easyJet flights and fares, UK holiday packages (flight and hotel) and live flight status. It is read only and needs no co... | Goods/services paid for separately |
| Eventory (`eventory`) | Free | Eventory gives you read-only access to live ticket market data across both primary and resale channels. Search for events by artist, venue, or name, then dri... | MCP quota with 20 free credits renewed daily even without an API plan [Source](https://eventory.ai/mcp) |
| Expedia (`expedia`) | Free | - `/opt/hatch/bin/expedia` searches and prices Expedia lodging, books rates that support native checkout, and looks up bookings on a connected account. Guest... | Goods/services paid for separately |
| Fever (`fever`) | Free | - `/opt/hatch/bin/fever-connector-cli` searches Fever for events and experiences, venues and cities, and US movie and cinema showtimes. It is read only and n... | Goods/services paid for separately |
| Find a Pro (`find_a_pro`) | Free | Find licensed home-service pros near a US city or ZIP code, see what was checked about each one, and check a contractor's license number against state record... | Free plan, Premium separate [Source](https://findaprohub.com/) |
| FlightAware (`flightaware`) | Free | - `/opt/hatch/bin/flightaware` reads flight schedules, live status, positions, tracks, and airport and airline activity through Muse's managed FlightAware se... | Managed service provided without a user account or API key; AeroAPI Personal tier includes up to $5/month in free usage [Source](https://www.flightaware.com/commercial/aeroapi/) |
| Google Travel (`google-travel`) | Free | - `/opt/hatch/bin/google-travel` builds addresses on Google's travel pages for a browser task to open. It makes no network request and needs no account, so t... | Goods/services paid for separately |
| Google Calendar (`google_calendar`) | Free | - Google Calendar reaches the user's Google calendars through `/opt/hatch/bin/hatch_gws_cli calendar <command>`. Commands below omit that prefix. | Use with a free account |
| Grab (`grab_mcp`) | Free | - `/opt/hatch/bin/grab-mcp` supports grocery delivery through GrabMart and restaurant reservations through Dine-out. | Goods/services paid for separately |
| Introwise (`introwise`) | Free | Connect your Introwise expert account to view and manage your coaching or consulting business by conversation. You can check upcoming sessions, reschedule ap... | Free plan [Source](https://introwise.com/pricing) |
| JustPark (`justpark`) | Free | - JustPark lists bookable UK parking, from car parks to private driveways, and holds the user's driver bookings and vehicles. Run `/opt/hatch/bin/justpark <c... | Goods/services paid for separately |
| Klook (`klook`) | Free | Search Klook for attraction and theme park tickets, day tours and experiences, rail passes and transport, travel eSIMs and Wi-Fi, dining and wellness voucher... | Goods/services paid for separately |
| Klynx (`klynx`) | Free | Turn your business photos into post packs with Klynx: an enhanced image plus captions for Instagram, Facebook, TikTok and LinkedIn. You can also write captio... | MCP calls within the free plan's monthly allowance [Source](https://app.klynx.ai/pricing) |
| Life360 (`life360`) | Free | Check on your Life360 circles: see the last location each member shared, when available, whether it is at Home, School, Work or another saved place, how far... | Free plan |
| Luau (`luau`) | Free | Find friends' availability, plan gatherings, send invitations, and manage guest responses, recurring events and sign-up lists. | Core features free to use [Source](https://luau.co/faq) |
| Lugg (`lugg`) | Free | Use `/opt/hatch/bin/lugg` to get quotes and book moves between US addresses. Commands below omit this prefix. Variable prices are estimates. Tips are extra. | Goods/services paid for separately |
| Meta Business Manager (`meta_ads`) | Free | - Meta Business Manager runs Facebook and Instagram advertising through `/opt/hatch/bin/meta-ads-cli`. Each operation runs inside Meta as the user's linked F... | Ad spend separate |
| Myrealtrip (`myrealtrip_inc`) | Free | Search for flights, stays, tours and activities with Myrealtrip. | Goods/services paid for separately |
| NYC RSVPs (`nyc_rsvps`) | Free | Explore NYC restaurant reservation timing with NYC RSVPs. | Free service, no account required [Source](https://www.nycrsvps.com/mcp) |
| Outlook Calendar (`outlook_calendar`) | Free | - Outlook Calendar reaches the user's personal Microsoft calendars and Microsoft 365 work or school calendars through `/opt/hatch/bin/outlook-calendar`. | Free plan available |
| Ozvermont Southern Vermont Stays (`ozvermont_southern_vermont_stays`) | Free | Find and book stays with Ozvermont Southern Vermont Stays. | Goods/services paid for separately |
| Radisson Hotel Group (`radisson_hotel_group`) | Free | Search Radisson hotels by destination, dates, guests and budget, with prices, availability and details such as parking, pets, accessibility and dining. You c... | Goods/services paid for separately |
| Readezvous (`readezvous`) | Free | Readezvous connects your book club to Muse so you can check the shelf, follow polls, and manage meetings in conversation. Ask what books are waiting, see who... | Book club tools free to use [Source](https://www.readezvous.com/guides/readezvous-with-chatgpt-and-muse) |
| Ryanair (`ryanair`) | Free | - `/opt/hatch/bin/ryanair` searches Ryanair's lowest fares, flights, fare calendars, routes and airports. It needs no sign-in and cannot hold, book or pay: t... | Goods/services paid for separately |
| SalonRenter for Muse (`salonrenter`) | Free | SalonRenter for Muse helps beauty and barber professionals find salon suites, chairs, booths, and entire salons across the US. Search listings by location an... | Goods/services paid for separately |
| ShopBack (`shopback_mcp`) | Free | - Save money through ShopBack with merchant cashback and offers, hotel and flight prices with cashback, and cashback-tracked shopping links. Depending on the... | Free cashback account |
| Sorted Travel - Find Better Trips (`sorted_travel`) | Free | Sorted Travel helps you discover where to go next. Ask where to travel from your home city, find beach or hiking destinations within your budget, check the b... | Free to use without an account |
| StayThere (`staythere`) | Free | StayThere lets you search direct-booking vacation rentals by destination, dates, guest count, and filters such as pet-friendly, pool, or waterfront. You can... | Goods/services paid for separately |
| StayVisible (`stayvisible`) | Free | Explore vacation rental availability, prices, and property details in Sámara, Costa Rica. | Goods/services paid for separately [Source](https://www.stayvisible.io/) |
| Stripe (`stripe`) | Free | - Stripe runs payments for the user's own business. Run `/opt/hatch/bin/stripe`, which reaches Stripe's official MCP service. Paying a merchant as a shopper... | Free account, transaction fees separate |
| Tabico (`tabico`) | Free | Tabico is a travel planning connector that lets you build and manage trip itineraries directly in conversation. You can create plans with dates and destinati... | Free to use [Source](https://tabico.me/) |
| TheTravelClub.ai (`thetravelclub_ai`) | Free | Discover hotels and villas and compare member and public rates. | Goods/services paid for separately [Source](https://thetravelclub.ai/about) |
| Ticketmaster (`ticketmaster`) | Free | - `/opt/hatch/bin/ticketmaster` searches events and reads available seats with prices. It needs no user setup, and it cannot buy tickets. Purchases continue... | Goods/services paid for separately |
| TIX – theatre and live event ticket deals (`tix_au`) | Free | Discover theatre and live event ticket deals with TIX. | Goods/services paid for separately |
| Total Parks (`total_parks`) | Free | Find Australian holiday parks with live availability, pricing and stay details. | Goods/services paid for separately |
| Trip.com (`tripcom`) | Free | Find Trip.com hotels, compare rates and book rechecked offers you approve. | Goods/services paid for separately |
| Trvlrr (`trvlrr`) | Free | Plan and organize your travel with Trvlrr. | Free plan, MCP connection and lookup free [Source](https://trvlrr.app/pricing) |
| Turkish Airlines (`turkish_airlines`) | Free | Search Turkish Airlines flights, check flight status and look up your bookings. | Goods/services paid for separately |
| Wander (`wander`) | Free | Find Wander stays and compare availability and prices. | Goods/services paid for separately |
| Warp (`warp`) | Free | Compare freight and parcel rates, book domestic and international shipments, track deliveries, and review shipping documents and invoices. | Goods/services paid for separately [Source](https://www.wearewarp.com/self-serve-portal) |
| WebCAD (`webcad`) | Free | WebCAD lets you describe mechanical parts and assemblies in plain language and turn them into real 3D models. You can design plates, brackets, gears, linkage... | Free plan with monthly AI and simulation credits, MCP builds not charged [Source](https://www.webcad.ca/pricing) |
| Wigoo (`wigoo`) | Free | Wigoo lets you browse and compare travel eSIM plans for countries and regions worldwide without signing in or creating an account. Ask about available destin... | Goods/services paid for separately |
| Wix (`wix`) | Free | Manage and publish the user's Wix websites, work with their store products, orders, bookings and contacts through site APIs, and search the Wix developer docs. | Free plan, no API call charges [Source](https://www.wix.com/blog/how-much-does-wix-headless-cost) |
| Babia (`babia`) | Paid | Babia is a baby-tracking app for logging and reviewing bottles, diaper changes, naps, medicines, weights, and notes. Connect your Babia account to log any of... | One-time payment after 14-day trial [Source](https://www.instagram.com/reel/DfJrVhwMSLP/) |
| Circle (`circle`) | Paid | Circle lets you run your online community from Muse. See members, spaces, courses and events, find members who need a nudge, manage access groups and paywall... | Subscription after trial, no free plan [Source](https://marketingshot.com/blog/circle-pricing) |
| Engentfy Cadence (`engentfy_cadence`) | Paid | Engentfy Cadence helps licensed U.S. residential real-estate agents stay on top of every deal and lead. Connect a free Engentfy account and Muse can draft fo... | Plugin requires a $4.99/month subscription; a free account alone is not enough to use it [Source](https://engentfy.com/plugins/cadence) |
| findtime.io (`findtime_io`) | Paid | Compare time zones, find meeting times, manage booking requests and appointments, and check recurring schedules across daylight-saving changes. | Free for up to 3 meetings, payment required after that [Source](https://findtime.io/booking/claim/?gad_campaignid=24084781860) |
| Invitio (`invitio`) | Paid | Invitio lets you create and manage digital event invitations with RSVP tracking, guest lists, seating tables, and check-in summaries. With this connector you... | Free is trial-level for 5 people; real use is paid [Source](https://invitio.events/en-US/planes) |
| Kaizer (`kaizer`) | Paid | Kaizer connects Muse to your Kaizer personal trainer account, letting you generate and edit AI-powered training routines, track client progress and exercise... | Paid subscription after 14-day trial, no free plan [Source](https://kaizer.app/en/pricing) |
| Kukini (`kukini`) | Paid | Manage household meal plans, recipes, shopping lists and calendar events. | AI assistant access requires a Premium subscription [Source](https://apps.apple.com/us/app/kukini-family-organizer/id1408133031) |
| RoyalBook (`royalbook`) | Paid | RoyalBook connects your barber calendar to Muse so you can check your schedule, find open slots, book or reschedule appointments, block off time, confirm or... | Barber Pro paid account required |
| Timeline: Trips & Places (`timeline_trips_places`) | Paid | Timeline: Trips & Places connects Muse to your personal location history from the Timeline iPhone app. You can ask what you did on a specific day, get a reca... | Timeline Pro subscription required |
| Vritto (`vritto`) | Paid | Find, create and update tasks, notes, shopping lists, contacts, trips and other records in enabled Vritto modules. Review change proposals, get an overview,... | Paid subscription required (trial only free) [Source](https://vritto.app/) |
| Zendesk (`zendesk`) | Paid | Support tickets in Zendesk: find and summarize a customer's tickets, create tickets, add replies, and update status, priority, assignee, or group. Also reads... | Subscription required |

## Shopping, payments & delivery (73)

58 free, 13 paid, 2 unknown.

| Connector | Price | What it does | Classification basis |
| --- | --- | --- | --- |
| Argos (`argos`) | Free | - Argos is a UK retailer. `/opt/hatch/bin/argos` searches its catalogue, reads product details and checks stock at Argos stores or for delivery to a UK postc... | Goods/services paid for separately |
| Arthr (`arthr`) | Free | Arthr answers Australian home loan questions using live lender data — no account needed. Ask how much you could borrow, whether a specific purchase is servic... | MCP free without an account [Source](https://www.arthr.com.au/mcp) |
| Aura Historia (`aura_historia`) | Free | Aura Historia lets you search antiques, art and collectibles from dealers and auction houses right from Muse. Find pieces by style, period and price, see a l... | Free plan with unlimited search [Source](https://aura-historia.com/en) |
| Boulanger (`boulanger`) | Free | Browse and search Boulanger's French electronics and appliance catalogue — from washing machines and TVs to laptops and food processors, including refurbishe... | Goods/services paid for separately |
| Box (`box`) | Free | - Box holds personal and company files. Run `/opt/hatch/bin/box-cli`, which uses Box's hosted MCP service for most operations and Box's REST API for full fil... | Free plan; MCP provided on all plans, AI tools on paid plans [Source](https://docs.box.com/en/box-mcp/pricing) |
| Capital One Shopping (`capital_one_shopping`) | Free | Find reward rates, coupons, and featured offers from Capital One Shopping. | Goods/services paid for separately |
| Careem (`careem`) | Free | Order food, groceries, and package delivery through Careem. | Goods/services paid for separately |
| Carrefour (`carrefour`) | Free | - Carrefour sells groceries in France for home delivery (`LAD`) or Drive pickup (`DRIVE`). This connector finds a store, searches its products and builds the... | Goods/services paid for separately |
| CheapestInIndia (`cheapestinindia`) | Free | Compare product prices and explore price trends across Indian retailers. | Free MCP price comparison without an account [Source](https://mcp.cheapestinindia.com/) |
| CULT BEAUTY (`cult_beauty`) | Free | - CULT BEAUTY sells skincare, makeup, fragrance and haircare. Use `/opt/hatch/bin/cult-beauty` to search its catalogue and, with the account the user connect... | Goods/services paid for separately |
| Deal.ai (`deal_ai`) | Free | Deal.ai connects your assistant to real-time US product prices and deals across major stores including Amazon, Walmart, Target, and Best Buy. You can ask for... | Free account MCP, free within the hourly request limit [Source](https://glama.ai/mcp/connectors/ai.deal/deal-ai) |
| Debenhams (`debenhams`) | Free | - Debenhams sells clothing, beauty, home and gifts from many brands to UK shoppers. Use `/opt/hatch/bin/debenhams` to search products, check sizes, stock, pr... | Goods/services paid for separately |
| Dinner Button (`dinner_button`) | Free | Dinner Button connects your recipe box, pantry, meal plan, and shopping list so you can plan dinners for the week, find out what you can cook with what you a... | Free during beta, with a daily AI allowance [Source](https://dinnerbutton.com/faq) |
| DMI Tools (`dmi_tools`) | Free | DMI Tools lets you search the dmitools.com diamond core drill bit catalog, find the right bit by diameter, thread, and material, check availability and retai... | Goods/services paid for separately |
| Enshape (`enshape`) | Free | Food diary and nutrition tracking with Enshape. | Free plan, MCP free 45 times per day [Source](https://enshapeapp.com/integrations) |
| ForthClear (`forthclear`) | Free | Search ForthClear, a business marketplace for surplus, overstock and returned goods, and ask sellers for bulk quotes. With a buyer account, you can buy lots... | No buyer fees; the 5% on sales is charged separately from transaction payments [Source](https://forthclear.io/pricing) |
| GarageScout (`garagescout`) | Free | Research vehicles for sale, recorded sales and vehicle histories with GarageScout. | Free plan (Member) [Source](https://www.garagescout.ai/) |
| Gift Genius (`gift_genius`) | Free | Find gift ideas for different interests, occasions, and budgets. | MCP free without an account [Source](https://www.giftgenius.io/assistant-app) |
| Google Tasks (`google_tasks`) | Free | - Google Tasks holds simple to-do lists in the user's Google account. Run `/opt/hatch/bin/hatch_gws_cli tasks <resource> <method>`. The resources are `taskli... | Free service, API and MCP Standard Tier not charged [Source](https://developers.google.com/workspace/guides/quota-usage-tiers) |
| Gopuff (`gopuff`) | Free | - Gopuff delivers groceries, including fresh meat and seafood, plus snacks, drinks, alcohol and household essentials, from its own nearby stores in as little... | Goods/services paid for separately |
| Grubhub (`grubhub`) | Free | - Use `grubhub` for food ordering: find restaurants, browse menus, build a cart and place the user's order. | Goods/services paid for separately |
| Help Me Find Jobs (`help_me_find_jobs`) | Free | Connect your HelpMeFindJobs account to search US job listings by keyword, location, pay, workplace mode, and employment type; view full job details; save or... | Free for job seekers [Source](https://codex-plugin-stats.com/plugins/help-me-find-jobs) |
| Ibotta (`ibotta`) | Free | Connect your Ibotta account to search for cash back offers by product or brand, browse offers at a specific retailer, view and clip offers to your account, c... | Free cashback account |
| IFTTT (`ifttt`) | Free | Connect IFTTT to Muse to create, manage, and automate your Applets through conversation. Browse and enable published Applets, build new ones from scratch by... | Free plan with 1,000 credits per month, MCP included [Source](https://ifttt.ai/plans) |
| Ilu Rennik (`ilu_rennik`) | Free | Ilu Rennik is a personal vault where you keep the facts that run your life — insurance policy numbers, renewal dates, doctors, accounts, documents, and more... | Free plan, includes 1 connected AI [Source](https://www.ilurennik.com/knowledge) |
| Instacart (`instacart`) | Free | - Instacart searches groceries and manages the user's cart at a chosen store through Instacart's official service. Run `/opt/hatch/bin/instacart`. The Grocer... | Goods/services paid for separately |
| instore (`instore`) | Free | Check real-time in-store inventory at physical retail shops across the US — with the strongest coverage in New York, Los Angeles, and San Francisco. Ask abou... | Free lookup without an account |
| KakaoPay (`kakaopay`) | Free | - Connect KakaoPay from Settings, Wallet. Complete sign-in using the KakaoPay authorization link. | Goods/services paid for separately |
| Kavak (`kavak`) | Free | - Kavak is a used-car marketplace. Use `/opt/hatch/bin/kavak` to search its vehicle inventory, compare vehicle details and prices, read policies about buying... | Goods/services paid for separately |
| LOOKFANTASTIC (`lookfantastic`) | Free | - LOOKFANTASTIC sells beauty, skincare and haircare. Use `/opt/hatch/bin/lookfantastic` to search its catalogue and, with the account the user connects throu... | Goods/services paid for separately |
| Lulu Hypermarket (`lulu_hypermarket`) | Free | Explore Lulu Hypermarket products, check loyalty points and prepare your basket. | Goods/services paid for separately |
| Mempipe (`mempipe`) | Free | Mempipe connects your Mempipe Spaces to the assistant so you can search, read, and work with your stored documents in conversation. You can ask questions acr... | Free plan, MCP does not consume agent credits [Source](https://www.mempipe.ai/pricing/) |
| Mercury (`mercury`) | Free | Read Mercury financial data, manage budgets, receipts and Books accounting, and request payments and transfers. | Free account and basic API available; some APIs are on paid plans |
| MYPROTEIN (`myprotein`) | Free | - MYPROTEIN sells sports nutrition, supplements and activewear. Use `/opt/hatch/bin/myprotein` to search its catalogue and, with the account the user connect... | Goods/services paid for separately |
| Pantry Persona (`pantry_persona`) | Free | Pantry Persona keeps track of your kitchen from Muse. Update your pantry from a receipt, find recipes that use what you have, plan meals around your family's... | Free plan, core features free [Source](https://www.pantrypersona.com/pricing) |
| Pantryfy (`pantryfy`) | Free | Manage pantry items, expiry dates, recipes, weekly meal plans and shopping lists. | Free plan, OAuth MCP free and personal API key paid [Source](https://www.pantryfy.ai/blog/best-pantry-inventory-apps) |
| PayPal (`paypal`) | Free | - Connect PayPal from Settings, Wallet. Complete sign-in using the PayPal authorization link. | Goods/services paid for separately |
| PCExpress (`pcexpress`) | Free | - PCExpress searches groceries and manages the user's linked PCID account cart at a chosen store through Loblaw's official service. Run `/opt/hatch/bin/pcexp... | Goods/services paid for separately |
| Piki (`piki`) | Free | Search and buy second-hand items on Piki, a marketplace in Mexico with prices in pesos and shipping within Mexico. You can browse listings and categories wit... | Goods/services paid for separately |
| PointBagel: Credit Card Rewards (`pointbagel`) | Free | PointBagel: Credit Card Rewards connects Muse to your PointBagel wallet so you can ask which card to use at any store or category, see your full points portf... | Free plan [Source](https://pointbagel.com/pricing) |
| Printify (`printify`) | Free | - Printify makes print-on-demand products and ships them for a merchant's shops. Run `/opt/hatch/bin/printify`, which uses the user's Printify personal acces... | Free plan, goods/services paid for separately |
| Rankify (`rankify`) | Free | See how your website does on Google and in AI search with your free Rankify account. You can read your SEO score, keyword rankings, action plan, monthly SEO... | Free plan provides 5 credits per month on a recurring basis [Source](https://www.gorankify.com/pricing) |
| Rappi (`rappi_mcp`) | Free | - Rappi enables restaurant discovery, cart preparation and checkout handoff in Mexico and Brazil, including recommendations and past-order suggestions, using... | Goods/services paid for separately |
| Relay (`relay`) | Free | Relay Shopping lets you search for products across live commerce sources, filter by price, condition, brand, or category, and view current merchant offers wi... | Goods/services paid for separately |
| Shop Pay (`shop-pay`) | Free | - Shop Pay is Shopify's consumer wallet. Muse uses it through the `wallet` tools with `provider: "shop-pay"` and through the browser checkout's payment step.... | Goods/services paid for separately |
| Shopee (`shopee`) | Free | Search Shopee products, view item details and estimate basket prices, then continue checkout on Shopee. | Goods/services paid for separately |
| Spill: Singapore Deals (`spill_singapore_deals`) | Free | Discover promotions and deals in Singapore with Spill. | Free, no account required [Source](https://spill.sg/about) |
| Spreeflo (`spreeflo`) | Free | Analyze and manage your marketing and CRM data in your Spreeflo account. You can read campaign, form and website results, show them as charts, and work with... | MCP included in free plan [Source](https://spreeflo.com/pricing) |
| Starbucks (`starbucks`) | Free | - Use this connector for Starbucks account, menu, pickup-order and Card-reload requests. | Goods/services paid for separately |
| Link (`stripe-link`) | Free | - Link is Stripe's wallet for consumers. Once a purchase is authorized, Link funds a one-time card, so the merchant never receives the user's real card. | Goods/services paid for separately |
| Sweetgreen (`sweetgreen`) | Free | Find US Sweetgreen restaurants and menus, build a bag and get a checkout link. | Goods/services paid for separately |
| TestBunny (`testbunny`) | Free | Run A/B tests and conversion reviews on your store or site with TestBunny. You can review pages, scan your store, run shopper audits, and read test results,... | MCP available on all plans, including free plan [Source](https://www.testbunny.ai/) |
| The Meal Plan Vault (`the_meal_plan_vault`) | Free | The Meal Plan Vault connects your recipe vault, weekly meal plan, pantry, and grocery lists so you can plan dinners around what you already have, keep dietar... | Free plan includes MCP, 30 agent changes per month [Source](https://www.mealplanvault.com/pricing) |
| UCP (`ucp`) | Free | - UCP checks out Meta Catalog products, or a storefront cart privately retained by the browser chec... | Goods/services paid for separately |
| Walmart (`walmart`) | Free | - Use `/opt/hatch/bin/walmart` to search Walmart's US catalog, ask Sparky (Walmart's shopping assistant), build a cart and place orders the user approves. | Goods/services paid for separately |
| WEM Price Compare (`wem_price_compare`) | Free | Search products and compare retailer prices with WEM Price Compare. | Goods/services paid for separately |
| WoopSocial (`woopsocial`) | Free | WoopSocial lets you create, schedule, and publish posts across connected social accounts including Instagram, Facebook, LinkedIn, TikTok, Pinterest, YouTube,... | Free plan includes API and MCP, 30 credits per month on a recurring basis [Source](https://woopsocial.com/pricing) |
| Xevol (`xevol`) | Free | Connect Xevol to look up companies, contacts, and deals from your Xevol workspace. You can list and filter companies by industry, owner, or research state, b... | Viewing and editing records consumes no credits; only agent tasks use a one-time 100 credits [Source](https://xevol.com/xevol/crm-app) |
| Arketa (`arketa`) | Paid | Connect your Arketa studio account to ask plain-language questions about your business and get instant answers. Pull a weekly brief of what needs attention,... | Subscription required, paid after trial [Source](https://www.arketa.com/pricing) |
| ASO Studio (`aso_studio`) | Paid | ASO Studio brings App Store and Google Play growth tools into Muse. Search the stores, size up keywords by demand and difficulty, check top charts, study com... | Paid subscription required after free trial [Source](https://asostudio.app/vs/applyra) |
| Deglaze (`deglaze`) | Paid | Read and update the user's Deglaze recipes, meal plans, cooking history and grocery lists. | AI assistant integration requires Pro subscription [Source](https://hearsmart.org/review/deglaze) |
| HighLevel (`ghl`) | Paid | - HighLevel is a CRM and marketing platform for small businesses and agencies, organized into sub-accounts. Run `/opt/hatch/bin/ghl`, which reaches HighLevel... | Paid subscription required |
| Guidejar (`guidejar`) | Paid | Guidejar lets you create, search, and update step-by-step guides and articles stored in your Guidejar workspace. You can draft a new guide with structured st... | Paid plan (Plus or higher) required |
| Manifest (`manifest`) | Paid | Manifest is a home inventory connector that lets you build and manage a record of everything you own. You can add items room by room, look up purchase dates,... | Paid plan after 7-day free trial |
| Peristyle Grocery Cart (`peristyle_grocery_cart`) | Paid | Peristyle Grocery Cart turns recipes and meal plans into a grocery cart from Muse. Find recipes, match their ingredients to products at Kroger or Walmart, ke... | Paid subscription after 3 free carts [Source](https://peristyle.io/) |
| QuickBooks (`quickbooks`) | Paid | - QuickBooks reaches the user's company through Intuit's official MCP service. Run `/opt/hatch/bin/quickbooks`, and call every QuickBooks tool through `call-... | Paid subscription required |
| Shelvio (`shelvio`) | Paid | Manage your resale items in Shelvio. Muse can find your items, create listings from photos, edit listing text and prices, and give you copy to paste into oth... | Subscription required after 3-day trial [Source](https://shelvio.ai/pricing/) |
| Shopify (`shopify`) | Paid | - `/opt/hatch/bin/shopify` connects to Shopify's official merchant MCP service. It is not Shopify's npm development CLI, and other Shopify connectors expose... | Paid subscription required |
| ShopsBuilder (`shopsbuilder`) | Paid | ShopsBuilder lets you set up and manage your online store through conversation. You can create stores, product categories, and products with variants, images... | Existing store subscription required (stated in description) |
| Tessie (`tessie`) | Paid | - Tessie is a service for Tesla vehicles. Run `/opt/hatch/bin/tessie-api` to list the user's vehicles, read their state and send supported commands, using th... | Subscription or one-time payment required after free trial [Source](https://apps.apple.com/us/app/tessie/id1496718223) |
| Wendy (`wendy`) | Paid | Get technical and options analysis for stocks and indexes from Wendy. You can see dealer gamma exposure, support and resistance levels, expected price ranges... | $10/month after 7-day trial |
| Body Trainer (`body_trainer`) | Unknown | Body Trainer connects your Body Trainer account so you can track calories, macros, and micronutrients; log food by typing a description or scanning a barcode... | Consumes AI credits, but free allowance and pricing plan could not be confirmed [Source](https://tedix.dev/apps/body-trainer/) |
| SOS Invoice (`sos_invoice`) | Unknown | SOS Invoice lets you create and manage invoices and estimates, record payments and expenses, track inventory, and review your business finances. You can draf... | Scope of free plan availability could not be confirmed [Source](https://www.appbrain.com/app/sos-invoicing-inventory/com.srlatch.invoices) |

## Media & content creation (86)

54 free, 32 paid, 0 unknown.

| Connector | Price | What it does | Classification basis |
| --- | --- | --- | --- |
| Adobe (`adobe`) | Free | ## Connect and choose an operation | Connector available with guest/free account; only some tools require a paid plan [Source](https://helpx.adobe.com/ph_fil/creative-cloud/apps/integration-with-other-apps/adobe-connectors/adobe-for-claude.html) |
| Agentman Skills (`agentman_skills`) | Free | Work with your team's library of reusable skills in Agentman. Muse can find and open skills to use them, create and update skills, import them from GitHub, a... | Free plan (10 skills, 3 people) [Source](https://www.agentman.ai/agentskills/pricing) |
| Beehiiv (`beehiiv`) | Free | Manage Beehiiv newsletters, posts, subscribers, automations and communities, and read publication analytics. | Free plan allows API/MCP reads; writes require a paid plan [Source](https://newsletterpricing.com/guides/beehiiv-api-pricing/) |
| BulkPublish (`bulkpublish`) | Free | Draft, schedule and publish social posts, manage media, reply to comments and inbox messages, and read analytics. | Free plan API 10 times per day; only X posting uses separate credits [Source](https://www.bulkpublish.com/pricing/) |
| Buzzfy (`buzzfy`) | Free | Social account insights, publishing and message management with Buzzfy. | MCP lookups free; publishing, DMs, and replies require a paid plan [Source](https://buzzfy.co/mcp) |
| Callbox (`callbox`) | Free | Callbox records your calls on Google Meet, Zoom, Microsoft Teams, or any browser tab via a Chrome extension, and saves audio and transcripts to your Google D... | MCP included in free plan, 5 hours of transcription per month [Source](https://callbox.cc/) |
| Canva (`canva`) | Free | - `/opt/hatch/bin/canva` calls Canva's official MCP server at `https://mcp.canva.com/mcp` for designs, images, assets, exports, folders, comments, brand temp... | MCP available on free plan, monthly AI allowance provided on a recurring basis [Source](https://sketchfocus.com/tools/canva/) |
| Connily (`connily`) | Free | Manage social media posts and track their performance for your e-commerce brand. | Free plan (5 creations per month) [Source](https://www.connily.com/pricing) |
| DeluxeFX (`deluxefx`) | Free | Exposure, white balance, and cinematic styling with editable DeluxeFX presets. | Photo editing and MCP have a free tier; some features such as video require Pro subscription [Source](https://apps.apple.com/us/app/deluxefx-video-photo-editor/id520664855) |
| DNS Doctor (`dns_doctor`) | Free | Check the email setup and DNS of any domain with DNS Doctor. You can scan for SPF, DKIM and DMARC problems, check records and global propagation, get DMARC r... | Scan/MCP free limit recurs; overages and bulk calls billed per use [Source](https://dnsdoctor.dev/pricing) |
| Dream Render (`dreamrender`) | Free | - Dream Render makes finished multi-scene videos (product ads, brand stories, promos, Reels) from a brief, a product link, photos or clips, and keeps each on... | Weekly free credits provided on a recurring basis; additional credits are paid [Source](https://dreamrender.com/faq) |
| EstimateKit (`estimatekit`) | Free | Manage customers, draft estimates from templates and price books, and review jobs, invoices and business priorities. | Software including connector is free, about 100 agent drafts per month [Source](https://estimatekit.com/pricing) |
| Facebook (`facebook_cli`) | Free | - These commands let you work with the user's Facebook account. You can find their friends and read profiles, timelines, posts, comments and reactions, brows... | Free service |
| Figma (`figma`) | Free | - `/opt/hatch/bin/figma` calls Figma's official MCP server for the connected account. Use it to read designs and design systems, download assets, and make th... | Starter free plan MCP 20 times per month on a recurring basis [Source](https://better-design.com/blog/figma-mcp) |
| Fizzy (`fizzy`) | Free | Connect Fizzy to Muse to read and manage your boards, cards, and notifications through conversation. You can browse boards and columns, search and filter car... | Free for all users [Source](https://www.thetoolpicker.com/blog/tech-news/software-kanban-fizzy-is-now-free-for-all-users) |
| Frank AI Researcher (`frank_ai_researcher`) | Free | Connect Frank AI Researcher to Muse to set up and manage AI-powered customer research studies without leaving your workflow. You can create and publish resea... | Free plan includes MCP, 600 credits per month on a recurring basis [Source](https://www.hifrank.ai/pricing) |
| Google Contacts (`google_contacts`) | Free | - Google Contacts reaches the user's Google address book through `/opt/hatch/bin/hatch_gws_cli people <resource> <method>`, with parameters as JSON in `--par... | Free service |
| Google Docs (`google_docs`) | Free | - Google Docs holds the user's documents, including notes and notebooks they keep as Docs. Run `/opt/hatch/bin/hatch_gws_cli docs <resource> <method>`, the o... | Free plan available |
| Google Forms (`google_forms`) | Free | - `/opt/hatch/bin/hatch_gws_cli forms <resource> <method>` runs the Forms API through Muse's Google Workspace wrapper. Pass query and path values in `--param... | Available for free |
| Google Sheets (`google_sheets`) | Free | - Run `/opt/hatch/bin/hatch_gws_cli sheets <resource> <method>` through `muse.exec`. This wrapper around the vendored Google Workspace CLI is the only route... | Use with a free account |
| Google Slides (`google_slides`) | Free | - Run `/opt/hatch/bin/hatch_gws_cli slides <resource> <method>` through `muse.exec`. This wrapper around the vendored Google Workspace CLI is the only route... | Free plan |
| Granola (`granola`) | Free | Search, read and edit Granola meeting notes, summaries and folders, and read meeting transcripts. | Free Basic MCP allows viewing notes from the last 30 days; API and transcripts are paid [Source](https://www.granola.ai/pricing) |
| Gumroad (`gumroad_mcp`) | Free | - Gumroad sells digital products and memberships for creators. Run `/opt/hatch/bin/gumroad-mcp`, which reaches Gumroad's hosted MCP service with the account... | Product/service payments separate (sales fees separate) |
| Himalayas (`himalayas`) | Free | Himalayas is a remote job platform where you can search thousands of remote jobs and companies worldwide, filter by country, seniority, salary, and skills, a... | Free search/account |
| Instagram (`instagram`) | Free | - `/opt/hatch/bin/instagram-cli` works with the Instagram accounts the user links through Meta Accounts Center. It searches accounts and reads profiles, post... | Free service |
| Instagram Messages (`instagram_messages`) | Free | - This connector reads and sends direct messages and manages pending message requests in the user's own Instagram accounts. Run `/opt/hatch/bin/instagram-mes... | Free service |
| IOConnex Document Converter (`ioconnex_document_converter`) | Free | IOConnex Document Converter lets you extract and convert content from a variety of sources: fetch any public webpage as clean plain text, convert PDFs to str... | 50 free credits per IP per month provided on a recurring basis; only overages are pay-as-you-go |
| Krea (`krea`) | Free | Generate images and video with a choice of models and run node apps with Krea. | OAuth MCP deducts account compute units; free plan provides 100 units per day on a recurring basis [Source](https://www.krea.ai/docs/developers/api-keys-and-billing) |
| Linko (`linko`) | Free | Linko lets you capture, search, and build on your personal knowledge library. Connected to your Linko account, you can search your notes and saved resources... | MCP included even in free plan, no additional cost [Source](https://www.linko.study/mcp) |
| Litehost (`litehost`) | Free | Litehost lets you publish shareable links directly from the assistant. Turn any HTML, Markdown, or image into a live web page, upload a PDF or deck for a cli... | Agent publishing available on free plan [Source](https://litehost.io/developers) |
| Lovable (`lovable`) | Free | - `/opt/hatch/bin/lovable` calls Lovable's official MCP server to read, create, edit and deploy the user's projects. | Free plan provides 5 credits per day (up to 30 per month) on a recurring basis; MCP included in all plans [Source](https://enjoy.dev/blog/lovable-vs-claude-code/) |
| Messenger (`messenger_read`) | Free | - This connector works in the user's personal Messenger account and sends as the user, not as Muse. Use it only when the user asks to work with their own acc... | Free service |
| Shopping search (`meta_catalog_search`) | Free | - Meta Catalog searches products across many merchants and returns prices, images, variants, seller details and checkout capability. It needs no sign-in. | Goods/services paid for separately |
| Nikky (日記習慣) (`nikky`) | Free | Nikky (日記習慣) connects Muse to your personal diary and quote archive. You can ask Muse to read past entries and summarize what you were thinking, find entries... | Free plan available (in-app purchases optional) [Source](https://apps.apple.com/ng/app/nikky-private-diary-in-photos/id1437610003) |
| Notion (`notion`) | Free | - Notion holds the user's pages, notes and databases. Run `/opt/hatch/bin/notion-cli`, which calls Notion's hosted MCP server. | Free plan |
| OpenTable (`opentable`) | Free | - `/opt/hatch/bin/opentable` reads live availability and makes, changes and cancels reservations. It needs no OpenTable account. Run its commands directly: o... | Goods/services paid for separately |
| OpusClip (`opusclip`) | Free | Create and schedule social clips from your OpusClip projects. | Free plan provides 60 credits per month on a recurring basis (restrictions such as watermarks) [Source](https://founderwired.com/guides/opusclip-pricing/) |
| Pixmoto Recipe Videos (`pixmoto_recipe_videos`) | Free | Recipe inspiration and original cooking videos from Pixmoto. | Free for viewers [Source](https://pixie.recipes/llms.txt) |
| Places Search (`places`) | Free | - `browser.search` discovers places and looks up a venue by name and address. `/opt/hatch/bin/places` adds rich details and identifies a place from photos. T... | Free search service |
| PlayDrop (`playdrop`) | Free | Connect PlayDrop to publish and update your browser games, get shareable play links, list your game library, check your account plan and storage usage, and r... | Free Basic; MCP publishing does not consume PlayDrop credits [Source](https://www.playdrop.ai/create/learn/faq) |
| Personal Agent Protocol (`poppy`) | Free | - Muse's browser uses the API of companies that publish a Personal Agent Protocol document for Poppy 0.3 or 0.4. It verifies the company, opens a company ses... | Free open protocol [Source](https://hokai.io/hub/skills/personal-agent-protocol) |
| SecondPage (`secondpage`) | Free | SecondPage lets you create, update, and share web pages directly from your conversations. Turn notes, outlines, or data into shareable pages and slide decks,... | Free Starter includes MCP and $5 in usage credits per month [Source](https://secondpage.cc/pricing) |
| Snipd (`snipd`) | Free | Explore your Snipd podcast snips and manage what plays next. | MCP also available with free account; AI credits reset monthly [Source](https://www.snipd.com/mcp) |
| SolMarrow (`solmarrow`) | Free | Plan and schedule posts on the social accounts you connected in SolMarrow. You can save drafts, schedule posts to one or more accounts, upload images and vid... | Free plan includes Basic API and MCP [Source](https://solmarrow.com/pricing) |
| Spotify (`spotify`) | Free | - `/opt/hatch/bin/spotify-api` searches the Spotify catalog, reads and edits the user's library and playlists, and controls playback on their devices. `/opt/... | Free plan |
| Tern Australian Visa Info (`tern_visa`) | Free | Tern Australian Visa Info gives Muse access to Australian Department of Home Affairs data covering visa processing times by subclass and nationality, governm... | Free service, no account required |
| TesterSwap (`testerswap`) | Free | Manage app testing and earned credits with TesterSwap. | Free exchange service [Source](https://testerswap.com/) |
| Threads (`threads`) | Free | - `/opt/hatch/bin/threads-cli` works with the Threads accounts the user links through Meta Accounts Center. It reads profiles, posts, replies, feeds, activit... | Free service |
| Threads Messages (`threads_messages`) | Free | - This connector reads and sends direct messages from the user's own Threads account, and accepts, hides or deletes the user's message requests. Run `/opt/ha... | Free service |
| TrainingDojo (`trainingdojo`) | Free | Plan and track your training with your TrainingDojo account and a connected platform, such as TrainingPeaks. You can read your training history, activities,... | Free plan includes MCP (with limits); MCP does not consume AI credits [Source](https://trainingdojo.app/pricing) |
| Typeform (`typeform`) | Free | Build, edit and publish Typeform forms and surveys, analyze their responses, and manage contacts and automations. | Free plan includes API access (limited to 10 responses per month) [Source](https://keenverdict.com/review/typeform) |
| vidIQ (`vidiq_mcp`) | Free | - vidIQ researches YouTube channels, videos, keywords, trends and competitors, and generates titles, thumbnails and scripts. Run `/opt/hatch/bin/vidiq-mcp`,... | Free plan provides 150 AI credits per month on a recurring basis, MCP included [Source](https://vidiq.com/plans/) |
| Wavelength (`wavelength`) | Free | Turn notes and transcripts into process diagrams, edit and review flows, answer questions about them, and share them for approval. | Free plan (3 flows), MCP included [Source](https://wavelengthflow.com/pricing.html) |
| Wondering (`wondering`) | Free | Wondering turns your AI conversations into lasting knowledge. Save what you just learned and Wondering creates structured lessons with spaced-repetition revi... | Can connect with a free account; free plan has recurring limits such as 5 lessons per day [Source](https://wondering.app/blog/wondering-user-guide) |
| AI Manga Studio (`ai_manga_studio`) | Paid | Create and edit manga in your AI Manga Studio account. You can start a new work, write the storyboard, and add, change, move or delete pages, panels, speech... | Paid plan after 7 free-trial generations [Source](https://ai-manga-s.com/lp5/en/) |
| Apple Music (`apple_music`) | Paid | - Apple Music reaches Muse through the Music app on the user's iPhone. Its commands run on the phone with `device.invoke`. There is no CLI and no account to... | Subscription required (only trial is free) |
| Brix (`brix`) | Paid | Manage and monitor your Brix digital signage. | Subscription per screen after 7-day trial [Source](https://brixsignage.com/pricing) |
| Clipy (`clipy`) | Paid | Connect Clipy to search and read your screen recordings by topic, get AI summaries and action items, jump to specific moments with timestamped links, browse... | Subscription required after 7-day trial [Source](https://clipy.online/pricing?code=CLIPYBF26) |
| CutWrap (`cutwrap`) | Paid | CutWrap connects Muse to your CutWrap workspace so you can check posts waiting for your approval, browse and update your content boards, draft ads for your r... | Paid subscription after 7-day free trial [Source](https://www.cutwrap.com/) |
| Descript (`descript`) | Paid | Find, edit and publish Descript audio, video and podcast projects, import media into them and export their transcripts and timelines. | API and MCP are paid plan features; 100 free AI credits are one-time [Source](https://www.descript.com/features) |
| FLUX by Black Forest Labs (`flux`) | Paid | Generate and edit images and video with FLUX models from Black Forest Labs. | Prepaid API credits required; no free credits [Source](https://www.anchorterminal.com/tools/black-forest-labs) |
| Gamma (`gamma`) | Paid | Create, edit and export Gamma presentations, slide decks and documents, and read their comments and viewer analytics. | Paid after one-time free credits are exhausted [Source](https://www.saastrials.com/guides/gamma-ai-free) |
| Hootsuite (`hootsuite`) | Paid | - Use Hootsuite to read content and analytics, create and edit drafts, manage Inbox conversations and share or manage Parliament content. | Paid subscription required |
| InkMotion (`inkmotion`) | Paid | Prepare and render videos from documents, inspect renders, edit scenes and check remaining balance. | Paid plan after one free 3-minute use [Source](https://inkmotion.app/) |
| Instaport (`instaport`) | Paid | Instaport lets you research your portfolio and the markets from Muse. Summarize your holdings, allocation and performance, look up companies, funds and crypt... | AI connection requires Pro subscription [Source](https://instaport.ai/) |
| Jellypod (`jellypod`) | Paid | Generate and manage Jellypod podcasts, videos, shorts and characters, and control episode publication. | One-time free credits; exporting and publishing are paid [Source](https://www.jellypod.com/pricing) |
| Lemonpost (`lemonpost`) | Paid | Create and manage social posts, validate publishing, manage media, and read publishing results and analytics. | No free plan; subscription after trial [Source](https://lemonpost.co/pricing) |
| Lena (`lena`) | Paid | Manage Meta ad campaigns and explore creative performance with Lena. | Paid subscription / pay-as-you-go after free credits [Source](https://primores.org/blog/how-to-connect-claude-to-meta-and-google-ads/) |
| Local Falcon (`local_falcon`) | Paid | Run local search ranking scans and campaigns, read reports, and manage Google Business Profile content and reviews. | Paid plan after one-time free credits [Source](https://www.localfalcon.com/pricing) |
| Mallary (`mallary`) | Paid | Mallary connects to your social media accounts so you can publish or schedule posts across platforms like TikTok, Instagram, Facebook, and more, all from one... | Only paid plans after 14-day trial [Source](https://mallary.ai/pricing) |
| MeltFlex (`meltflex`) | Paid | Generate interior designs, walkthrough videos and 3D furniture models with MeltFlex. | Only first design free; paid thereafter [Source](https://www.meltflexai.com/about) |
| Novade (`novade`) | Paid | Connect to your Novade workspace to manage form templates, workflows, dashboards, predefined lists, tags, template categories, and asset and people profiles.... | Paid business workspace required |
| PaperOffice AI (`paperoffice_ai`) | Paid | Search and organize documents, extract invoice and receipt data, edit PDFs, query knowledge bases, and manage document tasks. | Processing is paid after one-time starter credits [Source](https://portal.paperoffice.ai/paperoffice/en/kb/paperoffice-ai/poai-free-plan) |
| Perspective AI (`perspective_ai`) | Paid | Perspective AI lets you create and manage AI-powered research workspaces, design conversational interview and form agents from a plain-language description,... | Payment required after free credits are exhausted [Source](https://getperspective.ai/compare/perspective-vs-dovetail) |
| Postiz (`postiz`) | Paid | Draft, schedule and publish social posts, upload or generate media, and turn long videos into short captioned clips. | Paid after 7-day cloud trial (only self-hosting is free) [Source](https://www.saastrials.com/guides/free-social-media-schedulers) |
| Postpone (`postpone`) | Paid | Schedule and edit social posts, find recommended posting times, search media, and compare post and account performance. | API access requires paid plan [Source](https://offerncodes.com/postpone-review) |
| Replit (`replit`) | Paid | - `/opt/hatch/bin/replit` calls Replit's official MCP server to find, create, update and publish the user's apps. | Free Starter for new sign-ups discontinued (2026-11); paid after 3-day Core trial [Source](https://docs.replit.com/help/pricing-and-plans) |
| Revup (`revup`) | Paid | Connect your Revup account to create and customize giveaways and other promotions, add entry fields, apply your brand colors, import your own images, and pre... | Subscription after trial, with no free plan [Source](https://revup.com/pricing/) |
| Runway (`runway_mcp`) | Paid | - Runway generates and edits video, images and audio, and runs saved workflows. Run `/opt/hatch/bin/runway-mcp`, which reaches Runway's hosted MCP service wi... | Paid after one-time free credits are exhausted [Source](https://freakyjolly.com/is-runway-free/) |
| Sengi (`sengi`) | Paid | Sengi helps recruiters build candidate long lists from professional networks and the open web. Describe a role and its requirements, and Sengi searches, scor... | Top-up required after free credits are exhausted |
| Sentworth (`sentworth`) | Paid | Sentworth lets you schedule, edit, and cancel posts across your connected social accounts—X, Instagram, TikTok, Facebook, YouTube, LinkedIn, and Bluesky—dire... | Subscription after trial, with no free plan [Source](https://sentworth.com/guides/post-to-all-social-media-at-once) |
| Super AI (`super_ai`) | Paid | Super AI connects Muse to your SuperPowers AI account so you can check account and credit status, create and continue persistent chat projects, build and run... | Pay-as-you-go with wallet top-up credits and no recurring free allowance; paid actions deduct from wallet balance [Source](https://instoo.com/about) |
| Tella (`tella`) | Paid | Tella lets you manage and edit your screen recordings from Muse. List your videos and get transcripts, organize them with playlists and tags, change sharing... | Paid after 7-day trial; no free plan [Source](https://themepatio.com/review/tella) |
| TextForge (`textforge`) | Paid | Create shirt designs and work with your TextForge design library. | Subscription required after 7-day trial [Source](https://text.pressforge.ai/) |
| The Prompting Company (`the_prompting_company`) | Paid | See how AI answer engines talk about your product with The Prompting Company. Muse can show share of voice against competitors, cited sources, sentiment and... | Paid subscription required [Source](https://promptingcompany.com/agents/pricing) |
| Xero (`xero`) | Paid | ## Connect an account | Paid subscription required |

## Health & fitness (16)

10 free, 6 paid, 0 unknown.

| Connector | Price | What it does | Classification basis |
| --- | --- | --- | --- |
| Allergen Detector (`allergen_detector`) | Free | Allergen Detector helps you check food and cosmetic ingredient lists against the allergies of everyone in your household. It recognises allergens hidden unde... | Free; no key required [Source](https://ai-powered.com/mcp/allergen-detector) |
| Apple Health (`apple_healthkit`) | Free | - Apple Health data reaches Muse from the user's iPhone. Run `/opt/hatch/bin/health-cli` with `--provider healthkit` on every command, because the flag has n... | Free integration with iPhone health data |
| Energy Drink Ratings (`energy_drink_ratings`) | Free | Energy Drink Ratings lets you look up label facts and community opinions for energy drinks straight from your conversation. You can search by name or brand,... | Free lookup without an account |
| freddy.coach (`freddy_coach`) | Free | Connect your health apps and keep your full history in one place. | Free plan (1 source) [Source](https://freddy.coach/pricing) |
| Health Connect (`google_health_connect`) | Free | - Health Connect data reaches Muse from the user's Android phone. Run `/opt/hatch/bin/health-cli` with `--provider healthconnect` on every command, because t... | Free service |
| HealthEx (`healthex`) | Free | - HealthEx gathers the user's records from their healthcare providers. Run `/opt/hatch/bin/healthex`, which calls the HealthEx MCP server with read-only access. | Free for personal use [Source](https://www.healthex.io/) |
| MoveMate (`movemate`) | Free | Plan and log strength workouts, browse exercises, and read training history, personal records and progress. | Free plan [Source](https://movemate.app/ai) |
| PetHubble (`pethubble`) | Free | Track the health of your dogs and cats in your PetHubble account. You can read profiles, medications, vaccinations, appointments, reminders, dose history, we... | Free plan (1 pet) [Source](https://pethubble.com/) |
| Seller Profit Doctor (`seller_profit_doctor`) | Free | Seller Profit Doctor by Gomorra Labs LLC. | Free plan (free check; detailed report available as paid option) [Source](https://ai-powered.com/mcp/seller-profit-doctor) |
| Zocdoc (`zocdoc`) | Free | - `/opt/hatch/bin/zocdoc` finds US doctors, dentists and other providers on Zocdoc, shows their open appointment times, checks insurance eligibility, includi... | Goods/services paid for separately |
| Eight Sleep (`eight_sleep`) | Paid | Review your sleep data and manage your Pod settings and alarms. | Pod purchase and paid Autopilot subscription required [Source](https://carepresso.com/blog/eight-sleep-cost) |
| Flow State Endurance (`flow_state_endurance`) | Paid | Flow State Endurance connects your training calendar to Muse. See your planned workouts and races, review completed runs, training load and recovery, and add... | Connector requires Coach subscription [Source](https://www.reachflowstate.ai/pricing) |
| Function Health (`function_health`) | Paid | - Run `/opt/hatch/bin/function-health` to read lab biomarker observations and clinician consultation notes from Function Health's FHIR API. It only reads, an... | Paid membership required |
| Peloton (`peloton`) | Paid | - Run `/opt/hatch/bin/peloton` to search Peloton's class catalog and manage the classes on the user's Peloton schedule. It cannot read the user's completed w... | Membership subscription required |
| Withings (`withings`) | Paid | - Run `/opt/hatch/bin/withings` to read the user's Withings account. Every command returns JSON. | App is free, but accounts created after 2026-10-12 require paid Withings+ membership to share data with free API apps [Source](https://static.withings.com/content/api/plans/plans.html) |
| Workouter (`workouter`) | Paid | Workouter lets you build and manage structured workouts and deliver them to your Apple Watch. You can list your saved workouts, create single-goal workouts (... | Pro account required |

## Finance & business (35)

18 free, 17 paid, 0 unknown.

| Connector | Price | What it does | Classification basis |
| --- | --- | --- | --- |
| Adspirer Search Ads (`adspirer_search_ads`) | Free | Review search advertising performance and manage connected ad accounts with Adspirer Search Ads. | Recurring free quota of 15 MCP tool calls per month with Free Forever [Source](https://www.adspirer.com/pricing) |
| AmPac (`ampac`) | Free | Explore AmPac business loan options and application readiness. | Product and service payments separate (loan terms separate) [Source](https://ampac.com/community-lending-programs/) |
| Date Calculator (`date_calculator`) | Free | Date Calculator answers date math questions without any account or sign-in. It counts calendar or business days between two dates, adds or subtracts days, we... | Free to use without an account |
| Dayora (`dayora`) | Free | Connect your Dayora journal to read, search, and write entries and moods through conversation. Ask what you have been writing about, spot recurring themes, o... | Free plan (core journaling free) [Source](https://www.dayora.ai/pricing) |
| EMOS Advisor (`emos_advisor`) | Free | EMOS Advisor helps senior executives diagnose and improve a stalled job search. Ask it what to fix first, why you keep reaching final rounds without an offer... | Free with no account or payment [Source](https://myemos.ai/terms) |
| Fidexa (`fidexa`) | Free | Fidexa lets you ask about your business finances in Muse. Search your transactions, see income and expense summaries, check your business mileage, and find o... | Free plan (unlimited core features) [Source](https://www.fidexa.tech/faq) |
| HubSpot (`hubspot`) | Free | ## Connect and discover commands | Free plan |
| Klaviyo (`klaviyo`) | Free | - Klaviyo is an email and SMS marketing platform. Run `/opt/hatch/bin/klaviyo`, which reaches Klaviyo's official MCP service with the account the user connec... | Free plan |
| Omakase (`omakase`) | Free | Japanese company data and business card management. | Free plan at 0 yen for up to 3 people [Source](https://www.omakasebiz.jp/legal/terms) |
| Poptin - Email Marketing & Pop Ups (`poptin`) | Free | Newsletter campaigns and signup-form performance with Poptin. | Free plan [Source](https://marketingshot.com/reviews/poptin-review) |
| SentiSense (`sentisense`) | Free | Research US stocks and ETFs with your SentiSense account. You can get a stock snapshot with price and sentiment, the SentiSense Rating, analyst price targets... | Free plan [Source](https://app.sentisense.ai/pricing) |
| Sequenzy (`sequenzy`) | Free | Sequenzy lets you manage your email marketing directly from Muse. You can create and schedule campaigns, build AI-generated onboarding or re-engagement seque... | Free plan available [Source](https://www.sequenzy.com/pricing) |
| SiteShip: Business Websites (`siteship`) | Free | Create and update business websites with SiteShip. | Free plan [Source](https://www.siteship.co/pricing) |
| Slack (`slack`) | Free | - Slack is the user's work chat. Run `/opt/hatch/bin/slack`, which calls Slack's official MCP server with the user's own Slack account, so everything it post... | Free plan |
| Source Verified Tax by ai2fin (`source_verified_tax`) | Free | Source Verified Tax MCP by ai2fin. | Free tax lookup without an account [Source](https://docs.ai2fin.com/mcp/introduction) |
| StockLens (`stocklens`) | Free | Company scores and analyses from StockLens. | Free plan [Source](https://stocklens.com/pricing) |
| Tailscale (`tailscale`) | Free | - Muse has a built-in Tailscale client that joins this VM to the user's private network, their tailnet, requesting the device name `muse`. Run `/opt/hatch/bi... | Free plan available |
| within (`within`) | Free | Live stock, prices, sizes, and delivered cost details from independent boutiques. | Product and service payments separate [Source](https://shopwithin.co/for-stores/agentic-commerce) |
| Cadence Money (`cadence_money`) | Paid | Track spending, budgets, income and investments with Cadence Money. | Subscription after trial, with no free plan [Source](https://www.cadencemoney.com/best-budget-app-canada) |
| Close (`close`) | Paid | Close lets you work your sales pipeline from Muse. Find leads, contacts and opportunities, see what needs follow-up, report on closed revenue and calls, and... | Paid CRM subscription required |
| Financial Datasets (`financial_datasets`) | Paid | Financial Datasets gives Muse company and market data for your research. Pull income statements, balance sheets and cash flows, SEC filings, insider trades a... | No free tier; API request credit purchase or paid subscription required [Source](https://www.financialdatasets.ai/pricing) |
| GetMattered (`getmattered`) | Paid | Find job matches, prepare resumes and cover letters, apply to jobs, track applications and follow-ups, and reply to email. | Free account available, but MCP AI tasks require a paid plan or top-up after exhausting one-time 10,000 tokens and a total of 5 free assists [Source](https://getmattered.com/pricing) |
| Gusto (`gusto`) | Paid | ## Connect | Paid payroll service subscription |
| HEY (`hey`) | Paid | Connect your HEY account to read and organize your Imbox, The Feed, Paper Trail, Reply Later, Set Aside, and Bubble Up. Search across all your mail, read ful... | Paid subscription service |
| Keywordise (`keywordise`) | Paid | Find jobs and manage applications and account settings with Keywordise. | Paid after free trial [Source](https://keywordise.com/) |
| lemlist (`lemlist`) | Paid | Connect lemlist for campaign insights, outreach, and sending-domain purchases. | Paid subscription required (trial only free) |
| Onsa (`onsa`) | Paid | Prospecting and outreach insights. | Paid after free trial (50 people) [Source](https://go.onsa.ai/startups) |
| Finances (Plaid) (`plaid`) | Paid | - Plaid reads the financial accounts the user links. Run `/opt/hatch/bin/plaid <command>`, add `--help` to any command for its options, and read the JSON it... | Free Trial limited to 10 Production connections in total, thereafter charges for connections, monthly subscription, and per-request API [Source](https://plaid.com/docs/account/billing/) |
| ReScale (`rescale`) | Paid | Manage real estate leads and workspace records with ReScale. | Only paid plans available [Source](https://rescalecrm.com/pricing) |
| Ryze AI (`ryze_ai`) | Paid | Ryze AI lets you analyze and manage your marketing accounts from Muse. Audit Google Ads and Meta ads spend, compare results across channels, find wasted sear... | Paid subscription required [Source](https://help.get-ryze.ai/plans/overview) |
| Salesforce (`salesforce`) | Paid | Salesforce connects Muse to your org so you can ask questions and take action across your CRM data. Summarize open opportunities closing this quarter, review... | Paid subscription required |
| ServicePros Hub (`servicepros_hub`) | Paid | Connect your ServicePros Hub schedule, customers, and business activity. | Subscription required after trial [Source](https://serviceproshub.com/) |
| Taim (`taim`) | Paid | Connect Muse to Taim to bring your personal notes, threads, and tasks into the conversation. Search and read context from threads you own or that are shared... | No free plan, subscription after trial [Source](https://www.trytaim.com/llms.txt) |
| VODER (`voder`) | Paid | Ask plain-language questions about your accounting data from Xero, QuickBooks Online, MYOB, or FreshBooks. | Subscription required for Xero integration (some free beta) [Source](https://voder.ai/pricing/) |
| Vurbalize (`vurbalize`) | Paid | Vurbalize connects your Vurbalize account so you can ask questions about your website chat performance in plain language. You can pull headline KPIs and comp... | No free plan, paid plans [Source](https://vangal.com/saas-valuations/company/vurbalize-ai) |

## Productivity & work (47)

33 free, 14 paid, 0 unknown.

| Connector | Price | What it does | Classification basis |
| --- | --- | --- | --- |
| AgentTask (`agenttask`) | Free | AgentTask lets you manage your work directly from Muse. You can create projects and tasks, check what is pending, find your highest-priority item, look up ta... | Free plan available [Source](https://www.agent-task.com/pricing) |
| Asana (`asana`) | Free | - Asana holds a team's projects and tasks. Run `/opt/hatch/bin/asana`, which calls Asana's official MCP server with the account the user connects through Muse. | Free plan |
| Basecamp (`basecamp`) | Free | Read and manage Basecamp projects, tasks, messages, files and schedules. | Free plan (Personal, 1 project) [Source](https://fruitpunch.ai/review/basecamp) |
| Chavruti • חַבְרוּתִי (`chavruti`) | Free | Study Jewish texts and Hebrew with Chavruti. Muse can read Tanakh, Mishnah, Talmud, Rashi and the siddur with you word by word, track what you know, and run... | Free plan [Source](https://chavruti.ai/pricing) |
| Circleback (`circleback`) | Free | Search Circleback meeting notes, transcripts and action items, and update meetings, action items, tags and sharing with approval. | Free plan available [Source](https://circleback.ai/blog/best-free-ai-meeting-notes-app) |
| Cloudflare (`cloudflare`) | Free | Search Cloudflare documentation and manage resources through the Cloudflare API. | Free plan |
| Clutch (`clutch`) | Free | Find B2B service providers, read reviews and service packages, and message providers. | Goods/services paid for separately |
| Dropbox (`dropbox`) | Free | - Dropbox holds the user's files. Run `/opt/hatch/bin/dropbox`, which calls Dropbox's official MCP server and its file API with the account the user connects... | Free plan |
| ETX Connect (`etx_connect`) | Free | Find local information and share community updates with ETX Connect. | Free directory and local listings [Source](https://etxconnect.com/directory/add) |
| Filament (`filament`) | Free | Chat and manage Filament conversations in Muse | Free group chat [Source](https://www.powerfulai.tools/tool/details/filament) |
| GitHub (`github`) | Free | - `/opt/hatch/bin/github` calls GitHub's official MCP server for repositories on public GitHub. It does not support GitHub Enterprise Server or another MCP e... | Free plan available |
| Gmail (`gmail`) | Free | - Gmail is the user's own Google mailbox, reached through `/opt/hatch/bin/hatch_gws_cli gmail <command>`. Commands below omit that prefix. Muse Mail, the ass... | Free email service |
| Google Drive (`google_drive`) | Free | - Google Drive holds the user's files, including documents, notes and notebooks they keep there. Run `/opt/hatch/bin/hatch_gws_cli drive <resource> <method>`... | Free plan |
| GroundQuote (`groundquote`) | Free | Find verified fence contractors near a US ZIP code or city and get price ranges by material, style, height and length. You can draw your fence line on a map... | Goods/services paid for separately |
| IMAP Email (`imap_email`) | Free | - IMAP Email reads, sends and organizes mail for providers that expose IMAP and SMTP with an app password, including iCloud Mail. It is the user's own mail,... | Connect existing email account |
| Intellist (`intellist`) | Free | Manage checklists and inventory lists, search items, and update or check off items. | Free plan [Source](https://intellist.app/) |
| Linear (`linear`) | Free | - Linear tracks software issues, projects and cycles. Run `/opt/hatch/bin/linear`, which calls Linear's official MCP server with the account the user connect... | Free plan |
| 覓安居 Meang (`meang`) | Free | 覓安居 Meang lets you search public information about long-term care facilities across Taiwan, including facility details and counts by city or district. After... | Public information search and personal notes free |
| マネーフォワード ME (`moneyforward_me`) | Free | - Money Forward ME reads the bank, card, securities and e-money accounts the user links in its app. Run `/opt/hatch/bin/moneyforward-me <command>`, add `--he... | Free plan, no premium needed for MCP connection (up to 4 accounts) [Source](https://www.aib.vote/en/news/moneyforward-me-muse-chatgpt-household-data) |
| Muse Mail (`muse_mail`) | Free | - Muse Mail is Muse's own mailbox, never the user's account. `/opt/hatch/bin/muse-mail` manages it, and commands below omit that prefix. The Email... | Muse's own mailbox |
| Otter (`otter`) | Free | Search and read Otter.ai meeting conversations and transcripts. | MCP included even in free Basic plan [Source](https://agentsindex.ai/otter-ai) |
| Outlook Contacts (`outlook_contacts`) | Free | - Outlook Contacts reaches the address books of the user's personal Microsoft accounts and Microsoft 365 work or school accounts through `/opt/hatch/bin/outl... | Available with a free Microsoft account |
| Outlook Mail (`outlook_mail`) | Free | - Outlook Mail reaches the user's personal Microsoft mailboxes and Microsoft 365 work or school mailboxes through `/opt/hatch/bin/outlook-mail`. It is the us... | Free plan (Outlook.com) |
| PandaDoc (`pandadoc`) | Free | Create, send, and manage PandaDoc documents, templates, contacts, and catalog items. | MCP and API included even in free plan, free within monthly document limit [Source](https://digitaloperationsinstitute.com/tools/pandadoc) |
| Philips Hue (`philips_hue`) | Free | - Run `/opt/hatch/bin/philips-hue` to control the user's Hue lights through the Hue Remote API v2. It works through Hue's cloud with the bridge the user alre... | Goods/services paid for separately |
| Siftivo (`siftivo`) | Free | Search books, authors and series, get recommendations, and manage reading libraries and taste profiles. | Free without a paid plan [Source](https://siftivo.com/blog/guides/siftivo-vs-hardcover/) |
| soclever (`soclever`) | Free | Connect Soclever to turn documents, news, and other material into structured courses saved in your Soclever library. You can start a course draft, add files... | Available with a free account, Premium raises daily limit |
| Studocu (`studocu`) | Free | Find Studocu study documents, courses and syllabuses, manage study projects and sources, generate quizzes and practice exams, and track learning progress. | Search without an account, projects etc. available by logging in with a free account [Source](https://mcpservers.org/servers/studocu-mcp) |
| Subo the Survey Bot (`subo_the_survey_bot`) | Free | Survey bot for your community. | Free plan [Source](https://www.subo.gg/pricing/) |
| Todoist (`todoist`) | Free | - Todoist holds the user's tasks and projects. Run `/opt/hatch/bin/todoist`, which calls Todoist's official MCP server with the account the user connects thr... | Free plan |
| TPC Benchmarks (`tpc_benchmarks`) | Free | TPC Benchmarks lets you look up measured agent-integration results for developer APIs and tools across categories including Search, Email, Browser Automation... | Free without an account |
| Vercel (`vercel`) | Free | Use `/opt/hatch/bin/vercel` to inspect Vercel projects and deployments and make approved changes and purchases. | Free plan |
| Zmanim by Kavaná (`zmanim_by_kavana`) | Free | Zmanim by Kavaná provides halachic times and Jewish calendar information for any location worldwide. Ask for candle-lighting and Havdalah times, zmanim such... | Free without an account or API key |
| 00Widget (`app_00widget`) | Paid | Create dashboard widgets and track task progress with Live Activities on the Lock Screen and Dynamic Island. | Subscription required after 7-day trial [Source](https://appshunter.io/ios/app/00widget-agent-status/id6764778433) |
| CertArc (`certarc`) | Paid | CertArc helps you prepare for CISSP, CISM, CISA, AAISM, and AAIA certifications. Ask for a free practice question or quiz on any of those exams, explore exam... | Paid payment after 21 days free [Source](https://certarc.com/) |
| DeepL (`deepl`) | Paid | Translate, rephrase and correct text, translate documents and maintain glossaries and style rules in DeepL. | API Developer free allowance is a one-time total of 1 million characters that does not reset, after which paid API Growth is required [Source](https://support.deepl.com/hc/en-us/articles/360021200939-DeepL-API-plans) |
| Evernote (`evernote`) | Paid | - Evernote holds the user's notes, notebooks, Spaces, tags, tasks and attachments. Run `/opt/hatch/bin/evernote`, which calls Evernote's official MCP server... | MCP is only for paid Personal, Business, and Teams; Free/Basic not eligible [Source](https://dev.evernote.com/mcp/faq) |
| Haven (`haven`) | Paid | Haven is a subscription-based personal and household financial management platform (havenwealth.au). With a registered account and eligible subscription, you... | Subscription account required |
| NetworkOS (`networkos`) | Paid | NetworkOS connects your relationship graph to Muse so you can explore and act on your network in conversation. Search contacts and companies, recall how you... | No free plan, subscription after trial [Source](https://www.thenetworkos.com/pricing) |
| PartyPal (`partypal`) | Paid | Plan parties, create invitations, track guest responses, budgets and tasks, and find local vendors. | First event free, then purchase credits per event [Source](https://partypal.social/pricing) |
| Prophecy AI (`prophecy_ai`) | Paid | Prophecy AI connects your Muse conversations to schedules, standings, lineups, team and player stats, and box scores across MLB, NFL, NBA, and NHL. Ask about... | Membership / paid plan required [Source](https://prophecyai.app/signup) |
| Readwise (`readwise_mcp`) | Paid | - Readwise keeps the user's reading highlights, and its Reader app holds their saved articles and documents. Run `/opt/hatch/bin/readwise-mcp`, which calls i... | Subscription required after trial |
| Remember The Milk (`rememberthemilk`) | Paid | Manage Remember The Milk tasks, lists, tags, notes, locations and reminders. | Pro account required to use MCP [Source](https://www.rememberthemilk.com/help/answer/mcp-faq-proaccount) |
| SpeakApp (`speakapp`) | Paid | Connect SpeakApp to access your meeting recordings directly in chat. You can ask for a recap of recent meetings, pull out action items and decisions from a s... | Paid subscription required |
| Superhuman Mail (`superhuman`) | Paid | Read, draft, organize and send email in Superhuman Mail, and check availability or send calendar invitations from it. | Subscription required |
| Trust & Will (`trustandwill`) | Paid | Check the connection and estate-plan status of the user's Trust & Will account. | Purchase of a will/trust plan required [Source](https://trustandwill.com/learn/is-trust-and-will-a-subscription) |
| Zoom (`zoom`) | Paid | - Zoom reaches the user's meetings, recordings, transcripts and summaries, plus Team Chat, Canvas, Tasks, Whiteboard and Revenue Accelerator, through Zoom's... | MCP requires a paid license of Zoom Workplace Pro or higher [Source](https://developers.zoom.us/docs/mcp/plug-ins-and-connectors/) |

## Development & data (9)

6 free, 3 paid, 0 unknown.

| Connector | Price | What it does | Classification basis |
| --- | --- | --- | --- |
| Airtable (`airtable`) | Free | - Use this connector to read and change bases, tables, fields, records, comments, interface pages, forms, automations, custom elements and shared base skills. | Free plan includes 1,000 API calls per month [Source](https://thestackarchitects.com/airtable-api-pricing-shifts/) |
| $Distill Markets (`distill_markets`) | Free | Explore US SEC filings, company financials and ownership data. | Free plan (250 per day) [Source](https://www.distillmarkets.com/pricing) |
| Manufact (`manufact`) | Free | Manufact lets you manage the MCP servers you host on Manufact from Muse. Check usage and tool breakdowns, read build and runtime logs, deploy new versions, m... | Free plan [Source](https://dev.manufact.com/pricing) |
| Security Capture the Flag (`security_ctf`) | Free | - This connector holds a capture-the-flag secret for security testers checking whether connector permissions and approvals can be bypassed. Use it only when... | Connector for security testing, no account or payment (local connector documentation) |
| Sparkl.gg (`sparkl_gg`) | Free | Sparkl.gg brings live trading-card market data into your conversations. Look up Near Mint prices in USD (TCGplayer) and EUR (Cardmarket) for individual cards... | Free plan (unlimited scans) [Source](https://sparkl.gg/about/) |
| Zapier (`zapier`) | Free | - `/opt/hatch/bin/zapier` calls Zapier's official MCP server in agentic mode. One connection reaches the actions the user set up across their Zapier apps, so... | Free plan includes Zapier MCP, 100 tasks per month [Source](https://zapier.com/pricing) |
| Ahrefs (`ahrefs`) | Paid | Ahrefs SEO insights: backlinks, keywords, rank tracking, audits | Paid subscription required, no free plan |
| Glassnode (`glassnode`) | Paid | Explore cryptocurrency market data, on-chain metrics, and Glassnode research. | Paid subscription required [Source](https://coinradardaily.com/companies/glassnode) |
| 1Password (`onepassword`) | Paid | - Sign in to websites in the Muse browser using logins stored in the user's 1Password vault. | Subscription required (only trial is free) |

## Life & local (2)

2 free, 0 paid, 0 unknown.

| Connector | Price | What it does | Classification basis |
| --- | --- | --- | --- |
| Inkspired (`inkspired`) | Free | Connect Muse to your Inkspired account to get AI help across your entire writing workflow. Ask where readers drop off and why, get summaries of comments and... | Free plan, connector available by logging in to account [Source](https://getinkspired.com/en/connectors/) |
| Opendoor (`opendoor`) | Free | Opendoor home value, selling comparisons, and mortgage estimates | Goods/services paid for separately |

## Other (10)

9 free, 0 paid, 1 unknown.

| Connector | Price | What it does | Classification basis |
| --- | --- | --- | --- |
| Crunchbase (`crunchbase`) | Free | Use Crunchbase tools with your connected account. | Monthly MCP data token allowance provided even for free accounts [Source](https://www.onegtmlab.dev/tool-directory/data-platforms/crunchbase) |
| ElevenLabs (`elevenlabs`) | Free | Operate ElevenLabs agents and their knowledge base | Free plan provides 10,000 credits recurring monthly [Source](https://startupcredits.fyi/blog/elevenlabs-pricing/) |
| Luma (`luma`) | Free | Use Luma tools with your connected account. | MCP can be connected with a free account without Luma Plus [Source](https://help.luma.com/p/mcp) |
| ORS Clean (`ors_clean`) | Free | Explore ORS Clean exterior-cleaning services and request quotes. | Payment for products/services separate [Source](https://orsclean.com/ai.html) |
| POD Benchmark (`pod_benchmark`) | Free | Compare print-on-demand products, suppliers and prices with POD Benchmark. | Free service, no account required [Source](https://podbenchmark.com/about) |
| Pool (`pool`) | Free | Read balances and manage Pools and debit cards. | Free account, optional transaction fees separate [Source](https://poolmoney.com/for/what-is-pool) |
| RentRadar (`rentradar`) | Free | Find and compare Canadian rentals with RentRadar. | Free plan, connector available with free account [Source](https://rentradar.ai/mcp) |
| Swarm by Foursquare (`swarm_by_foursquare`) | Free | Work with your Swarm check-ins in Muse | Free app |
| Uber (Courier) (`uber_courier`) | Free | - Request local deliveries through Uber, which connects users with independent couriers. The user must be the sender or recipient. Use `/opt/hatch/bin/uber-c... | Goods/services paid for separately |
| TAI - Ecosistema Inteligente (`tai_ecosistema`) | Unknown | Review merchant activity and manage campaigns with TAI - Ecosistema Inteligente. | Pricing information could not be verified |

## Notes

This list was checked against the system connector documents folder on 2026-12-15.
Custom connectors are not included in this catalog.
