import json, os, sys, html
sys.path.insert(0, os.path.dirname(__file__))
from site_data import *
from content_routes import R
from content_cities import C
from content_services import S, G

OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
TODAY = "2026-12-16"
PAGES = []  # (filename, priority)
IMAGES = {}  # filename -> [(src, title)]
GA_ID = ""  # set GA4 measurement ID, e.g. G-XXXXXXX

def esc(s): return html.escape(s, quote=True)
SMALL = {"a","an","and","or","for","to","from","in","of","the","with","by","on","at","per"}
def tcase(t):
    out=[]
    for i,w in enumerate(t.split(" ")):
        if i>0 and w.lower() in SMALL: out.append(w.lower()); continue
        out.append("-".join(p[:1].upper()+p[1:] if p else p for p in w.split("-")))
    return " ".join(out)
def eur(n): return f"€{n:,}"
def url(fn): return DOMAIN + "/" + ("" if fn == "index.html" else fn)

ROUTE = {r["slug"]: r for r in ROUTES}
VEH = {v["slug"]: v for v in VEHICLES}

NAV = [("index.html","Home"),("fleet.html","Fleet"),("services.html","Services"),("destinations.html","Destinations"),
       ("prices.html","Routes & Prices"),("faq.html","FAQ"),("contact.html","Contact")]

BUSINESS = {"@context":"https://schema.org","@type":"LocalBusiness","@id":DOMAIN+"/#business","name":BRAND,
 "alternateName":["Bus rental Croatia","bus-rental-croatia.com"],
 "description":"Bus rental in Croatia with professional drivers: minivans, Sprinter minibuses, VIP midibuses, tour coaches and double-deckers for up to 85 passengers. Operated by Zagreb Transfers.",
 "url":DOMAIN+"/","telephone":PHONE,"email":EMAIL,"image":DOMAIN+"/images/coach-rental-croatia-hero.webp","logo":DOMAIN+"/favicon.svg",
 "address":{"@type":"PostalAddress","streetAddress":STREET,"addressLocality":CITY,"postalCode":POSTCODE,"addressCountry":"HR"},
 "openingHoursSpecification":{"@type":"OpeningHoursSpecification","dayOfWeek":["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"],"opens":"00:00","closes":"23:59"},
 "priceRange":"€€","currenciesAccepted":"EUR","paymentAccepted":"Cash, Credit Card, Bank transfer",
 "areaServed":[{"@type":"Country","name":"Croatia"},{"@type":"Country","name":"Slovenia"},{"@type":"Country","name":"Austria"},{"@type":"Country","name":"Hungary"},{"@type":"Country","name":"Italy"}],
 "parentOrganization":{"@type":"Organization","name":OPERATOR,"url":"https://www.zagreb-transfers.hr/"},
 "sameAs":["https://www.zagreb-transfers.hr/"]}

def ld(o): return '<script type="application/ld+json">' + json.dumps(o, ensure_ascii=False, separators=(",",":")) + '</script>'

def crumbs(items):
    lst = [{"@type":"ListItem","position":i+1,"name":n,"item":url(f)} for i,(f,n) in enumerate(items)]
    vis = " / ".join(f'<a href="{f}">{esc(n)}</a>' if i < len(items)-1 else esc(n) for i,(f,n) in enumerate(items))
    return ld({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":lst}), f'<nav class="crumbs" aria-label="Breadcrumb"><div class="wrap">{vis}</div></nav>'

def faq_ld(faq):
    return ld({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":html.unescape(a)}} for q,a in faq]})

def faq_html(faq, h="Frequently asked questions"):
    if not faq: return ""
    return f'<h2>{h}</h2><div class="faq">' + "".join(f'<details><summary>{esc(q)}</summary><p>{a}</p></details>' for q,a in faq) + '</div>'

CTA = f'''<section class="cta"><div class="wrap"><div><h2>Tell us where your group is going</h2><p>Date, route and number of passengers are enough. We reply with a fixed written price, typically in under an hour.</p></div>
<div class="cta-b"><a class="btn" href="contact.html">Request a quote</a><a class="btn wa" href="{WA}">WhatsApp {PHONE}</a></div></div></section>'''

def footer():
    col = lambda t, links: f'<div><h4>{t}</h4><ul>' + "".join(f'<li><a href="{f}">{esc(n)}</a></li>' for f,n in links) + '</ul></div>'
    veh = [(v["slug"]+".html", v["kw"]) for v in VEHICLES]
    srv = [(s["slug"]+".html", s["nav"]) for s in S]
    cit = [(c["slug"]+".html", f'Bus rental {c["city"]}') for c in C]
    rts = [(r["slug"]+".html", f'{r["a"]} to {r["b"]}') for r in ROUTES[:12]]
    return f'''<footer class="site"><div class="wrap fgrid">
<div class="fabout"><a class="logo inv" href="index.html">{LOGO}</a><p>Bus and coach rental with driver across Croatia and neighbouring countries. A service of <a href="https://www.zagreb-transfers.hr/">{OPERATOR}</a>.</p>
<p>{STREET}<br>{POSTCODE} {CITY}, Croatia<br><a href="tel:{PHONE_LINK}">{PHONE}</a><br><a href="mailto:{EMAIL}">{EMAIL}</a><br>Open 24/7</p></div>
{col("Vehicles", veh)}{col("Services", srv)}{col("Destinations", cit)}{col("Popular routes", rts)}
</div><div class="wrap fbot"><span>© 2026 {BRAND} · operated by {OPERATOR}</span><span><a href="guides.html">Guides</a> · <a href="about.html">About</a> · <a href="privacy.html">Privacy</a> · <a href="sitemap.html">Sitemap</a></span></div></footer>'''

LOGO = '<svg width="38" height="38" viewBox="0 0 40 40" aria-hidden="true"><rect width="40" height="40" rx="9" fill="#0b4f6c"/><path d="M8 25V13a3 3 0 0 1 3-3h18a3 3 0 0 1 3 3v12" fill="none" stroke="#fff" stroke-width="2.4"/><path d="M8 19h24" stroke="#fff" stroke-width="2.4"/><circle cx="14" cy="28" r="2.6" fill="#f2b33d"/><circle cx="26" cy="28" r="2.6" fill="#f2b33d"/><path d="M5 33c5-3 10 3 15 0s10 3 15 0" stroke="#f2b33d" stroke-width="2" fill="none"/></svg><span class="wm"><span class="name">Bus Rental <em>Croatia</em></span><span class="sub">coach · minibus · van with driver</span></span>'

JS = """<script>
var b=document.querySelector('.menu-btn');b.addEventListener('click',function(){var o=document.body.classList.toggle('nav-open');b.setAttribute('aria-expanded',o)});
var f=document.getElementById('quoteForm');if(f){var p=new URLSearchParams(location.search);['from','to','pax','vehicle'].forEach(function(k){var e=f.querySelector('[name="'+k+'"]');if(e&&p.get(k))e.value=p.get(k)});
var st=document.getElementById('formStatus'),btn=f.querySelector('button[value=mail]');
function say(t,c){st.textContent=t;st.className='fstatus'+(c?' '+c:'')}
function post(u,o,ms){var c=new AbortController(),t=setTimeout(function(){c.abort()},ms);return fetch(u,{method:'POST',headers:{'Content-Type':'application/json','Accept':'application/json'},body:JSON.stringify(o),signal:c.signal}).finally(function(){clearTimeout(t)})}
f.addEventListener('submit',function(e){e.preventDefault();var d=new FormData(f);
if(e.submitter&&e.submitter.value==='wa'){var t='Bus rental request (bus-rental-croatia.com)%0A';d.forEach(function(v,k){if(v&&k[0]!=='_')t+=k+': '+encodeURIComponent(v)+'%0A'});location.href='WAURL?text='+t;return}
var o={};d.forEach(function(v,k){o[k]=String(v).trim()});o.page=location.href;
if(!o.name){say('Please enter your name.','err');f.name.focus();return}
if(!/^[^\\s@]+@[^\\s@]+\\.[^\\s@]{2,}$/.test(o.email||'')){say('Please enter a valid e-mail address so we can send you the price.','err');f.email.focus();return}
btn.disabled=true;say('Sending…');
post('/api/quote',o,15000).then(function(r){if(r.ok)return true;if(r.status===503)return post('FORMURL',Object.assign({_subject:'New request – bus-rental-croatia.com',_template:'table'},o),15000).then(function(r2){return r2.json().then(function(j){return j.success===true||j.success==='true'})});return false})
.then(function(ok){if(!ok)throw 0;f.reset();say('Thank you! Your request has been sent. We will reply with a fixed price shortly.','ok')})
.catch(function(){say('Sorry, the request could not be sent. Please call or WhatsApp PHONE, or e-mail EMAIL.','err')})
.finally(function(){btn.disabled=false})})}
</script>""".replace("WAURL", WA).replace("FORMURL", FORM_ENDPOINT).replace("PHONE", PHONE).replace("EMAIL", EMAIL)

def page(fn, title, desc, body, active=None, extra_ld="", og_img="images/coach-rental-croatia-hero.webp", prio="0.6", hero=None):
    GA = (f'<script async src="https://www.googletagmanager.com/gtag/js?id={GA_ID}"></script><script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments)}}gtag("js",new Date());gtag("config","{GA_ID}");</script>') if GA_ID else ""
    wp = {"@context":"https://schema.org","@type":"WebPage","@id":url(fn)+"#webpage","url":url(fn),"name":title,"description":desc,"inLanguage":"en",
          "isPartOf":{"@type":"WebSite","@id":DOMAIN+"/#website","url":DOMAIN+"/","name":BRAND,"publisher":{"@id":DOMAIN+"/#business"}},
          "primaryImageOfPage":{"@type":"ImageObject","url":DOMAIN+"/"+og_img,"width":1600,"height":900},"image":DOMAIN+"/"+og_img}
    extra_ld = ld(wp) + extra_ld
    title = tcase(title)
    PRE = f'<link rel="preload" as="image" href="{og_img}" fetchpriority="high">' if hero and og_img in hero else ''
    nav = "".join(f'<li><a href="{f}"{" class=on" if f==active else ""}>{n}</a></li>' for f,n in NAV)
    canonical = url(fn)
    robots = "noindex,follow" if fn == "404.html" else "index,follow,max-image-preview:large"
    doc = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{canonical}">
<meta name="robots" content="{robots}">
<meta property="og:type" content="website"><meta property="og:site_name" content="{BRAND}">
<meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{canonical}"><meta property="og:image" content="{DOMAIN}/{og_img}"><meta property="og:locale" content="en_GB">
<meta property="og:image:alt" content="{esc(title)}"><meta property="og:image:type" content="image/webp">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{esc(title)}"><meta name="twitter:description" content="{esc(desc)}"><meta name="twitter:image" content="{DOMAIN}/{og_img}">
<link rel="alternate" hreflang="en" href="{canonical}"><link rel="alternate" hreflang="x-default" href="{canonical}">
{PRE}
{GA}
<meta name="geo.region" content="HR"><meta name="geo.placename" content="Croatia">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Outfit:wght@500;600;700;800&family=Inter:wght@400;500;600&display=swap">
<link rel="stylesheet" href="styles.css">
{ld(BUSINESS)}
{extra_ld}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<div class="topline"><div class="wrap"><span>24/7 bookings · fixed prices · driver, fuel and tolls included</span><span><a href="mailto:{EMAIL}">{EMAIL}</a> · <a href="tel:{PHONE_LINK}">{PHONE}</a></span></div></div>
<header class="site"><div class="wrap bar">
<a class="logo" href="index.html">{LOGO}</a>
<nav id="nav" aria-label="Main"><ul>{nav}</ul></nav>
<div class="hcta"><a class="btn sm" href="contact.html">Get a quote</a></div>
<button class="menu-btn" aria-label="Menu" aria-expanded="false" aria-controls="nav"><span></span><span></span><span></span></button>
</div></header>
{hero or ""}
<main id="main">
{body}
</main>
{CTA}
{footer()}
{JS}
</body>
</html>'''
    doc = doc.replace('href="index.html"', 'href="/"')
    import re as _re
    imgs = []
    for m in _re.finditer(r'<img src="(images/[^"]+)" alt="([^"]*)"', doc):
        if m.group(1) not in [i[0] for i in imgs]: imgs.append((m.group(1), m.group(2)))
    IMAGES[fn] = imgs
    with open(os.path.join(OUT, fn), "w") as fh: fh.write(doc)
    PAGES.append((fn, prio))

def phero(h1, lead, img, kicker=""):
    return f'''<section class="phero"><img src="images/{img}" alt="{esc(h1)}" width="1600" height="900" fetchpriority="high"><div class="wrap phero-in">{f'<p class="kicker">{kicker}</p>' if kicker else ''}<h1>{h1}</h1><p class="lead">{lead}</p>
<div class="hbtn"><a class="btn" href="contact.html">Get a fixed price</a><a class="btn ghost" href="{WA}">WhatsApp</a></div></div></section>'''

def card(fn, img, h, p, tag=None):
    return f'<a class="card" href="{fn}"><img src="images/{img}" alt="{esc(h)}" loading="lazy" width="640" height="400">{f"<span class=tag>{tag}</span>" if tag else ""}<h3>{esc(h)}</h3><p>{p}</p><span class="more">Read more →</span></a>'

def price_table(rows, cols=("Route","Approx. time","From","8-seat minivan")):
    th = "".join(f"<th>{c}</th>" for c in cols)
    return f'<div class="tscroll"><table class="prices"><thead><tr>{th}</tr></thead><tbody>' + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows) + '</tbody></table></div>'

def route_row(r):
    return [f'<a href="{r["slug"]}.html">{esc(r["a"])} → {esc(r["b"])}</a>', r["t"], eur(r["zt"]), eur(r["bh"]) if r["bh"] else "on request"]

PRICE_NOTE = f'<p class="note">Prices are per vehicle, one way, in euros. “From” is the lowest published fare on <a href="https://www.zagreb-transfers.hr/">zagreb-transfers.hr</a>; the minivan column is the fixed fare for an 8-seat Mercedes minivan with driver, fuel and tolls. Minibus, midibus and coach prices are quoted individually.</p>'

def vehicle_strip():
    return '<div class="vstrip">' + "".join(f'<a href="{v["slug"]}.html"><img src="images/{v["img"]}" alt="{esc(v["name"])}" loading="lazy" width="320" height="200"><b>{esc(v["short"])}</b><span>{esc(v["seats"])}</span></a>' for v in VEHICLES) + '</div>'

def related(links, h="Related pages"):
    return f'<aside class="related"><h3>{h}</h3><ul>' + "".join(f'<li><a href="{f}">{esc(n)}</a></li>' for f,n in links) + '</ul></aside>'

def quote_form():
    opts = "".join(f'<option>{esc(v["short"])} ({esc(v["seats"])})</option>' for v in VEHICLES)
    return f'''<form id="quoteForm" class="qform">
<input type="hidden" name="_subject" value="New request – bus-rental-croatia.com"><input type="text" name="_honey" style="display:none">
<label>Name<input name="name" required autocomplete="name"></label>
<label>E-mail<input type="email" name="email" required autocomplete="email"></label>
<label>Phone / WhatsApp<input name="phone" autocomplete="tel"></label>
<label>Date<input type="date" name="date"></label>
<label>Pickup<input name="from" placeholder="e.g. Zagreb Airport"></label>
<label>Destination<input name="to" placeholder="e.g. Split"></label>
<label>Passengers<input type="number" name="pax" min="1" max="500"></label>
<label>Vehicle<select name="vehicle"><option>Not sure – recommend one</option>{opts}<option>Several vehicles</option></select></label>
<label class="full">Details (return trip, stops, luggage, flight number)<textarea name="details" rows="4"></textarea></label>
<div class="full fbtns"><button class="btn" type="submit" value="mail">Send request</button><button class="btn wa" type="submit" value="wa">Send via WhatsApp</button></div>
<p id="formStatus" class="fstatus full" role="status"></p></form>'''

# ---------------- HOME ----------------
def home():
    hero = f'''<section class="hero"><img src="images/coach-rental-croatia-hero.webp" alt="Bus rental Croatia – tour coach with driver" width="1600" height="900" fetchpriority="high">
<div class="wrap hero-in"><p class="kicker">Coaches · minibuses · vans with driver</p><h1>Bus rental Croatia</h1>
<p class="lead">Hire a bus with a professional driver anywhere in Croatia, from an 8-seat van to an 85-seat double-decker. Fixed prices, written quotes and a 24/7 dispatch in Zagreb.</p>
<form class="qbar" action="contact.html"><label>From<input name="from" placeholder="Zagreb Airport"></label><label>To<input name="to" placeholder="Split"></label><label>Passengers<input name="pax" type="number" min="1" placeholder="20"></label><button class="btn">Get a price</button></form>
<ul class="proof"><li><b>7</b> vehicle types</li><li><b>8–85</b> seats</li><li><b>24/7</b> dispatch</li><li><b>€0</b> hidden fees</li></ul></div></section>'''
    top = [ROUTE[s] for s in ["zagreb-to-split","zagreb-to-plitvice-lakes","zagreb-to-ljubljana","zagreb-to-opatija","zagreb-to-budapest","zagreb-to-dubrovnik","zagreb-to-zadar","zagreb-to-pula"]]
    faq = [("How much does bus rental in Croatia cost?","Every price is per vehicle and includes the driver, fuel and tolls. Published fares start at €40 from Zagreb Airport to central hotels; Zagreb to Split is from €505. Minibus and coach prices are quoted individually."),
           ("Do you rent buses without a driver?","No. All our vehicles come with a professional, licensed driver."),
           ("Where are you based?",f"Our base is at {STREET}, {POSTCODE} {CITY}. We cover the whole of Croatia and neighbouring countries."),
           ("How do I book?",f"Send the date, route and number of passengers through the form, by e-mail to {EMAIL} or on WhatsApp at {PHONE}. We reply with a fixed price, usually within the hour."),
           ("Can you take us abroad?","Yes. We drive to Slovenia, Austria, Hungary, Italy, Germany, Bosnia and Herzegovina, Serbia and Montenegro.")]
    body = f'''<div class="wrap content">
<section class="intro2"><h2>One call for every group journey in Croatia</h2><div><p>Croatia is a long, narrow country. From Zagreb in the north to Dubrovnik in the far south there are six hundred kilometres of motorway, mountains and coast, and most groups want to see more than one place. That is why so many visitors, schools, companies and tour operators look for <strong>bus rental in Croatia</strong> with a driver, rather than trains, scheduled coaches or a convoy of rental cars.</p>
<p>{BRAND} is the group transport service of {OPERATOR}, a Zagreb transport company. We supply the vehicle and the driver, plan the timing with you and give you a fixed price before you book.</p></div></section>
<h2>Choose your vehicle</h2><p>Seat counts like 30+1+1 mean passenger seats plus driver and guide seats.</p>
{vehicle_strip()}
<h2>What groups hire us for</h2>
<div class="grid3">{"".join(card(s["slug"]+".html", s["img"], s["nav"], esc(s["desc"][:120]).rsplit(" ",1)[0]+"…") for s in S[:9])}</div>
<p><a class="more" href="services.html">All services →</a></p>
<h2>Popular routes from Zagreb</h2><p>Fixed one-way prices per vehicle, published so you know the cost before you ask.</p>
{price_table([route_row(r) for r in top])}
{PRICE_NOTE}<p><a class="more" href="prices.html">All routes and prices →</a></p>
<h2>Bus rental across Croatia</h2><p>We are based in Zagreb and cover the whole country, from Istria to Dubrovnik and Slavonia.</p>
<div class="chips">{"".join(f'<a href="{c["slug"]}.html">{esc(c["city"])}</a>' for c in C)}</div>
<section class="steps"><h2>How booking works</h2><ol>
<li><b>Send the basics.</b> Date, pickup, destination and number of passengers.</li>
<li><b>Get a fixed price.</b> We suggest the right vehicle and confirm the cost in writing.</li>
<li><b>Confirm.</b> You receive the driver's name and phone number before the trip.</li>
<li><b>Travel.</b> The driver meets you, loads the luggage and drives. Pay by cash, card or invoice.</li></ol></section>
<h2>Why groups choose us</h2><div class="grid3 plain">
<div><h3>Prices you can see</h3><p>Most companies only say “price on request”. We publish fixed fares for dozens of routes, with driver, fuel and tolls included.</p></div>
<div><h3>Every size of group</h3><p>Seven vehicle types from 8 to 85 seats, plus several vehicles combined for congresses and festivals.</p></div>
<div><h3>Local and cross-border</h3><p>Croatia first, but also Ljubljana, Vienna, Budapest, Venice, Munich, Sarajevo and Belgrade.</p></div>
<div><h3>24/7 dispatch</h3><p>Flights land at night and plans change. Someone answers the phone at any hour.</p></div>
<div><h3>Planned to the rules</h3><p>Every itinerary respects EU driving and rest times, so your driver is rested and your schedule is realistic.</p></div>
<div><h3>Invoices for companies</h3><p>Agencies, schools and companies can pay by bank transfer against an invoice.</p></div></div>
<h2>Guides for group organisers</h2><div class="grid3">{"".join(card(g["slug"]+".html", g["img"], g["nav"], esc(g["desc"][:110]).rsplit(" ",1)[0]+"…") for g in G[:3])}</div>
{faq_html(faq)}
</div>'''
    page("index.html", "Bus Rental Croatia – Coach, Minibus & Van Hire with Driver",
         "Bus rental in Croatia with professional drivers. Vans, minibuses and coaches for 8 to 85 passengers. Fixed prices from Zagreb, airport transfers and tours. 24/7.",
         body, "index.html", faq_ld(faq), prio="1.0", hero=hero)

# ---------------- PRICES ----------------
def prices():
    lj, bc = crumbs([("index.html","Home"),("prices.html","Routes & prices")])
    body = f'''{bc}<div class="wrap content narrow">
<h1>Bus rental prices in Croatia: routes and fixed fares</h1>
<p class="big">All fares below are per vehicle, not per person, one way and in euros. The driver, fuel and road tolls are included. For a minibus, midibus or coach, send us your route and we will quote a fixed price.</p>
<h2>From Zagreb to Croatia and abroad</h2>
{price_table([route_row(r) for r in ROUTES])}
{PRICE_NOTE}
<h2 id="airport">Zagreb Airport to the city</h2>
{price_table([["Zagreb Airport → "+esc(h), "approx. 25 min", eur(p)] for h,p in AIRPORT_HOTELS] + [["Zagreb Airport → city centre (8-seat minivan)","approx. 25 min",eur(55)]], ("Transfer","Time","Price"))}
<h2 id="airports">Zagreb to other airports</h2>
{price_table([["Zagreb → "+esc(a), eur(p)] for a,p in OTHER_AIRPORTS], ("Transfer","From"))}
<h2 id="plitvice">To Plitvice Lakes</h2>
{price_table([[esc(a)+" → Plitvice Lakes", eur(p)] for a,p in PLITVICE_FROM], ("Transfer","From"))}
<h2 id="near">Short trips from Zagreb</h2>
{price_table([["Zagreb → "+esc(a), eur(p)] for a,p in NEAR_ZAGREB], ("Transfer","From"))}
<h2 id="islands">Islands and the coast</h2>
{price_table([["Zagreb → "+esc(a), eur(p)] for a,p in COAST_MORE], ("Transfer","From"))}
<p class="note">Island prices are for the road transfer; ferry tickets for the vehicle and passengers may be added depending on the island. We will confirm in your quote.</p>
<h2>What affects the price</h2>
<ul><li><b>Vehicle size</b>: a coach costs more in total but much less per seat.</li><li><b>Return trips and waiting time</b>: quoted together with the outward journey.</li><li><b>Season</b>: July, August and wedding weekends book out first.</li><li><b>One-way trips far from Zagreb</b>: the vehicle has to return empty.</li></ul>
<p>Read more in our guide: <a href="bus-rental-croatia-prices-guide.html">how much does bus rental in Croatia cost?</a></p>
</div>'''
    offers = {"@context":"https://schema.org","@type":"OfferCatalog","name":"Bus rental Croatia – route prices","itemListElement":[{"@type":"Offer","name":f'{r["a"]} → {r["b"]}',"price":r["zt"],"priceCurrency":"EUR","seller":{"@id":DOMAIN+"/#business"}} for r in ROUTES]}
    page("prices.html","Bus Rental Croatia Prices – Fixed Fares for 60+ Routes",
         "Published bus and van rental prices in Croatia: fixed fares from Zagreb to Split, Dubrovnik, Plitvice, Ljubljana, Budapest, airports and islands. Driver, fuel and tolls included.",
         body, "prices.html", lj+ld(offers), prio="0.9")

# ---------------- FLEET + VEHICLES ----------------
def fleet():
    lj, bc = crumbs([("index.html","Home"),("fleet.html","Fleet")])
    body = f'''{bc}<div class="wrap content">
<h1>Our fleet: from 8-seat vans to 85-seat double-deckers</h1>
<p class="big">Every vehicle is licensed, insured, air-conditioned and comes with a professional driver. Pick the one that matches your group size, or let us recommend it.</p>
<div class="grid3">{"".join(card(v["slug"]+".html", v["img"], v["name"], f'Best for {esc(v["best"])}.', v["seats"]) for v in VEHICLES)}</div>
<h2>Quick size guide</h2>
{price_table([[f'<a href="{v["slug"]}.html">{esc(v["name"])}</a>', esc(v["seats"]), esc(v["luggage"])] for v in VEHICLES], ("Vehicle","Seats","Luggage"))}
<p>Not sure? Read <a href="which-bus-size-do-i-need.html">which bus size do I need</a> or simply send us the number of passengers and suitcases.</p>
</div>'''
    page("fleet.html","Bus Fleet Croatia – Minivans, Minibuses, Coaches & Double-Deckers",
         "Our bus rental fleet in Croatia: Mercedes V-Class minivan, Sprinter minibus, VIP Sprinter, Setra VIP midibus, tour coaches, three-axle coach and double-decker.",
         body, "fleet.html", lj, prio="0.8")
    for v in VEHICLES:
        lj, bc = crumbs([("index.html","Home"),("fleet.html","Fleet"),(v["slug"]+".html", v["kw"])])
        others = [(o["slug"]+".html", o["kw"]) for o in VEHICLES if o is not v]
        fit = [r for r in ROUTES if r["bh"]][:6]
        extra = ""
        if v["slug"] == "minivan-hire-croatia":
            extra = "<h2>Fixed minivan fares from Zagreb</h2>" + price_table([[f'<a href="{r["slug"]}.html">{esc(r["a"])} → {esc(r["b"])}</a>', r["t"], eur(r["bh"])] for r in ROUTES if r["bh"]], ("Route","Time","8-seat minivan"))
        faq = [(f'How many passengers fit in the {v["name"]}?', f'The {v["name"]} has {v["seats"]}.'),
               (f'Is the {v["short"].lower()} rented with a driver?', 'Yes. All vehicles are rented with a professional driver; fuel and tolls are included in the quote.'),
               (f'How do I get a price for the {v["short"].lower()}?', f'Send the date, route and number of passengers through the <a href="contact.html">quote form</a>, by e-mail to {EMAIL} or via WhatsApp at {PHONE}.')]
        body = f'''{bc}<div class="wrap content two">
<article><h1>{esc(v["kw"])}: {esc(v["name"])} with driver</h1>
<p class="spec"><span>{esc(v["seats"])}</span><span>{esc(v["luggage"])}</span><span>A/C</span><span>Professional driver</span></p>
<img class="lead-img" src="images/{v["img"]}" alt="{esc(v["name"])} – {esc(v["kw"])}" width="1200" height="750">
{"".join(f"<p>{p}</p>" for p in v["body"])}
<h2>Best for</h2><p>{esc(v["best"]).capitalize()}.</p>
{extra}
{faq_html(faq)}</article>
{related(others, "Other vehicles")}</div>'''
        page(v["slug"]+".html", f'{v["kw"]} with Driver – {v["seats"][0].upper()+v["seats"][1:]}',
             f'{v["kw"]}: rent a {v["name"]} with {v["seats"]} and a professional driver. Fixed prices, airport transfers, tours and trips across Croatia.',
             body, "fleet.html", lj+faq_ld(faq), og_img="images/"+v["img"], prio="0.8")

# ---------------- SERVICES ----------------
def services():
    lj, bc = crumbs([("index.html","Home"),("services.html","Services")])
    body = f'''{bc}<div class="wrap content"><h1>Bus rental services in Croatia</h1>
<p class="big">Airport transfers, private drivers, weddings, conferences, school trips, sports teams, cruise groups and tours. Every service comes with a professional driver and a fixed price.</p>
<div class="grid3">{"".join(card(s["slug"]+".html", s["img"], s["nav"], esc(s["lead"][:130]).rsplit(" ",1)[0]+"…") for s in S)}</div></div>'''
    page("services.html","Bus Rental Services Croatia – Transfers, Tours, Weddings, Events",
         "All bus rental services in Croatia: airport transfers, private driver, van with driver, weddings, corporate events, school trips, sports teams, cruise groups and tours.",
         body, "services.html", lj, prio="0.8")
    for s in S:
        lj, bc = crumbs([("index.html","Home"),("services.html","Services"),(s["slug"]+".html", s["nav"])])
        secs = ""
        for h, ps in s["sections"]:
            secs += f"<h2>{h}</h2>" + "".join(f"<p>{p}</p>" for p in ps)
            if h.startswith("Fixed fares from the airport"):
                secs += price_table([["Zagreb Airport → "+esc(a), eur(p)] for a,p in AIRPORT_HOTELS] + [["Zagreb Airport → city centre (8-seat minivan)", eur(55)]], ("Transfer","Price"))
            if h.startswith("From Zagreb to airports"):
                secs += price_table([["Zagreb → "+esc(a), eur(p)] for a,p in OTHER_AIRPORTS], ("Transfer","From"))
            if h.startswith("Fixed van fares"):
                secs += price_table([[f'<a href="{r["slug"]}.html">{esc(r["a"])} → {esc(r["b"])}</a>', r["t"], eur(r["bh"])] for r in ROUTES if r["bh"]], ("Route","Time","8-seat minivan"))
            if h.startswith("Short trips around"):
                secs += price_table([["Zagreb → "+esc(a), eur(p)] for a,p in NEAR_ZAGREB], ("Transfer","From"))
        others = [(o["slug"]+".html", o["nav"]) for o in S if o is not s][:8] + [("fleet.html","Our fleet"),("prices.html","Routes & prices")]
        svc = ld({"@context":"https://schema.org","@type":"Service","name":s["h1"],"serviceType":s["nav"],"provider":{"@id":DOMAIN+"/#business"},"areaServed":{"@type":"Country","name":"Croatia"},"url":url(s["slug"]+".html")})
        body = f'''{bc}<div class="wrap content two"><article>
{secs}
<h2>Vehicles for this service</h2>{vehicle_strip()}
{faq_html(s["faq"])}</article>{related(others, "More services")}</div>'''
        page(s["slug"]+".html", s["title"], s["desc"], body, "services.html", lj+svc+(faq_ld(s["faq"]) if s["faq"] else ""),
             og_img="images/"+s["img"], prio="0.8", hero=phero(s["h1"], s["lead"], s["img"]))

# ---------------- DESTINATIONS ----------------
def destinations():
    lj, bc = crumbs([("index.html","Home"),("destinations.html","Destinations")])
    body = f'''{bc}<div class="wrap content"><h1>Bus rental across Croatia: cities and regions</h1>
<p class="big">Our vehicles start from Zagreb and travel the whole country. On the coast we also work with trusted partner drivers, so local transfers in Split, Dubrovnik, Zadar and Istria are available too.</p>
<div class="grid3">{"".join(card(c["slug"]+".html", c["img"], "Bus rental "+c["city"], esc(c["p"][0][:120]).rsplit(" ",1)[0]+"…") for c in C)}</div></div>'''
    page("destinations.html","Bus Rental Destinations in Croatia – Zagreb, Split, Dubrovnik & More",
         "Bus and minibus rental with driver in every part of Croatia: Zagreb, Split, Dubrovnik, Zadar, Pula, Rijeka, Šibenik, Makarska, Rovinj, Istria, Plitvice and more.",
         body, "destinations.html", lj, prio="0.8")
    for c in C:
        lj, bc = crumbs([("index.html","Home"),("destinations.html","Destinations"),(c["slug"]+".html", "Bus rental "+c["city"])])
        r = ROUTE.get(c["route"]) if c["route"] else None
        rblock = ""
        if r:
            rblock = f'<h2>Getting from Zagreb to {esc(c["city"])}</h2><p>The drive from Zagreb takes {r["t"]} and covers about {r["km"]} km. ' + \
                     f'The published fare starts at <b>{eur(r["zt"])}</b> per vehicle' + (f', and the fixed price for an 8-seat minivan is <b>{eur(r["bh"])}</b>' if r["bh"] else '') + \
                     f'. <a href="{r["slug"]}.html">See the {esc(r["a"])}–{esc(r["b"])} route</a>.</p>'
        pl = [p for a,p in PLITVICE_FROM if a == c["city"]]
        if pl and c["city"] != "Zagreb":
            rblock += f'<p>A transfer from {esc(c["city"])} to Plitvice Lakes is from <b>{eur(pl[0])}</b> per vehicle.</p>'
        if c["city"] == "Zagreb":
            rblock = '<h2>Fixed fares from Zagreb Airport</h2>' + price_table([["Zagreb Airport → "+esc(a), eur(p)] for a,p in AIRPORT_HOTELS], ("Transfer","Price"))
        others = [(o["slug"]+".html", "Bus rental "+o["city"]) for o in C if o is not c]
        faq = [(f'Can I rent a bus with driver in {c["city"]}?', f'Yes. Send us the date, pickup point and group size and we will offer a vehicle with driver for {c["city"]}.'),
               (f'Which airport is closest to {c["city"]}?', c["airport"])]
        body = f'''{bc}<div class="wrap content two"><article>
{"".join(f"<p>{p}</p>" for p in c["p"])}
<h2>Airport</h2><p>{esc(c["airport"])}</p>
<h2>Places groups visit from {esc(c["city"])}</h2><ul class="ticks">{"".join(f"<li>{esc(s)}</li>" for s in c["sights"])}</ul>
{rblock}
<h2>Vehicles available in {esc(c["city"])}</h2>{vehicle_strip()}
{faq_html(faq)}</article>{related(others, "Other destinations")}</div>'''
        lead = f'Minivans, minibuses and coaches with a professional driver for transfers, excursions and tours in and around {esc(c["city"])}.'
        page(c["slug"]+".html", f'Bus Rental {c["city"]} – Minibus & Coach Hire with Driver',
             f'Bus rental in {c["city"]}, Croatia: minivans, minibuses and coaches with driver for airport transfers, excursions and group tours. Fixed prices, 24/7.',
             body, "destinations.html", lj+faq_ld(faq), og_img="images/"+c["img"], prio="0.7",
             hero=phero(f'Bus rental {esc(c["city"])}', lead, c["img"], "Destination"))

# ---------------- ROUTES ----------------
def routes():
    for r in ROUTES:
        x = R[r["slug"]]
        name = f'{r["a"]} to {r["b"]}'
        lj, bc = crumbs([("index.html","Home"),("prices.html","Routes & prices"),(r["slug"]+".html", name)])
        rows = [["From (lowest published fare)", eur(r["zt"])]]
        if r["bh"]: rows.append(["8-seat Mercedes minivan, fixed", eur(r["bh"])])
        rows += [["Sprinter minibus (17–19)", "on request"],["Setra VIP midibus (30)","on request"],["Tour coach (46–59)","on request"],["Double-decker (up to 85)","on request"]]
        pp = f' That is about <b>{eur(round(r["bh"]/8))}</b> per person when all eight seats are used.' if r["bh"] else ""
        others = [(o["slug"]+".html", f'{o["a"]} to {o["b"]}') for o in ROUTES if o is not r][:12]
        faq = [(f'How long does the drive from {r["a"]} to {r["b"]} take?', f'{r["t"].capitalize()} without stops, for about {r["km"]} km.'),
               (f'How much is a private transfer from {r["a"]} to {r["b"]}?', f'The lowest published fare is {eur(r["zt"])} per vehicle, one way' + (f'; an 8-seat minivan is a fixed {eur(r["bh"])}' if r["bh"] else '') + '. Larger vehicles are quoted on request.'),
               ('Can we stop along the way?', 'Yes. Tell us the stops when you book and we will include them in the fixed price.'),
               (f'Do you also drive from {r["b"]} to {r["a"]}?', 'Yes, the route works in both directions at the same fares.')]
        trip = ld({"@context":"https://schema.org","@type":"Service","name":f'Private bus transfer {name}',"provider":{"@id":DOMAIN+"/#business"},
                   "offers":{"@type":"Offer","price":r["zt"],"priceCurrency":"EUR"},"areaServed":[r["a"], r["b"]]})
        body = f'''{bc}<div class="wrap content two"><article>
<p class="spec"><span>≈ {r["km"]} km</span><span>{r["t"]}</span><span>from {eur(r["zt"])}</span><span>Driver, fuel, tolls incl.</span></p>
<p>{x["intro"]}</p>
<h2>Prices for {esc(name)}</h2>
{price_table(rows, ("Vehicle","One way"))}
<p>All prices are per vehicle, not per person, and include the driver, fuel and tolls.{pp}</p>
<h2>Worth a stop on the way</h2><ul class="ticks">{"".join(f"<li>{esc(s)}</li>" for s in x["stops"])}</ul>
<h2>Local tip</h2><p>{esc(x["tip"])}</p>
<h2>Book this transfer</h2><p>Send us the date, the time and the number of passengers. <a href="contact.html?from={r["a"]}&amp;to={r["b"]}">Request a quote for {esc(name)} →</a></p>
{faq_html(faq)}</article>{related(others, "Other routes")}</div>'''
        himg = "minibus-adriatic-coast-croatia.webp" if r["b"] in ("Split","Dubrovnik","Makarska","Zadar","Opatija","Krk","Rovinj","Pula","Poreč","Rijeka") else "coach-rental-croatia-hero.webp"
        lead = f'Private bus, minibus and van transfer from {esc(r["a"])} to {esc(r["b"])} with a professional driver. {r["t"].capitalize()}, from {eur(r["zt"])} per vehicle.'
        page(r["slug"]+".html", f'{name} Transfer – Private Bus & Van from {eur(r["zt"])}',
             f'{name} by private bus, minibus or van with driver. {r["t"].capitalize()}, about {r["km"]} km, from {eur(r["zt"])} per vehicle. Fixed price incl. fuel and tolls.',
             body, "prices.html", lj+trip+faq_ld(faq), og_img="images/"+himg, prio="0.7", hero=phero(f'{esc(r["a"])} to {esc(r["b"])} transfer', lead, himg, "Route"))

# ---------------- GUIDES ----------------
def guides():
    lj, bc = crumbs([("index.html","Home"),("guides.html","Guides")])
    body = f'''{bc}<div class="wrap content"><h1>Guides for group travel in Croatia</h1>
<p class="big">Practical advice for organisers: prices, vehicle sizes, driver rules, itineraries and cruise ports.</p>
<div class="grid3">{"".join(card(g["slug"]+".html", g["img"], g["nav"], esc(g["desc"][:130]).rsplit(" ",1)[0]+"…") for g in G)}</div></div>'''
    page("guides.html","Group Travel Guides Croatia – Bus Rental Tips", "Guides for organising group travel by bus in Croatia: prices, choosing a bus size, driver hours rules, a 7-day itinerary and cruise ports.", body, None, lj, prio="0.6")
    for g in G:
        lj, bc = crumbs([("index.html","Home"),("guides.html","Guides"),(g["slug"]+".html", g["nav"])])
        secs = ""
        for h, ps in g["sections"]:
            secs += f"<h2>{h}</h2>"
            if all(p.startswith("<strong>") for p in ps) and len(ps) > 1:
                secs += "<ul>" + "".join(f"<li>{p}</li>" for p in ps) + "</ul>"
            else:
                secs += "".join(f"<p>{p}</p>" for p in ps)
            if h.startswith("Sample fixed fares"):
                secs += price_table([route_row(r) for r in ROUTES if r["bh"]])
        art = ld({"@context":"https://schema.org","@type":"Article","headline":g["h1"],"datePublished":TODAY,"dateModified":TODAY,"author":{"@type":"Organization","name":BRAND},"publisher":{"@id":DOMAIN+"/#business"},"image":DOMAIN+"/images/"+g["img"]})
        others = [(o["slug"]+".html", o["nav"]) for o in G if o is not g] + [("prices.html","Routes & prices"),("fleet.html","Our fleet")]
        body = f'''{bc}<div class="wrap content two"><article>{secs}</article>{related(others, "More guides")}</div>'''
        page(g["slug"]+".html", g["title"], g["desc"], body, None, lj+art, og_img="images/"+g["img"], prio="0.6", hero=phero(g["h1"], g["lead"], g["img"], "Guide"))

# ---------------- FAQ / ABOUT / CONTACT / PRIVACY / 404 / HTML SITEMAP ----------------
def misc():
    faq = [("Is the driver included in the price?","Yes. All vehicles are rented with a professional driver. Fuel and road tolls are included as well."),
           ("Are prices per person or per vehicle?","Per vehicle. The price does not change if you have fewer passengers than seats."),
           ("What is the cheapest way for a group to travel around Croatia?","For groups of more than about 15 people, a coach or minibus usually costs less per person than trains, scheduled buses or several rental cars, and it is door to door."),
           ("Which vehicle do I need?","1–8 passengers: minivan. 9–19: Sprinter minibus. 20–30: Setra VIP midibus. 31–59: tour coach. Up to 67: three-axle coach. Up to 85: double-decker."),
           ("How far in advance should I book?","As early as possible for July, August and wedding weekends. Out of season a few days is often enough, and we can sometimes help on the same day."),
           ("How do I pay?","By cash, card or online payment. Companies and agencies can pay by bank transfer against an invoice."),
           ("Do you track flights?","Yes. For airport pickups we follow your flight and adjust the pickup time; delays do not change the price."),
           ("Can we make stops during a transfer?","Yes. Mention the stops when you book so they are included in the fixed price."),
           ("Do you drive outside Croatia?","Yes: Slovenia, Austria, Hungary, Italy, Germany, Bosnia and Herzegovina, Serbia and Montenegro."),
           ("Can the driver wait during a day trip?","Yes. Waiting time is included in day-trip and excursion quotes."),
           ("Are there child seats?","Yes, on request. Tell us the children's ages when booking."),
           ("How long can a driver drive in one day?","Under EU rules usually up to 9 hours of driving per day, with a 45-minute break after 4.5 hours. We plan long trips around these limits."),
           ("Is there Wi-Fi or USB charging on board?","Our minibuses have USB charging. Ask about specific equipment for the vehicle in your quote."),
           ("Do you offer wedding transport?","Yes: guest shuttles with minibuses and coaches, VIP vans for the bridal party and late-night returns."),
           ("Who operates Bus Rental Croatia?",f"{BRAND} is a service of {OPERATOR}, based at {STREET}, {POSTCODE} {CITY}.")]
    lj, bc = crumbs([("index.html","Home"),("faq.html","FAQ")])
    body = f'{bc}<div class="wrap content narrow"><h1>Bus rental Croatia: frequently asked questions</h1>{faq_html(faq, "Booking, prices and vehicles")}</div>'
    page("faq.html","Bus Rental Croatia FAQ – Prices, Drivers, Vehicles & Booking","Answers to common questions about bus rental in Croatia: prices per vehicle, drivers, vehicle sizes, payment, flight tracking, cross-border trips and more.", body, "faq.html", lj+faq_ld(faq), prio="0.7")

    lj, bc = crumbs([("index.html","Home"),("about.html","About")])
    body = f'''{bc}<div class="wrap content narrow"><h1>About Bus Rental Croatia</h1>
<p class="big">{BRAND} is the national group transport service of {OPERATOR}, a transport company in Zagreb. We put one simple idea first: a group should know the price, the vehicle and the driver before it travels.</p>
<h2>Where we work</h2><p>Our dispatch and garage are at {STREET} in Zagreb. From there our vehicles cover the whole of Croatia and the neighbouring countries. On the coast we work with a small number of trusted partner drivers for local transfers in Split, Dubrovnik, Zadar and Istria.</p>
<h2>Who we work with</h2><p>Families on holiday, couples getting married, schools and universities, sports clubs, companies and congress organisers, travel agencies and tour operators. Some of them need one airport pickup; others need a dozen vehicles for a week.</p>
<h2>What we promise</h2><ul><li><b>A fixed price</b> in writing before you book.</li><li><b>A rested, professional driver</b> who follows EU driving rules.</li><li><b>Clean, air-conditioned, insured vehicles</b> that are regularly maintained.</li><li><b>An answer at any hour</b>, because flights do not land only in office hours.</li></ul>
<h2>Company details</h2><p>{OPERATOR}<br>{STREET}, {POSTCODE} {CITY}, Croatia<br>Phone and WhatsApp: <a href="tel:{PHONE_LINK}">{PHONE}</a><br>E-mail: <a href="mailto:{EMAIL}">{EMAIL}</a> · Sales: <a href="mailto:{EMAIL_SALES}">{EMAIL_SALES}</a><br>Website: <a href="https://www.zagreb-transfers.hr/">zagreb-transfers.hr</a></p></div>'''
    page("about.html","About Bus Rental Croatia – Operated by Zagreb Transfers","Bus Rental Croatia is the group transport service of Zagreb Transfers, based in Zagreb. Fixed prices, professional drivers and vehicles for 8 to 85 passengers.", body, None, lj, prio="0.5")

    lj, bc = crumbs([("index.html","Home"),("contact.html","Contact")])
    body = f'''{bc}<div class="wrap content contact"><div><h1>Request a bus rental quote</h1>
<p class="big">Fill in what you know; we will ask about the rest. Most requests get a fixed written price in under an hour, day or night.</p>{quote_form()}</div>
<aside class="cbox"><h2>Contact details</h2><p><b>Phone / WhatsApp</b><br><a href="tel:{PHONE_LINK}">{PHONE}</a></p><p><b>E-mail</b><br><a href="mailto:{EMAIL}">{EMAIL}</a><br><a href="mailto:{EMAIL_SALES}">{EMAIL_SALES}</a> (agencies & companies)</p>
<p><b>Address</b><br>{OPERATOR}<br>{STREET}<br>{POSTCODE} {CITY}, Croatia</p><p><b>Hours</b><br>Open 24/7, weekends and holidays included</p>
<p><a class="btn wa" href="{WA}">Chat on WhatsApp</a></p><p><a href="https://www.google.com/maps/search/?api=1&amp;query=Borongajska+cesta+81a+Zagreb">Open in Google Maps »</a></p></aside></div>'''
    page("contact.html","Contact Bus Rental Croatia – Get a Fixed Price Quote 24/7",f"Request a bus rental quote in Croatia. Call or WhatsApp {PHONE}, e-mail {EMAIL}. Based at {STREET}, Zagreb. Open 24/7.", body, "contact.html", lj, prio="0.8")

    body = f'''<div class="wrap content narrow"><h1>Privacy policy</h1>
<p>This website is operated by {OPERATOR}, {STREET}, {POSTCODE} {CITY}, Croatia. Contact: <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
<h2>What we collect</h2><p>When you send a quote request we receive the details you enter in the form: name, e-mail, phone number and trip details. We use them only to answer your request and to carry out the transport you book.</p>
<h2>How the form is sent</h2><p>Form messages are delivered by e-mail through the FormSubmit service. If you choose WhatsApp, your message is sent through WhatsApp under its own terms.</p>
<h2>How long we keep data</h2><p>We keep booking data for as long as required by Croatian accounting and tax law, and enquiries that did not lead to a booking for no longer than necessary.</p>
<h2>Your rights</h2><p>Under the GDPR you can ask to see, correct or delete your personal data. Write to <a href="mailto:{EMAIL}">{EMAIL}</a>. You can also complain to the Croatian Personal Data Protection Agency (AZOP).</p>
<h2>Cookies</h2><p>This site does not set its own tracking cookies. Fonts are loaded from Google Fonts.</p></div>'''
    page("privacy.html","Privacy Policy – Bus Rental Croatia","Privacy policy of bus-rental-croatia.com: what data the quote form collects and how it is used.", body, None, prio="0.2")

    body = '<div class="wrap content narrow"><h1>Page not found</h1><p class="big">The page you were looking for does not exist. Try the <a href="index.html">home page</a>, <a href="prices.html">routes and prices</a> or <a href="contact.html">contact us</a>.</p></div>'
    page("404.html","Page not found – Bus Rental Croatia","Page not found.", body)

def html_sitemap():
    groups = [("Main", [("index.html","Home"),("fleet.html","Fleet"),("services.html","Services"),("destinations.html","Destinations"),("prices.html","Routes & prices"),("guides.html","Guides"),("faq.html","FAQ"),("about.html","About"),("contact.html","Contact")]),
              ("Vehicles", [(v["slug"]+".html", v["kw"]) for v in VEHICLES]),
              ("Services", [(s["slug"]+".html", s["nav"]) for s in S]),
              ("Destinations", [(c["slug"]+".html", "Bus rental "+c["city"]) for c in C]),
              ("Routes", [(r["slug"]+".html", f'{r["a"]} to {r["b"]}') for r in ROUTES]),
              ("Guides", [(g["slug"]+".html", g["nav"]) for g in G])]
    body = '<div class="wrap content"><h1>Sitemap</h1><div class="smap">' + "".join(f'<div><h2>{t}</h2><ul>' + "".join(f'<li><a href="{f}">{esc(n)}</a></li>' for f,n in l) + '</ul></div>' for t,l in groups) + '</div></div>'
    page("sitemap.html","Sitemap – Bus Rental Croatia","All pages of bus-rental-croatia.com.", body, prio="0.3")

home(); prices(); fleet(); services(); destinations(); routes(); guides(); misc(); html_sitemap()

with open(os.path.join(OUT,"sitemap.xml"),"w") as fh:
    fh.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">\n')
    for fn, pr in PAGES:
        if fn == "404.html": continue
        im = "".join(f"<image:image><image:loc>{DOMAIN}/{src}</image:loc></image:image>" for src,_ in IMAGES.get(fn, [])[:10])
        fh.write(f"  <url><loc>{url(fn)}</loc><lastmod>{TODAY}</lastmod><priority>{pr}</priority>{im}</url>\n")
    fh.write("</urlset>\n")
with open(os.path.join(OUT,"robots.txt"),"w") as fh:
    fh.write(f"User-agent: *\nAllow: /\n\nSitemap: {DOMAIN}/sitemap.xml\n")
with open(os.path.join(OUT,"favicon.svg"),"w") as fh:
    fh.write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 40 40"><rect width="40" height="40" rx="9" fill="#0b4f6c"/><path d="M8 25V13a3 3 0 0 1 3-3h18a3 3 0 0 1 3 3v12" fill="none" stroke="#fff" stroke-width="2.4"/><path d="M8 19h24" stroke="#fff" stroke-width="2.4"/><circle cx="14" cy="28" r="2.6" fill="#f2b33d"/><circle cx="26" cy="28" r="2.6" fill="#f2b33d"/></svg>')
print(len(PAGES), "pages")
