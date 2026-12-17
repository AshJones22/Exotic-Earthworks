#!/usr/bin/env python3
"""Photo-led About us, Our services and Contact us pages (design v3).
Writes public/{about,services,contact}/index.html and sitemap.xml, and the side-panel copies in /home/claude/preview.
  python3 tools/gen_pages_v3.py"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gen_pages as g  # also (re)writes the plain v1 pages, which are overwritten below
e = g.e
ROOT = g.ROOT
PREVIEW = "/home/claude/preview"

CSS = """<style>
.pg{--wmax:1080px}
.pg .in{max-width:var(--wmax);margin:0 auto;padding:0 20px}
.pg .band{padding:64px 0}.pg .band.alt{background:rgba(255,255,255,.03);border-top:1px solid var(--line);border-bottom:1px solid var(--line)}
.pg h1{font-size:clamp(32px,5vw,50px);line-height:1.08;margin:6px 0 14px;font-weight:800;letter-spacing:-.01em}
.pg h2{font-size:clamp(26px,3.4vw,34px);line-height:1.15;margin:0 0 12px;font-weight:800;letter-spacing:-.005em}
.pg h3{margin:0 0 6px;font-size:19px}
.pg .eyebrow{font-size:12px;font-weight:700;letter-spacing:.28em;text-transform:uppercase;color:var(--accent-light)}
.pg .lead{font-size:18px;color:var(--muted);max-width:560px;margin:0 0 22px}
.pg p{margin:0 0 14px}
.pg .ph{padding:56px 0 48px;background:radial-gradient(900px 300px at 15% 0,rgba(128,0,32,.28),transparent 70%)}
.pg .ph.sm{padding:44px 0 28px}
.pg .hgrid{display:grid;grid-template-columns:minmax(0,1.05fr) minmax(0,.95fr);gap:44px;align-items:center}
.pg .btns{display:flex;gap:12px;flex-wrap:wrap}
.pg .btns .btn{min-width:170px;text-align:center;padding:14px 22px;border-radius:10px;border:2px solid #800020}
.pg .btns .btn.ghost{background:transparent;color:var(--text);border-color:rgba(255,255,255,.28)}
.pg .btn{transition:transform .15s ease,box-shadow .15s ease,filter .15s ease;box-shadow:0 4px 12px rgba(0,0,0,.18)}
.pg .btn:hover{transform:translateY(-3px);box-shadow:0 8px 18px rgba(0,0,0,.25);filter:brightness(1.08)}
.pg .frame{position:relative;border-radius:16px;overflow:hidden;border:1px solid var(--line);box-shadow:0 18px 40px rgba(0,0,0,.35);background:var(--card)}
.pg .frame img{display:block;width:100%;height:auto}
.pg .frame.cover img{aspect-ratio:4/3;object-fit:cover}
.pg .frame .cap{position:absolute;left:14px;bottom:14px;background:rgba(15,16,18,.78);backdrop-filter:blur(4px);color:#fff;font-size:13px;font-weight:600;padding:7px 12px;border-radius:999px}
.pg .trio{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px}.pg .trio .frame img{aspect-ratio:4/5;object-fit:cover;width:100%}
@media(max-width:520px){.pg .trio{gap:8px}.pg .trio .frame{border-radius:10px}}
.pg .stats{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));border:1px solid var(--line);border-radius:14px;background:var(--card);overflow:hidden}
.pg .stats div{padding:22px 16px;text-align:center;border-left:1px solid var(--line)}.pg .stats div:first-child{border-left:0}
.pg .stats b{display:block;font-size:30px;line-height:1.1;font-weight:800}.pg .stats span{font-size:13px;color:var(--muted)}
.pg .split{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:56px;align-items:center}
.pg .split.rev .frame{order:2}
.pg .feat{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:18px;margin-top:28px}
.pg .feat .card{margin:0;padding:24px;border-radius:14px}
.pg .thumb{width:170px;height:170px;border-radius:14px;object-fit:cover;display:block;margin-bottom:14px;border:1px solid var(--line)}
.pg .feat{align-items:stretch}
.pg .feat a.card.lk{display:block;color:var(--text);text-decoration:none;cursor:pointer}
.pg .feat a.card.lk h3{color:var(--text)}
.pg .feat .card{transition:transform .35s cubic-bezier(.2,.7,.2,1),box-shadow .35s ease,border-color .35s ease}
.pg .feat .card:hover{transform:translateY(-4px);box-shadow:0 16px 36px rgba(0,0,0,.45);border-color:rgba(176,48,79,.55)}
.pg .thumb{transition:width .35s cubic-bezier(.2,.7,.2,1),height .35s cubic-bezier(.2,.7,.2,1)}
.pg .feat .card:hover .thumb{width:100%;height:190px}
.pg .ico{width:46px;height:46px;border-radius:12px;background:rgba(176,48,79,.16);display:grid;place-items:center;margin-bottom:14px}
.pg .ico svg{width:24px;height:24px;stroke:var(--accent-light);fill:none;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}
.pg ul.ticks{list-style:none;padding:0;margin:14px 0 22px;display:grid;gap:9px}
.pg ul.ticks li{position:relative;padding-left:28px}
.pg ul.ticks li::before{content:"";position:absolute;left:0;top:.35em;width:16px;height:16px;border-radius:50%;background:var(--accent)}
.pg ul.ticks li::after{content:"";position:absolute;left:5px;top:.62em;width:5px;height:8px;border:solid #fff;border-width:0 2px 2px 0;transform:rotate(45deg) translate(-1px,-1px)}
.pg .chips{display:flex;flex-wrap:wrap;gap:8px;margin:14px 0 4px}
.pg .chips span{border:1px solid var(--line);background:var(--card);border-radius:999px;padding:7px 14px;font-size:14px}
.pg .sgrid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px;margin-top:26px}
.pg .sc{position:relative;display:block;border-radius:14px;overflow:hidden;aspect-ratio:4/3;background:#000;border:1px solid var(--line)}
.pg .sc img{width:100%;height:100%;object-fit:cover;display:block;transition:transform .5s ease}
.pg .sc:hover img{transform:scale(1.06)}
.pg .sc::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,0) 38%,rgba(10,11,13,.92) 100%)}
.pg .sc .t{position:absolute;left:0;right:0;bottom:0;padding:16px 16px 14px;z-index:1;color:#fff}
.pg .sc .t b{display:block;font-size:18px;line-height:1.2}.pg .sc .t span{font-size:13.5px;opacity:.88;display:block;margin-top:3px}
.pg .sc .tg{position:absolute;top:12px;left:12px;z-index:1;background:#800020;color:#fff;font-size:11px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;padding:4px 10px;border-radius:999px}
.pg .steps4{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:18px;margin-top:26px;counter-reset:s}
.pg .steps4 div{counter-increment:s;background:var(--card);border:1px solid var(--line);border-radius:14px;padding:22px 18px}
.pg .steps4 div::before{content:counter(s);display:grid;place-items:center;width:34px;height:34px;border-radius:50%;background:#800020;color:#fff;font-weight:800;margin-bottom:12px}
.pg .cta{margin:0;padding:64px 0;text-align:center;background:linear-gradient(135deg,#800020,#4f0014);color:#fff;display:block}
.pg .cta h2{color:#fff}.pg .cta p{color:rgba(255,255,255,.85);max-width:560px;margin:0 auto 22px}
.pg .cta .btn{display:inline-flex;flex-direction:row;flex:none;min-height:0;align-items:center;justify-content:center;gap:10px;width:auto;background:transparent;color:#fff;border:2px solid #fff;padding:15px 32px;border-radius:999px;font-weight:800;font-size:17px;box-shadow:none}
.pg .cta .btn:hover{background:#fff;color:#800020;box-shadow:0 16px 34px rgba(0,0,0,.36)}
.pg .cta .btn i{font-style:normal;transition:transform .2s ease}.pg .cta .btn:hover i{transform:translateX(6px)}
.pg .cgrid{display:grid;grid-template-columns:minmax(0,1.15fr) minmax(0,.85fr);gap:32px;align-items:start}
.pg .cgrid .card{margin:0;border-radius:14px}
.pg .infocard{padding:20px;margin-bottom:14px!important;display:flex;gap:14px;align-items:flex-start}
.pg .infocard .ico{margin:0;flex:none}
.pg .infocard b{display:block}.pg .infocard .btn{margin-top:10px;display:inline-block}
.pg details{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:16px 18px;margin-top:12px}
.pg summary{cursor:pointer;font-weight:700;font-size:17px}.pg details p{margin:10px 0 0;color:var(--muted)}
.pg form label{display:block;margin-top:14px;font-weight:600;font-size:14px}.pg form input,.pg form textarea{width:100%}
.pg #cmsg{margin-top:12px}
.pg a:not(.btn):not(.sc){color:var(--accent-light);text-underline-offset:3px}
@media(max-width:860px){.pg .hgrid,.pg .split,.pg .cgrid{grid-template-columns:1fr;gap:28px}.pg .split.rev .frame{order:0}.pg .feat{grid-template-columns:repeat(2,minmax(0,1fr))}.pg .sgrid{grid-template-columns:repeat(2,minmax(0,1fr))}.pg .steps4{grid-template-columns:repeat(2,minmax(0,1fr))}.pg .stats{grid-template-columns:repeat(2,minmax(0,1fr))}.pg .stats div:nth-child(3){border-left:0}.pg .stats div:nth-child(n+3){border-top:1px solid var(--line)}.pg .band{padding:48px 0}.pg .ph{padding:36px 0 32px}}
@media(max-width:520px){.pg .feat{grid-template-columns:1fr}.pg .sgrid{gap:12px}.pg .sc .t b{font-size:15px}.pg .sc .t span{display:none}.pg .btns .btn{flex:1 1 100%}.pg .steps4{grid-template-columns:1fr}}
</style>"""

IC = {
 "cal": '<svg viewBox="0 0 24 24"><rect x="3.5" y="5" width="17" height="15" rx="2.5"/><path d="M3.5 10h17M8 3v4M16 3v4"/></svg>',
 "tag": '<svg viewBox="0 0 24 24"><path d="M3.5 12.5V4.5h8l9 9-8 8z"/><circle cx="8" cy="9" r="1.2"/></svg>',
 "truck": '<svg viewBox="0 0 24 24"><path d="M2.5 6.5h11v9h-11zM13.5 9.5h4l3 3v3h-7"/><circle cx="7" cy="17.5" r="1.8"/><circle cx="17" cy="17.5" r="1.8"/></svg>',
 "msg": '<svg viewBox="0 0 24 24"><path d="M4 5.5h16v10.5H9.5L5 20v-4H4z"/></svg>',
 "pin": '<svg viewBox="0 0 24 24"><path d="M12 21s6.5-5.7 6.5-11a6.5 6.5 0 1 0-13 0C5.5 15.3 12 21 12 21z"/><circle cx="12" cy="10" r="2.3"/></svg>',
 "phone": '<svg viewBox="0 0 24 24"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2z"/></svg>',
 "share": '<svg viewBox="0 0 24 24"><circle cx="6" cy="12" r="2.3"/><circle cx="18" cy="6" r="2.3"/><circle cx="18" cy="18" r="2.3"/><path d="M8 11l8-4M8 13l8 4"/></svg>',
}
def ico(k): return f'<div class="ico">{IC[k]}</div>'
BTNS = ''
def cta(h, p, label="Check dates &amp; book", href="/excavator-hire/#choose"):
    return f'<section class="cta"><div class="in"><h2>{h}</h2><p>{p}</p><a class="btn" href="{href}">{label} <i>&rarr;</i></a></div></section>'
def frame(img, alt, cap="", cover=False, w=700, h=525):
    c = f'<div class="cap">{e(cap)}</div>' if cap else ""
    return f'<div class="frame{" cover" if cover else ""}"><img src="/img/{img}" alt="{e(alt)}" width="{w}" height="{h}">{c}</div>'

# ---------------- ABOUT ----------------
about = f"""<section class="ph"><div class="in">
<div class="eyebrow">About us</div>
<h1>Exotic Earthworks</h1>
<p class="lead" style="margin-bottom:0;max-width:880px">Bringing a landscape to life through Dream, Design and Vision is our passion. Over 10 years of experience in construction, landscaping and plumbing. Please take a look at our services and feel free to get in contact with our team for a friendly quote.</p>
</div></section>

<section style="padding:0 0 56px"><div class="in"><div class="trio">
<div class="frame"><img src="/img/about-1.jpg" alt="Stone slab garden path with gravel and lawn" width="640" height="800"></div>
<div class="frame"><img src="/img/about-2.jpg" alt="Landscaped garden beds with paved edging and lawn" width="640" height="800"></div>
<div class="frame"><img src="/img/about-3.jpg" alt="Curved stone retaining wall with garden beds" width="640" height="800"></div>
</div></div></section>

<section class="band alt"><div class="in">
<div class="eyebrow">What we do</div><h2>Exotic Earthworks Services</h2>
<p style="max-width:760px">We offer a range of earthwork services, from landscaping to plumbing and construction services.</p>
</div></section>

<section class="band"><div class="in">
<div class="eyebrow">Our experience</div><h2>View all our services</h2>
<div class="feat">
<a class="card lk" href="/contact/"><img class="thumb" src="/img/svc-retaining-wall-slab-prep.jpg" alt="Retaining wall and slab preparation" width="64" height="64"><h3>Construction</h3><p class="muted" style="margin:0">Site prep, digging and groundwork for builds and renovations.</p></a>
<a class="card lk" href="/contact/"><img class="thumb" src="/img/photo-14.jpg" alt="Garden beds and landscaping" width="64" height="64"><h3>Landscaping</h3><p class="muted" style="margin:0">Levelling, garden beds, retaining walls and clean-ups.</p></a>
<a class="card lk" href="/contact/"><img class="thumb" src="/img/photo-01.jpg" alt="Trenching and drainage" width="64" height="64"><h3>Plumbing</h3><p class="muted" style="margin:0">Trenching and digging support for pipe, water and sewer lines.</p></a>
<a class="card lk" href="/excavator-hire/"><img class="thumb" src="/img/photo-10.jpg" alt="1.8 tonne mini excavator" width="64" height="64"><h3>1.8T Excavator hire</h3><p class="muted" style="margin:0">Dry hire from $100 per day, or wet hire with an experienced operator. Delivered to your site.</p></a>
</div></div></section>

{cta("Ready to book?", "Check your dates and lock them in with a deposit. Questions first? We&rsquo;re happy to help.")}"""

_m = re.search(r'<section class="band"><div class="in">\n<div class="eyebrow">Our experience</div>.*?</section>', about, re.S)
assert _m, "experience section not found"
EXP = _m.group(0)

# ---------------- SERVICES ----------------
SC = [("Trenching & drainage", "Stormwater, ag drains, pipe and cable trenches.", "photo-01.jpg"),
      ("Pool & spa digs", "Small plunge pools, spas and tight-access excavation.", "svc-pool-spa-digs.jpg"),
      ("Tree stump & hedge removal", "Dig out and clear tree stumps, hedges and roots.", "svc-tree-stump-hedge-removal.jpg"),
      ("Levelling & site prep", "Shape yards and prepare for slabs, sheds and paving.", "svc-levelling-site-prep.jpg"),
      ("Post holes & footings", "Fences, decks, pergolas and posts.", "svc-post-holes-footings.jpg"),
      ("Garden beds & landscaping", "Shaping, turf removal and moving soil.", "photo-12.jpg"),
      ("Retaining wall & slab prep", "Dig-outs and base preparation.", "svc-retaining-wall-slab-prep.jpg"),
      ("Soil, rubble & spoil moving", "Shift and load material around your site.", "svc-soil-rubble-spoil-moving.jpg"),
      ("Plumbing support", "Digging for pipe, water and sewer lines.", "svc-plumbing-support.jpg")]
scards = "".join(f'<div class="sc"><span class="tg">Wet hire</span><img src="/img/{im}" alt="{e(t)}" width="700" height="525"><div class="t"><b>{e(t)}</b><span>{e(d)}</span></div></div>' for t, d, im in SC)
ATT = ["200 mm digging bucket", "400 mm digging bucket", "600 mm digging bucket", "1000 mm mud bucket", "Thumb grab", "Ripper", "Rake", "Quick hitch"]
services = f"""<section class="ph"><div class="in hgrid">
<div><div class="eyebrow">Our services</div>
<h1>Earthworks Services &amp; Excavator Hire</h1>
<p class="lead">Have our experienced operator do the job with wet hire, or hire the machine yourself with dry hire. Wet hire is quoted per job and quotes are free.</p>
{BTNS}</div>
{frame("photo-14.jpg","Excavator digging a trench along a lawn","",cover=True,w=627,h=350)}
</div></section>

{EXP}

<section class="band alt"><div class="in">
<div class="eyebrow">Wet hire</div><h2>Jobs we do with an operator</h2>
<p class="muted" style="max-width:640px">Tell us about your job and we&rsquo;ll send a free quote. Not on the list? Ask us, we&rsquo;ll let you know if we can help.</p>
<div class="sgrid">{scards}</div>
<div class="btns" style="margin-top:26px"><a class="btn" href="/excavator-hire/#choose">Request a free quote</a></div>
</div></section>

<section class="band"><div class="in split">
{frame("photo-09.jpg","1.8 tonne mini excavator available for dry hire","Dry hire &middot; you operate".replace("&middot;","·"),w=700,h=875)}
<div><div class="eyebrow">Dry hire</div><h2>Hire the machine, do it yourself</h2>
<p>A 1.8 tonne mini excavator with trailer, delivered to your site. From <b>$100 per day</b>.</p>
<ul class="ticks"><li>2 day minimum hire</li><li>$250 deposit comes off your total hire cost</li><li>Drop off $50 within Sydney metro, $75 outside</li><li>Pay the remaining amount 24 hours before delivery or pick up</li></ul>
<div class="eyebrow" style="margin-top:6px">Eight attachments available</div>
<div class="chips">{"".join(f"<span>{e(a)}</span>" for a in ATT)}</div>
<div class="btns" style="margin-top:22px"><a class="btn" href="/excavator-hire/#choose">Check dates &amp; book</a></div></div>
</div></section>

<section class="band alt"><div class="in">
<div class="eyebrow">Booking</div><h2>How booking &amp; payments work</h2>
<div class="steps4">
<div><b>Select your hire dates</b></div>
<div><b>Complete details on form</b></div>
<div><b>Pay the deposit now to lock in your dates</b></div>
<div><b>Pay remaining amount 24 hours before delivery or pick up</b></div>
</div>
<p class="muted" style="margin-top:18px">Cancellations are free with 48 hours&rsquo; notice. Wet weather? We&rsquo;ll happily reschedule.</p>
</div></section>
{cta("Let&rsquo;s get your job started", "Book dry hire online or ask for a free wet hire quote.")}"""

# ---------------- CONTACT ----------------
FAQ = [("How much is dry hire?", "From $100 per day (2 day minimum)"),
       ("Do you deliver?", "Yes, across Sydney and the Central Coast. Drop off is $50 within Sydney metro (postcodes 2000 to 2234) and $75 outside (Central Coast and Surroundings)."),
       ("Can I hire an operator?", "Yes. Wet hire means we bring the machine and an experienced operator. Tell us about the job and we&rsquo;ll send a free quote."),
       ("What if I need to cancel?", "Cancellations are free with 48 hours&rsquo; notice. Wet weather? We&rsquo;ll happily reschedule.")]
form = """<div class="card" style="padding:26px"><h3 style="font-size:22px;margin-bottom:2px">Send an enquiry</h3><p class="muted" style="margin:0">We&rsquo;ll get back to you as soon as we can.</p><form id="cf" novalidate>
<label for="cname">Name</label><input type="text" id="cname" autocomplete="name">
<label for="cphone">Mobile (optional)</label><input type="tel" id="cphone" autocomplete="tel" inputmode="tel" placeholder="04XX XXX XXX">
<label for="cemail">Email</label><input type="email" id="cemail" autocomplete="email">
<label for="cmsgtxt">Message</label><textarea id="cmsgtxt" rows="8" maxlength="2000" placeholder="e.g.&#10;How much would it cost to dig a pool 4m x 6m x 2m?&#10;How much will it cost to build garden beds?&#10;Can you do excavator delivery to Terrigal next weekend?"></textarea>
<p style="margin:18px 0 0"><button class="btn" type="submit" id="csend" style="border-radius:10px;padding:14px 26px">Send enquiry</button></p>
<div id="cmsg" role="status"></div>
</form></div>"""
contact = f"""<section class="ph sm"><div class="in">
<div class="eyebrow">Contact us</div>
<h1>Let&rsquo;s talk about your job</h1>
<p class="lead" style="margin-bottom:0">Ask about availability, delivery to your suburb, or a wet hire quote.</p>
</div></section>

<section class="band" style="padding-top:28px"><div class="in cgrid">
<div>{form}
<div class="card infocard" style="margin-top:18px">{ico("phone")}<div style="flex:1;min-width:0"><b>Call or text us</b><span class="muted">The quickest way to reach us.</span><span id="cnum" style="display:none;font-size:22px;font-weight:800;margin-top:6px;white-space:nowrap"></span><span class="btns" style="margin-top:12px;gap:10px;flex-wrap:nowrap"><a class="btn" style="min-width:0;flex:1 1 0;padding:12px 8px;min-height:50px;white-space:nowrap" id="ccall" href="#" rel="nofollow">Call us now</a><a class="btn ghost" style="min-width:0;flex:1 1 0;padding:12px 8px;min-height:50px;white-space:nowrap" id="ctext" href="#" rel="nofollow">Text us now</a></span></div></div></div>
<div>
<div class="card infocard">{ico("share")}<div><b>Follow us</b><span class="muted"><a href="{g.FB}" target="_blank" rel="noopener">Facebook</a> &middot; <a href="{g.IG}" target="_blank" rel="noopener">Instagram</a></span></div></div>
<div class="card infocard">{ico("pin")}<div><b>Service area</b><span class="muted">Sydney &amp; Central Coast (Surrounding Suburbs)</span></div></div>
{frame("photo-10.jpg","Exotic Earthworks mini excavator","Ready for your next job")}
</div>
</div></section>

<section class="band alt"><div class="in" style="max-width:820px">
<div class="eyebrow">Quick answers</div><h2>Before you ask</h2>
{"".join(f"<details><summary>{e(q)}</summary><p>{a}</p></details>" for q, a in FAQ)}
</div></section>
{cta("Ready to book?", "Pick your dates and pay your deposit online.")}"""

# Only the About page is live, as the home page. (Services and Contact are kept above for later.)
booking = open(f"{ROOT}/public/excavator-hire/index.html", encoding="utf-8").read()
ld = re.search(r'<script type="application/ld\+json">.*?</script>', booking, re.S).group(0)
# Square returns paying customers to the home page with ?paid=1; send them on to the booking page so the banner shows.
paid = '<script>if(/[?&]paid=1\\b/.test(location.search))location.replace("/excavator-hire/"+location.search+location.hash)</script>'
TITLE = "Exotic Earthworks | Family Owned Excavator Hire &amp; Earthworks, Sydney &amp; Central Coast".replace("&amp;", "&")
DESC = "Exotic Earthworks is a family owned business with over 10 years of experience in construction, landscaping and plumbing across Sydney and the Central Coast. Mini excavator hire from $100/day."
ALIGN = "<script>(function(){var p=document.querySelector('.ph .lead'),n=document.querySelector('.lg3 i:last-child');function f(){if(!p||!n)return;if(innerWidth<=860){p.style.maxWidth='';return}var w=n.getBoundingClientRect().right-p.getBoundingClientRect().left;if(w>300)p.style.maxWidth=w+'px'}f();addEventListener('resize',f);addEventListener('load',f);if(document.fonts&&document.fonts.ready)document.fonts.ready.then(f)})()</script>"
page = g.shell("", TITLE, DESC, about, ALIGN, ld + "\n" + paid)
page = page.replace("</head>", CSS + "\n</head>", 1)
page = page.replace('<main class="wrap">', '<main class="pg">', 1)
open(f"{ROOT}/public/index.html", "w", encoding="utf-8").write(page)
print("wrote home (About)")
sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(
    f"  <url>\n    <loc>{u}</loc>\n    <lastmod>2026-12-17</lastmod>\n  </url>\n" for u in [g.SITE + "/", g.SITE + "/excavator-hire/", g.SITE + "/services/", g.SITE + "/contact/"]) + "</urlset>\n"
open(f"{ROOT}/public/sitemap.xml", "w", encoding="utf-8").write(sm)


# ---- Preview only: Services and Contact pages (not published to public/ yet) ----
REVEAL = r'''<script>(function(){var P=atob("MDQ1OTA2OTk4Ng=="),n=document.getElementById("cnum");function show(){n.textContent=P.replace(/(\d{4})(\d{3})(\d{3})/,"$1 $2 $3");n.style.display="block"}document.getElementById("ccall").addEventListener("click",function(e){e.preventDefault();show();location.href="tel:"+P});document.getElementById("ctext").addEventListener("click",function(e){e.preventDefault();show();location.href="sms:"+P})})()</script>'''


CONTACT_DESC = "Contact Exotic Earthworks for mini excavator hire and quotes across Sydney and the Central Coast. Call, text or send an enquiry."
_c = g.shell("contact", "Contact Us | Exotic Earthworks", CONTACT_DESC, contact, g.cscript + REVEAL)
_c = _c.replace("</head>", CSS + "\n</head>", 1).replace('<main class="wrap">', '<main class="pg">', 1)
os.makedirs(f"{ROOT}/public/contact", exist_ok=True)
open(f"{ROOT}/public/contact/index.html", "w", encoding="utf-8").write(_c)
print("wrote contact")


SERVICES_DESC = "Earthworks services and mini excavator hire across Sydney and the Central Coast: construction, landscaping, plumbing, dry hire and wet hire with an operator."
_s = g.shell("services", "Earthworks Services & Excavator Hire | Exotic Earthworks", SERVICES_DESC, services, "")
_s = _s.replace("</head>", CSS + "\n</head>", 1).replace('<main class="wrap">', '<main class="pg">', 1)
os.makedirs(f"{ROOT}/public/services", exist_ok=True)
open(f"{ROOT}/public/services/index.html", "w", encoding="utf-8").write(_s)
print("wrote services")


def _prev(s):
    s = re.sub(r"<!-- Cloudflare Web Analytics -->.*?</script>", "", s, flags=re.S)
    s = s.replace("<i>Our services</i>", '<i><a href="services.html">Our services</a></i>').replace("<i>Contact us</i>", '<i><a href="contact.html">Contact us</a></i>')
    for k in ("services", "contact"):
        s = s.replace(f'href="/{k}/"', f'href="{k}.html"')
    s = s.replace('href="/excavator-hire/#choose"', 'href="excavator-hire.html#choose"').replace('href="/excavator-hire/"', 'href="excavator-hire.html"').replace('href="/"', 'href="index.html"')
    s = s.replace('location.replace("/excavator-hire/"', 'location.replace("excavator-hire.html"')
    return s.replace('"/img/', '"img/').replace('src="/favicon', 'src="favicon').replace('href="/favicon', 'href="favicon')


import sys
if "--preview" in sys.argv:
    os.makedirs(PREVIEW, exist_ok=True)
    for nm, ti, de, bd, sc in [
        ("services", "Our Services | Exotic Earthworks", "Services", services, ""),
        ("contact", "Contact Us | Exotic Earthworks", "Contact", contact, g.cscript + REVEAL)]:
        pg = g.shell(nm, ti, de, bd, sc)
        pg = pg.replace("</head>", CSS + "\n</head>", 1).replace('<main class="wrap">', '<main class="pg">', 1)
        open(f"{PREVIEW}/{nm}.html", "w", encoding="utf-8").write(_prev(pg))
    for nm, src in [("index", f"{ROOT}/public/index.html"), ("excavator-hire", f"{ROOT}/public/excavator-hire/index.html")]:
        open(f"{PREVIEW}/{nm}.html", "w", encoding="utf-8").write(_prev(open(src, encoding="utf-8").read()))
    print("preview written")
