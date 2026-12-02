#!/usr/bin/env python3
"""Builds alternative layouts (options 2 and 3) of the About us, Our services and Contact us pages
into /home/claude/preview for side-panel review. Option 1 is the page built by gen_pages.py.
  python3 tools/gen_page_options.py"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gen_pages as g
e = g.e
D = "/home/claude/preview"

EXTRA2 = """<style>
.lp .pillars{display:grid;gap:12px;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));margin-top:14px}
.lp .pillars .card{margin:0}.lp .pillars .n{font-size:28px;font-weight:800;color:var(--accent-light,#d98a9d);line-height:1}
.lp .steps{counter-reset:s;list-style:none;padding:0;margin:14px 0 0;display:grid;gap:10px}
.lp .steps li{counter-increment:s;background:var(--card);border:1px solid var(--line);border-radius:10px;padding:12px 14px 12px 52px;position:relative}
.lp .steps li::before{content:counter(s);position:absolute;left:14px;top:50%;transform:translateY(-50%);width:26px;height:26px;border-radius:50%;background:#800020;color:#fff;font-weight:800;display:flex;align-items:center;justify-content:center}
.lp .grp{display:grid;gap:12px;grid-template-columns:repeat(auto-fit,minmax(340px,1fr));margin-top:14px}
.lp .grp .card{margin:0}.lp .grp h3{margin:0 0 8px}.lp .grp ul{margin:0;padding-left:18px}.lp .grp li{margin:5px 0}
.lp .tag{display:inline-block;font-size:12px;font-weight:700;border:1px solid var(--line);border-radius:999px;padding:2px 9px;margin-left:6px;opacity:.9;vertical-align:middle}
.lp .big{display:grid;align-items:start;gap:14px;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));margin-top:14px}
.lp .big .card{margin:0;padding:0;overflow:hidden}.lp .big img{display:block;width:100%;aspect-ratio:16/10;object-fit:cover}
.lp .big .t{padding:14px 16px}.lp .big .t h3{margin:0 0 6px}
.lp .acts{display:grid;gap:12px;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));margin-top:14px}
.lp .acts .card{margin:0;text-align:center}.lp .acts .card .btn{margin-top:10px}
.lp .split{display:grid;gap:16px;grid-template-columns:minmax(0,3fr) minmax(0,2fr);align-items:start}
@media(max-width:760px){.lp .split{grid-template-columns:1fr}}
.lp .optbar{font-size:13px;padding:8px 14px;background:#111;color:#cfd3d8;text-align:center;line-height:1.9}
.lp .optbar a{color:#fff;margin:0 6px;text-decoration:underline;text-underline-offset:3px}.lp .optbar b{color:#d98a9d}
</style>"""

MSG, FB, IG = g.MSG, g.FB, g.IG
form = """<div class="card"><form id="cf" novalidate>
<label for="cname">Name</label><input type="text" id="cname" autocomplete="name">
<label for="cphone">Mobile (optional)</label><input type="tel" id="cphone" autocomplete="tel" inputmode="tel" placeholder="04XX XXX XXX">
<label for="cemail">Email</label><input type="email" id="cemail" autocomplete="email">
<label for="cmsgtxt">Message</label><textarea id="cmsgtxt" rows="5" maxlength="2000" placeholder="e.g. Do you deliver to Terrigal next weekend?"></textarea>
<p style="margin-top:16px"><button class="btn" type="submit" id="csend">Send enquiry</button></p>
<div id="cmsg" role="status"></div>
</form></div>"""

# ---------------- ABOUT ----------------
about2 = f"""<div class="hero"><div>
<h1>Local. Straightforward. Ready when you are.</h1>
<p class="muted">Exotic Earthworks is a Londonderry-based excavator hire business servicing Sydney and the Central Coast. Hire the machine and do it yourself, or have our experienced operator do the job for you.</p>
{g.BOOK}
</div></div>
<section>
<h2>What you can expect</h2>
<div class="pillars">
<div class="card"><div class="n">1</div><h3 style="margin:8px 0 6px">Simple booking</h3><p class="muted" style="margin:0">Pick your dates, fill in the form and pay the deposit online. No phone tag.</p></div>
<div class="card"><div class="n">2</div><h3 style="margin:8px 0 6px">Clear pricing</h3><p class="muted" style="margin:0">Dry hire from $100 per day. Drop off is $50 within Sydney metro or $75 outside it. Wet hire quotes are free.</p></div>
<div class="card"><div class="n">3</div><h3 style="margin:8px 0 6px">Delivered to you</h3><p class="muted" style="margin:0">We bring the 1.8 tonne excavator on a trailer and collect it when you are done.</p></div>
</div>
</section>
<section>
<h2>Built for tight spots</h2>
<p>Our UHI UME18 is 990 mm wide with the tracks retracted, so it fits through most side gates and narrow access points. Eight attachments are available, from digging buckets to a thumb grab and ripper.</p>
</section>
<section>
<h2>Where we work</h2>
<p class="muted">Sydney and the Central Coast. Not sure we cover your suburb? <a href="/contact/">Ask us</a>.</p>
</section>"""

about3 = f"""<div class="hero"><div>
<h1>About Exotic Earthworks</h1>
<p class="muted">Excavator hire and earthworks for homeowners, landscapers and builders across Sydney and the Central Coast.</p>
</div></div>
<section>
<h2>Who we help</h2>
<ul class="tick"><li><b>Homeowners</b><br><span class="muted">Pool and spa digs, drainage, levelling, stump removal.</span></li>
<li><b>Landscapers</b><br><span class="muted">Garden beds, turf removal, soil and rubble moving.</span></li>
<li><b>Builders &amp; tradies</b><br><span class="muted">Footings, slab prep, trenching and site clean-ups.</span></li>
<li><b>Plumbers &amp; fencers</b><br><span class="muted">Pipe trenches, post holes and fence lines.</span></li></ul>
</section>
<section>
<h2>How it works</h2>
<ol class="steps">
<li><b>Select your hire dates</b></li>
<li><b>Complete the details on the form</b></li>
<li><b>Pay the deposit now to lock in your dates</b></li>
<li><b>Pay the remaining amount 24 hours before delivery or pick up</b></li>
</ol>
<p class="muted" style="margin-top:12px">Cancellations are free with 48 hours&rsquo; notice. Wet weather? We&rsquo;ll happily reschedule.</p>
<div class="cta"><a class="btn" href="/#choose">Check dates &amp; book</a></div>
</section>
<section>
<h2>Where we work</h2>
<p class="muted">Based in Londonderry, servicing Sydney and the Central Coast. Drop off is $50 within Sydney metro and $75 outside it.</p>
</section>"""

# ---------------- SERVICES ----------------
def li(items): return "<ul>" + "".join(f"<li>{e(x)}</li>" for x in items) + "</ul>"
services2 = f"""<div class="hero"><div>
<h1>Our services</h1>
<p class="muted">Everything we do with the excavator, grouped by the kind of job. Hire the machine yourself (dry hire) or have our operator do it (wet hire).</p>
{g.BOOK}
</div></div>
<section>
<h2>Wet hire: with an operator</h2>
<div class="grp">
<div class="card"><h3>Digging &amp; excavation</h3>{li(["Pool &amp; spa digs".replace("&amp;","&"),"Trenching & drainage","Post holes & footings"])}</div>
<div class="card"><h3>Site prep &amp; building</h3>{li(["Levelling & site prep","Retaining wall & slab prep","Soil, rubble & spoil moving"])}</div>
<div class="card"><h3>Landscaping &amp; clearing</h3>{li(["Garden beds & landscaping","Tree stump & hedge removal"])}</div>
<div class="card"><h3>Pipes &amp; services</h3>{li(["Plumbing support","Water, sewer and stormwater lines"])}</div>
</div>
<p class="muted" style="margin-top:14px">Priced per job. Quotes are free.</p>
<div class="cta"><a class="btn" href="/#choose">Request a free quote</a></div>
</section>
<section>
<h2>Dry hire: you operate</h2>
<p class="muted">1.8 tonne mini excavator with trailer from <b>$100 per day</b> (2 day minimum) plus a $250 deposit that comes off your total. Drop off is $50 within Sydney metro or $75 outside it. Eight attachments available.</p>
<div class="cta"><a class="btn" href="/#choose">Check dates &amp; book</a></div>
</section>"""

BIG = [("Pool & spa digs", "Small plunge pools, spas and tight-access excavation.", "svc-pool-spa-digs.jpg"),
       ("Retaining wall & slab prep", "Dig-outs and base preparation.", "svc-retaining-wall-slab-prep.jpg"),
       ("Levelling & site prep", "Shape yards and prepare for slabs, sheds and paving.", "svc-levelling-site-prep.jpg"),
       ("Tree stump & hedge removal", "Dig out and clear tree stumps, hedges and roots.", "svc-tree-stump-hedge-removal.jpg"),
       ("Post holes & footings", "Fences, decks, pergolas and posts.", "svc-post-holes-footings.jpg"),
       ("Plumbing support", "Digging for pipe, water and sewer lines.", "svc-plumbing-support.jpg"),
       ("Soil, rubble & spoil moving", "Shift and load material around your site.", "svc-soil-rubble-spoil-moving.jpg")]
bigcards = "".join(f'<div class="card"><img src="/img/{im}" alt="{e(t)}" width="800" height="500"><div class="t"><h3>{e(t)}<span class="tag">Wet hire</span></h3><span class="muted">{e(d)}</span></div></div>' for t, d, im in BIG)
services3 = f"""<div class="hero"><div>
<h1>What we can do for you</h1>
<p class="muted">Real jobs, done with a 1.8 tonne mini excavator. Choose a service or tell us about your own job.</p>
{g.BOOK}
</div></div>
<section>
<div class="big">{bigcards}</div>
<div class="two">
<div class="card"><h3 style="margin:0 0 6px">Trenching &amp; drainage<span class="tag">Wet hire</span></h3><span class="muted">Stormwater, ag drains, pipe and cable trenches.</span></div>
<div class="card"><h3 style="margin:0 0 6px">Garden beds &amp; landscaping<span class="tag">Wet hire</span></h3><span class="muted">Shaping, turf removal and moving soil.</span></div>
</div>
</section>
<section>
<h2>Prefer to do it yourself?</h2>
<p class="muted">Dry hire the excavator and trailer from <b>$100 per day</b>. Eight attachments available and delivery to your door.</p>
<div class="cta"><a class="btn" href="/#choose">Check dates &amp; book</a><a class="btn alt" href="/contact/">Ask a question</a></div>
</section>"""

# ---------------- CONTACT ----------------
contact2 = f"""<div class="hero"><div>
<h1>Get in touch</h1>
<p class="muted">Choose the quickest way to reach us.</p>
</div></div>
<section>
<div class="acts">
<div class="card"><h3 style="margin:0">Message us</h3><p class="muted" style="margin:6px 0 0">Facebook Messenger is the quickest way.</p><a class="btn" href="{MSG}" target="_blank" rel="noopener">Open Messenger</a></div>
<div class="card"><h3 style="margin:0">Book online</h3><p class="muted" style="margin:6px 0 0">Pick dates and pay your deposit.</p><a class="btn" href="/#choose">Check dates &amp; book</a></div>
<div class="card"><h3 style="margin:0">Wet hire quote</h3><p class="muted" style="margin:6px 0 0">Tell us about the job. Quotes are free.</p><a class="btn" href="/#choose">Request a quote</a></div>
</div>
</section>
<section>
<h2>Or send us an enquiry</h2>
{form}
<p class="muted" style="margin-top:16px">Follow us: <a href="{FB}" target="_blank" rel="noopener">Facebook</a> &middot; <a href="{IG}" target="_blank" rel="noopener">Instagram</a></p>
</section>"""

contact3 = f"""<div class="hero"><div>
<h1>Contact us</h1>
<p class="muted">Ask about availability, delivery to your suburb, or a quote.</p>
</div></div>
<section>
<div class="split">
<div><h2 style="margin-top:0">Send an enquiry</h2>{form}</div>
<div>
<h2 style="margin-top:0">What happens next</h2>
<ol class="steps"><li>We read your message</li><li>We get back to you as soon as we can</li><li>You book your dates and pay the deposit</li></ol>
<div class="card" style="margin-top:14px"><b>Prefer Messenger?</b><p class="muted" style="margin:6px 0 10px">Message us directly.</p><a class="btn" href="{MSG}" target="_blank" rel="noopener">Open Messenger</a></div>
</div>
</div>
</section>
<section>
<h2>Quick answers</h2>
<div class="card"><b>How much is dry hire?</b><p class="muted" style="margin:6px 0 0">From $100 per day (2 day minimum) plus a $250 deposit that comes off your total hire cost.</p></div>
<div class="card" style="margin-top:10px"><b>Do you deliver?</b><p class="muted" style="margin:6px 0 0">Yes, across Sydney and the Central Coast. Drop off is $50 within Sydney metro and $75 outside it.</p></div>
<div class="card" style="margin-top:10px"><b>What if I need to cancel?</b><p class="muted" style="margin:6px 0 0">Cancellations are free with 48 hours&rsquo; notice. Wet weather? We&rsquo;ll happily reschedule.</p></div>
</section>"""

PAGES = {
    "about": [("about.html", g.about, ""), ("about-2.html", about2, ""), ("about-3.html", about3, "")],
    "services": [("services.html", g.services, ""), ("services-2.html", services2, ""), ("services-3.html", services3, "")],
    "contact": [("contact.html", g.contact, g.cscript), ("contact-2.html", contact2, g.cscript), ("contact-3.html", contact3, g.cscript)],
}
TITLES = {"about": ("About Us | Exotic Earthworks", "About Exotic Earthworks, mini excavator hire across Sydney and the Central Coast."),
          "services": ("Our Services | Exotic Earthworks", "Excavator hire services across Sydney and the Central Coast."),
          "contact": ("Contact Us | Exotic Earthworks", "Contact Exotic Earthworks for excavator hire and quotes.")}


def bar(cur):
    parts = []
    for k, label in (("about", "About"), ("services", "Services"), ("contact", "Contact")):
        links = []
        for i, (f, _, _) in enumerate(PAGES[k], 1):
            links.append(f"<b>{i}</b>" if f == cur else f'<a href="{f}">{i}</a>')
        parts.append(f"{label} options: " + " ".join(links))
    return '<div class="optbar">' + " &nbsp;|&nbsp; ".join(parts) + "</div>"


def conv(s):
    s = re.sub(r"<!-- Cloudflare Web Analytics -->.*?</script>", "", s, flags=re.S)
    for k, v in {"about": "about.html", "services": "services.html", "contact": "contact.html"}.items():
        s = s.replace(f'href="/{k}/"', f'href="{v}"')
    s = s.replace('href="/#choose"', 'href="index.html#choose"').replace('href="/"', 'href="index.html"')
    return s.replace('"/img/', '"img/').replace('src="/favicon', 'src="favicon').replace('href="/favicon', 'href="favicon')


for k, items in PAGES.items():
    t, d = TITLES[k]
    for f, body, sc in items:
        page = g.shell(k, t, d, body, sc)
        page = page.replace("</head>", EXTRA2 + "\n</head>", 1)
        page = page.replace("<body class=\"lp\">", "<body class=\"lp\">\n" + bar(f), 1)
        open(f"{D}/{f}", "w", encoding="utf-8").write(conv(page))
        print("wrote", f)
