# Facts taken from bushire-zagreb.com and zagreb-transfers.hr (checked 16 Dec 2026).
DOMAIN = "https://bus-rental-croatia.com"
BRAND = "Bus Rental Croatia"
OPERATOR = "Zagreb Transfers"
PHONE = "+385 97 601 9558"
PHONE_LINK = "+385976019558"
WA = "https://wa.me/385976019558"
EMAIL = "info@zagreb-transfers.hr"
EMAIL_SALES = "prodaja@zagreb-transfers.hr"
STREET = "Borongajska cesta 81a"
POSTCODE = "10000"
CITY = "Zagreb"
FORM_ENDPOINT = "https://formsubmit.co/ajax/nikolacvitanovic.hr@gmail.com"  # same endpoint as bushire-zagreb.com

# Vehicles (bushire-zagreb.com fleet page)
VEHICLES = [
  dict(slug="minivan-hire-croatia", name="Mercedes V-Class minivan", short="Minivan", seats="up to 8 passengers", pax=8,
       img="van-with-driver-croatia.webp", luggage="6–8 suitcases",
       kw="Minivan hire Croatia",
       best="families, small business teams, airport runs and private-driver days",
       body=[
        "The V-Class is the vehicle most travellers mean when they ask for a <strong>van with driver in Croatia</strong>. Eight passenger seats face forward or in a lounge layout, the sliding doors make loading easy at narrow hotel entrances in old towns, and the boot takes six to eight suitcases.",
        "Because it is small enough for city streets, it is the right choice for door-to-door trips: a pickup in the pedestrian-adjacent lanes of Zagreb's Upper Town, a drop-off at a villa above Opatija or a quick run from Split Airport to a Trogir apartment. It is also the only vehicle in the fleet with published fixed fares, so you can see the price before you ask.",
        "Choose the minivan when your group has up to eight people. With nine or more passengers, a Sprinter minibus almost always costs less per head than two minivans."]),
  dict(slug="minibus-hire-croatia", name="Mercedes Sprinter minibus", short="Minibus", seats="17–19 seats", pax=19,
       img="sprinter-minibus-croatia.webp", luggage="around 19 suitcases",
       kw="Minibus hire Croatia",
       best="wedding guests, sports teams, corporate groups and day trips",
       body=[
        "A Sprinter is the workhorse of group travel in Croatia. With 17 to 19 seats it carries a football squad with its kit, a hen party from Zagreb to the coast or a group of colleagues from a conference hotel to a vineyard lunch in Plešivica.",
        "It is still nimble enough for island ferries and the switchback roads down to Makarska, which a full-size coach handles more slowly. High roof, air conditioning and a luggage area at the back make it comfortable for long legs such as Zagreb to Split.",
        "If your group is between 9 and 19 people, this is the vehicle to ask for. Above 19, look at the Setra VIP midibus or a coach."]),
  dict(slug="vip-minibus-croatia", name="Sprinter VIP minibus", short="VIP minibus", seats="17+1+1 seats", pax=17,
       img="minibus-interior-croatia.webp", luggage="cabin and rear luggage space",
       kw="VIP minibus Croatia",
       best="executives, delegations, incentive groups and premium tours",
       body=[
        "The VIP version of the Sprinter swaps standard bench seating for reclining leather seats with more legroom. The numbers 17+1+1 mean seventeen passengers plus the driver and a seat for a guide or tour leader.",
        "Companies book it for board visits, investor tours and incentive trips where the ride is part of the experience. It is also popular for weddings, because it looks good in photos outside the church.",
        "Ask for it by name in your quote request; availability is more limited than for the standard Sprinter, so book early in summer."]),
  dict(slug="midibus-hire-croatia", name="Setra VIP midibus", short="Midibus", seats="30+1+1 seats", pax=30,
       img="vip-midibus-croatia.webp", luggage="underfloor luggage hold",
       kw="Midibus hire Croatia",
       best="mid-sized groups of 20–30, delegations and tours",
       body=[
        "Groups of 20 to 30 people fall between a minibus and a coach. The Setra midibus fills that gap with 30 passenger seats, a driver seat and a guide seat, and it has a proper underfloor luggage hold like a big coach.",
        "It feels like a touring coach inside but is shorter, so it reaches hotels in Dubrovnik's Lapad or Rovinj's centre more easily than a 12-metre bus. That makes it a smart choice for school classes, choirs, wine clubs and conference delegations.",
        "One midibus is usually cheaper than two Sprinters and keeps the whole group together."]),
  dict(slug="coach-hire-croatia", name="Tour coach", short="Coach", seats="46–59 seats", pax=59,
       img="tour-coach-croatia-navy.webp", luggage="large underfloor hold",
       kw="Coach hire Croatia",
       best="school trips, conferences, cruise groups and round trips",
       body=[
        "A full-size tour coach is the most economical way to move a large group around Croatia. Depending on the vehicle, it seats between 46 and 59 passengers, with reclining seats, air conditioning and a large underfloor hold for suitcases.",
        "Coaches are built for distance: Zagreb to Dubrovnik, a week-long loop through Istria, Plitvice and Dalmatia, or a cross-border trip to Ljubljana, Vienna or Budapest. Your driver plans legal rest breaks and, on multi-day tours, stays with the group.",
        "If your group is over 59 people, combine a coach with a minibus or ask for a three-axle coach or a double-decker."]),
  dict(slug="three-axle-coach-croatia", name="Three-axle coach", short="3-axle coach", seats="67+2+1 seats", pax=67,
       img="three-axle-coach-croatia.webp", luggage="extra-large luggage hold",
       kw="Large coach rental Croatia",
       best="long tours and large groups with a lot of luggage",
       body=[
        "The three-axle coach is the long-distance specialist of the fleet: 67 passenger seats plus two crew seats and a guide seat. The extra axle adds stability on motorways and space in the luggage hold.",
        "It suits tour operators running multi-day itineraries, student groups heading to the coast with a week's luggage, and congress organisers who want one vehicle instead of two.",
        "Access to some old-town centres is restricted for vehicles of this size, so we plan pickup points with you in advance."]),
  dict(slug="double-decker-bus-rental-croatia", name="Double-decker coach", short="Double-decker", seats="up to 85 seats", pax=85,
       img="double-decker-bus-rental-croatia.webp", luggage="large luggage hold",
       kw="Double-decker bus rental Croatia",
       best="festivals, big events, fan groups and very large tours",
       body=[
        "With up to 85 seats, the double-decker carries the largest single group of any vehicle we offer. It is the answer for festival shuttles, company-wide events, fan clubs travelling to a match and big student exchanges.",
        "Upstairs passengers get a panoramic view of the motorway through Lika or the coastal road; downstairs is closer to the driver and the door, which helps with older passengers.",
        "Double-deckers need planning: some routes have height limits and some city centres are closed to large buses. Send us your pickup and drop-off points and we will check them."]),
]

# Published route fares.
# zt = lowest published fare on zagreb-transfers.hr ("from" price)
# bh = fixed 8-seat minivan fare on bushire-zagreb.com
# km/time are approximate road distance and drive time.
ROUTES = [
 dict(slug="zagreb-to-split", a="Zagreb", b="Split", zt=505, bh=660, km=410, t="about 4 h", kw=True),
 dict(slug="zagreb-to-ljubljana", a="Zagreb", b="Ljubljana", zt=205, bh=230, km=140, t="about 1 h 45 min", kw=True),
 dict(slug="zagreb-to-plitvice-lakes", a="Zagreb", b="Plitvice Lakes", zt=200, bh=235, km=130, t="about 2 h", kw=True),
 dict(slug="zagreb-to-opatija", a="Zagreb", b="Opatija", zt=250, bh=None, km=175, t="about 2 h", kw=True),
 dict(slug="zagreb-to-budapest", a="Zagreb", b="Budapest", zt=505, bh=595, km=345, t="about 3 h 45 min", kw=True),
 dict(slug="zagreb-to-dubrovnik", a="Zagreb", b="Dubrovnik", zt=730, bh=995, km=600, t="about 6 h 30 min"),
 dict(slug="zagreb-to-zadar", a="Zagreb", b="Zadar", zt=375, bh=460, km=285, t="about 3 h"),
 dict(slug="zagreb-to-pula", a="Zagreb", b="Pula", zt=350, bh=430, km=265, t="about 3 h"),
 dict(slug="zagreb-to-rijeka", a="Zagreb", b="Rijeka", zt=230, bh=290, km=165, t="about 2 h"),
 dict(slug="zagreb-to-rovinj", a="Zagreb", b="Rovinj", zt=385, bh=435, km=255, t="about 3 h"),
 dict(slug="zagreb-to-porec", a="Zagreb", b="Poreč", zt=305, bh=None, km=250, t="about 3 h"),
 dict(slug="zagreb-to-makarska", a="Zagreb", b="Makarska", zt=555, bh=None, km=470, t="about 4 h 45 min"),
 dict(slug="zagreb-to-krk", a="Zagreb", b="Krk", zt=255, bh=None, km=200, t="about 2 h 30 min"),
 dict(slug="zagreb-to-varazdin", a="Zagreb", b="Varaždin", zt=110, bh=145, km=85, t="about 1 h 10 min"),
 dict(slug="zagreb-to-osijek", a="Zagreb", b="Osijek", zt=370, bh=None, km=280, t="about 3 h"),
 dict(slug="zagreb-to-vienna", a="Zagreb", b="Vienna", zt=450, bh=600, km=370, t="about 4 h"),
 dict(slug="zagreb-to-venice", a="Zagreb", b="Venice", zt=465, bh=605, km=390, t="about 4 h 30 min"),
 dict(slug="zagreb-to-graz", a="Zagreb", b="Graz", zt=265, bh=330, km=180, t="about 2 h 15 min"),
 dict(slug="zagreb-to-trieste", a="Zagreb", b="Trieste", zt=290, bh=None, km=240, t="about 2 h 45 min"),
 dict(slug="zagreb-to-bled", a="Zagreb", b="Lake Bled", zt=240, bh=None, km=175, t="about 2 h 15 min"),
 dict(slug="zagreb-to-sarajevo", a="Zagreb", b="Sarajevo", zt=485, bh=None, km=400, t="about 5 h"),
 dict(slug="zagreb-to-belgrade", a="Zagreb", b="Belgrade", zt=485, bh=None, km=390, t="about 4 h"),
 dict(slug="zagreb-to-munich", a="Zagreb", b="Munich", zt=660, bh=None, km=560, t="about 6 h"),
 dict(slug="zagreb-to-mostar", a="Zagreb", b="Mostar", zt=660, bh=None, km=520, t="about 6 h"),
]

# Zagreb Airport to central hotels (zagreb-transfers.hr)
AIRPORT_HOTELS = [("Sheraton Zagreb", 45), ("The Westin Zagreb", 45), ("Esplanade Zagreb", 45), ("Hotel Zonar", 45),
                  ("DoubleTree by Hilton", 40), ("Hotel Dubrovnik", 40), ("Zagreb Main Station (Glavni kolodvor)", 40)]
# Zagreb to other airports (zagreb-transfers.hr)
OTHER_AIRPORTS = [("Ljubljana Airport (LJU)", 230), ("Trieste Airport (TRS)", 310), ("Venice Marco Polo (VCE)", 460),
                  ("Belgrade Airport (BEG)", 460), ("Split Airport (SPU)", 470), ("Munich Airport (MUC)", 710),
                  ("Dubrovnik Airport (DBV)", 750), ("Prague Airport (PRG)", 800), ("Rome Fiumicino (FCO)", 1120)]
# Plitvice from other cities (zagreb-transfers.hr)
PLITVICE_FROM = [("Zadar", 165), ("Zagreb", 200), ("Rijeka", 240), ("Opatija", 260), ("Split Airport", 280), ("Šibenik", 285),
                 ("Trogir", 295), ("Split", 325), ("Ljubljana", 320), ("Rovinj", 340), ("Poreč", 340), ("Umag", 370),
                 ("Makarska", 375), ("Dubrovnik", 545)]
# Short trips around Zagreb (zagreb-transfers.hr)
NEAR_ZAGREB = [("Sesvete", 40), ("Samobor", 50), ("Velika Gorica", 55), ("Zaprešić", 60), ("Karlovac", 100),
               ("Varaždin", 110), ("Donja Stubica", 120), ("Žumberak", 140), ("Rastoke", 150), ("Maribor", 180)]
# Islands and coast (zagreb-transfers.hr)
COAST_MORE = [("Malinska (Krk)", 240), ("Rab", 290), ("Pag", 375), ("Novalja", 430), ("Vodice", 405), ("Brač", 525), ("Hvar", 685), ("Korčula", 700)]
