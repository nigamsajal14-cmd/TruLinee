# -*- coding: utf-8 -*-
"""Assemble all Trulinee pages from shared parts."""
import os

OUT = os.path.dirname(os.path.abspath(__file__))

# ----------------------------------------------------------------------
# icons (inline, stroke-based)
# ----------------------------------------------------------------------
IC = {
 "support": '<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M4 12a8 8 0 0 1 16 0"/><path d="M4 12v3a2 2 0 0 0 2 2h1v-6H6a2 2 0 0 0-2 2Z"/><path d="M20 12v3a2 2 0 0 1-2 2h-1v-6h1a2 2 0 0 1 2 2Z"/><path d="M17 18a4 4 0 0 1-4 3h-2"/></svg>',
 "sales": '<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M3 17l5-5 4 4 8-8"/><path d="M15 8h5v5"/></svg>',
 "bpo": '<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="3"/><path d="M12 2v3M12 19v3M2 12h3M19 12h3M5 5l2 2M17 17l2 2M19 5l-2 2M7 17l-2 2"/></svg>',
 "back": '<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="4" width="18" height="16" rx="2"/><path d="M3 9h18M8 4v5M7 14h5M7 17h8"/></svg>',
 "team": '<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><circle cx="9" cy="8" r="3"/><path d="M3 20a6 6 0 0 1 12 0"/><path d="M16 6a3 3 0 0 1 0 6M21 20a6 6 0 0 0-4-5.6"/></svg>',
 "scale": '<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M3 21h6v-6H3zM15 21h6V9h-6zM9 21h6V3H9z"/></svg>',
 "cost": '<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><path d="M12 7v10M9.5 9.5A2.5 2.5 0 0 1 12 8c1.4 0 2.5.8 2.5 2M14.5 14.5A2.5 2.5 0 0 1 12 16c-1.4 0-2.5-.8-2.5-2"/></svg>',
 "kpi": '<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3a9 9 0 1 0 9 9"/><path d="M12 12l4-4M21 3l-3 6-3-3z"/></svg>',
 "flex": '<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M4 7h10M4 12h16M4 17h7"/><circle cx="18" cy="7" r="2"/><circle cx="15" cy="17" r="2"/></svg>',
 "report": '<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M4 4v16h16"/><rect x="8" y="11" width="3" height="6"/><rect x="14" y="7" width="3" height="10"/></svg>',
 "bank": '<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M3 10l9-5 9 5M4 10v8M20 10v8M8 10v8M16 10v8M12 10v8M3 21h18"/></svg>',
 "shield": '<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3l7 3v5c0 4.5-3 8-7 10-4-2-7-5.5-7-10V6z"/><path d="M9 12l2 2 4-4"/></svg>',
 "home": '<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M4 11l8-6 8 6M6 10v9h12v-9"/><path d="M10 19v-5h4v5"/></svg>',
 "people": '<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="7" r="3"/><path d="M6 21a6 6 0 0 1 12 0"/></svg>',
 "truck": '<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><rect x="1" y="6" width="13" height="10" rx="1"/><path d="M14 9h4l3 3v4h-7z"/><circle cx="6" cy="18" r="1.6"/><circle cx="18" cy="18" r="1.6"/></svg>',
 "cart": '<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M3 4h2l2.4 12.4A2 2 0 0 0 9.4 18h8.2a2 2 0 0 0 2-1.6L21 8H6"/><circle cx="9" cy="21" r="1.4"/><circle cx="18" cy="21" r="1.4"/></svg>',
 "check": '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M4 12l6 6L20 5"/></svg>',
 "dot": '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14M13 6l6 6-6 6"/></svg>',
 "mail": '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/></svg>',
 "phone": '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M4 4h4l2 5-3 2a12 12 0 0 0 6 6l2-3 5 2v4a1 1 0 0 1-1 1A17 17 0 0 1 3 5a1 1 0 0 1 1-1Z"/></svg>',
 "linkedin": '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="3" width="18" height="18" rx="2"/><path d="M7 10v7M7 7v.01M11 17v-4a2 2 0 0 1 4 0v4M11 11v6"/></svg>',
 "globe": '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a14 14 0 0 1 0 18M12 3a14 14 0 0 0 0 18"/></svg>',
}

def head(title, desc, extra=""):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,400;12..96,700;12..96,800&family=Instrument+Sans:wght@400;500;600&family=Space+Mono:wght@400;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/style.css">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='8' fill='%23F5B23D'/%3E%3Ctext x='16' y='23' font-family='sans-serif' font-size='18' font-weight='800' text-anchor='middle' fill='%23180f00'%3ET%3C/text%3E%3C/svg%3E">
{extra}
</head>
<body>"""

NAVLINKS = [
    ("about",      "About",      "about.html"),
    ("services",   "Services",   "services.html"),
    ("industries", "Industries", "industries.html"),
    ("why-us",     "Why Us",     "why-us.html"),
    ("process",    "Process",    "process.html"),
    ("results",    "Results",    "results.html"),
]
ALL_LINKS = [("index","Home","index.html")] + NAVLINKS + [("contact","Contact","contact.html")]

def nav(active):
    links = "".join(
        f'<a href="{href}" class="{"active" if key==active else ""}">{label}</a>'
        for key,label,href in NAVLINKS)
    mlinks = "".join(
        f'<a href="{href}" class="{"active" if key==active else ""}">{label}</a>'
        for key,label,href in ALL_LINKS)
    return f"""
<nav class="nav">
  <a href="index.html" class="brand"><span class="mark"><span>T</span></span>Tru<em>linee</em></a>
  <div class="nav-links">{links}</div>
  <div class="nav-cta">
    <a href="contact.html" class="btn btn-ghost">Get Consultation</a>
    <a href="contact.html" class="btn btn-primary">Book a Call <span class="arw">→</span></a>
    <button class="burger" aria-label="Menu" aria-expanded="false"><span></span><span></span><span></span></button>
  </div>
</nav>
<div class="mobile-menu">
  {mlinks}
  <a href="contact.html" class="btn btn-primary">Book a Discovery Call →</a>
</div>"""

def footer():
    col_services = "".join(f"<li><a href='services.html'>{s}</a></li>" for s in
        ["Customer Support","Sales & Revenue","Lead Generation","Business Process Outsourcing","Back Office Services"])
    col_company = "".join(f"<li><a href='{h}'>{l}</a></li>" for l,h in
        [("About Us","about.html"),("Industries","industries.html"),("Why Choose Us","why-us.html"),
         ("Our Process","process.html"),("Results","results.html"),("Contact","contact.html")])
    col_legal = "".join(f"<li><a href='#'>{l}</a></li>" for l in
        ["Privacy Policy","Terms & Conditions"])
    return f"""
<footer class="footer">
  <div class="wrap">
    <div class="footer-top">
      <div>
        <a href="index.html" class="brand"><span class="mark"><span>T</span></span>Tru<em>linee</em></a>
        <p class="fdesc">Your trusted global BPO &amp; business growth partner — delivering skilled teams, proven systems, and measurable results.</p>
        <div class="footer-social">
          <a href="#" aria-label="Email">{IC['mail']}</a>
          <a href="#" aria-label="LinkedIn">{IC['linkedin']}</a>
          <a href="#" aria-label="Phone">{IC['phone']}</a>
        </div>
      </div>
      <div><h5>Services</h5><ul>{col_services}</ul></div>
      <div><h5>Company</h5><ul>{col_company}</ul></div>
      <div><h5>Get in touch</h5><ul>
        <li><a href="mailto:Connect@trulinee.com">Connect@trulinee.com</a></li>
        <li><a href="#">Add phone number</a></li>
        <li><a href="#">LinkedIn profile</a></li>
        {col_legal}
      </ul></div>
    </div>
    <div class="footer-bottom">
      <span>&copy; <span data-year>2026</span> Trulinee Business Solutions. All Rights Reserved.</span>
      <span>Driving Growth · Delivering Excellence · Powering Businesses</span>
    </div>
  </div>
</footer>"""

def scripts(globe=False):
    g = '<script src="https://cdn.jsdelivr.net/npm/globe.gl"></script>\n<script src="assets/globe.js"></script>\n' if globe else ""
    return f"{g}<script src=\"assets/main.js\"></script>\n</body>\n</html>"

def phero(crumb, eyebrow, title, lead):
    return f"""
<header class="phero">
  <div class="phero-grid-lines"></div>
  <div class="wrap">
    <p class="crumbs">Trulinee / <b>{crumb}</b></p>
    <h1 class="h-xxl reveal">{title}</h1>
    <p class="lead reveal d1">{lead}</p>
  </div>
</header>"""

# service families -----------------------------------------------------
FAMILIES = [
 ("01","Customer Support", IC["support"],
  "Deliver exceptional customer experiences across every communication channel.",
  ["Inbound Call Support","Outbound Call Support","Customer Service","Technical Support (Tier 1 & 2)",
   "Help Desk","Live Chat Support","Email Support","Social Media Support","Omnichannel Support",
   "Complaint Resolution","Order & Return Support"]),
 ("02","Sales & Revenue Growth", IC["sales"],
  "Accelerate business growth through high-performing sales teams.",
  ["Inbound Sales","Outbound Sales","B2B Sales","B2C Sales","Lead Generation","Appointment Setting",
   "Cold Calling","Warm Lead Follow-up","Cross-selling & Upselling","Customer Retention","Win-back Campaigns"]),
 ("03","Business Process Outsourcing", IC["bpo"],
  "Build scalable operations without increasing overhead.",
  ["Dedicated Teams","Shared Teams","Offshore Staffing","Nearshore Staffing","Vendor Management",
   "Workforce Management","Quality Assurance","Performance Reporting","Process Optimization","Business Consulting"]),
 ("04","Back Office Services", IC["back"],
  "Increase productivity while reducing administrative workload.",
  ["Data Entry","Data Processing","Document Verification","CRM Management","Order Processing",
   "Invoice Processing","Billing Support","Payment Processing Support","Claims Processing",
   "Virtual Assistant Services","Administrative Support"]),
]

INDUSTRIES = [
 ("01", IC["bank"], "Financial Services & Banking",
  "Customer service, verification, collections support, loan servicing, onboarding, and back-office processing.",
  ["Onboarding","Collections","Loan servicing","Verification"]),
 ("02", IC["shield"], "Insurance",
  "Claims support, customer care, policy servicing, billing assistance, renewals, and administrative operations.",
  ["Claims","Policy servicing","Renewals","Billing"]),
 ("03", IC["home"], "Home Services",
  "Appointment scheduling, customer support, dispatch assistance, lead qualification, and sales support across HVAC, plumbing, roofing, and solar.",
  ["HVAC","Plumbing","Roofing","Solar","Dispatch"]),
 ("04", IC["people"], "Recruitment & Staffing",
  "Lead generation, candidate support, interview scheduling, onboarding assistance, CRM management, and recruitment back-office operations.",
  ["Candidate support","Scheduling","CRM","Onboarding"]),
 ("05", IC["truck"], "Logistics & Transportation",
  "Shipment support, dispatch coordination, customer service, order tracking, documentation, and logistics administration.",
  ["Tracking","Dispatch","Documentation","Support"]),
 ("06", IC["cart"], "E-commerce",
  "Customer support, live chat, order management, returns, refunds, email support, marketplace assistance, and back-office processing.",
  ["Live chat","Returns","Marketplaces","Order mgmt"]),
]

WHY = [
 ("01", IC["team"],  "Experienced Teams", "Professionally trained specialists with expertise across multiple industries."),
 ("02", IC["scale"], "Scalable Operations", "Quickly scale teams up or down based on real-time business demand."),
 ("03", IC["cost"],  "Cost Effective", "Reduce hiring, infrastructure, and operational expenses without cutting quality."),
 ("04", IC["kpi"],   "Performance Driven", "We focus on measurable KPIs, quality assurance, and continuous improvement."),
 ("05", IC["flex"],  "Flexible Solutions", "Customized outsourcing models built around the way your business actually works."),
 ("06", IC["report"],"Transparent Reporting", "Regular performance reports and real-time communication you can rely on."),
]

PROCESS = [
 ("1","Discover","Understanding Your Business","We learn about your business goals, challenges, and operational requirements before proposing anything."),
 ("2","Design","Strategy Development","Our experts design a customized outsourcing solution aligned precisely with your objectives."),
 ("3","Deploy","Team Deployment","We recruit, train, and deploy the right professionals to act as an extension of your team."),
 ("4","Monitor","Performance Monitoring","Continuous quality assurance, KPI tracking, and reporting ensure consistent, reliable results."),
 ("5","Grow","Scale & Grow","As your business expands, we seamlessly scale support teams to match your momentum."),
]

COUNTERS = [
 ("$","40","M+","Revenue Generated for Clients",0),
 ("","500","+","Projects Managed",0),
 ("","5","M+","Customer Interactions",0),
 ("","100","K+","Support Hours Delivered",0),
 ("","100","+","Businesses Supported",0),
 ("GLOBAL",None,"","Countries Served",0),
]

VALUES = ["Integrity","Accountability","Innovation","Excellence","Customer First","Continuous Improvement"]
VALUE_DESC = {
 "Integrity":"We do what we say, and we say what's true.",
 "Accountability":"We own outcomes, not just tasks.",
 "Innovation":"We keep finding better ways to operate.",
 "Excellence":"We hold a high bar on every interaction.",
 "Customer First":"Your customers are treated as our own.",
 "Continuous Improvement":"We measure, learn, and get better weekly.",
}
PARTNER = ["Experienced Professionals","Flexible Engagement Models","Dedicated Account Management",
 "Cost Savings","Faster Scaling","Quality Assurance","Transparent Communication","Data Security",
 "Performance Reporting","Long-Term Partnerships"]

# ----------------------------------------------------------------------
# reusable section blocks
# ----------------------------------------------------------------------
def mag_preview():
    """Magazine grid preview for home + services intro."""
    cards = []
    spans = ["c-7 mag-feature","c-5","c-5","c-7 mag-feature"]
    for i,(num,name,icn,desc,subs) in enumerate(FAMILIES):
        feature = "mag-feature" in spans[i]
        if feature:
            lines = "".join(f"<b>{s}</b>" for s in subs[:8])
            inner = f'<div class="icn">{icn}</div><span class="more">+</span><div class="num">SERVICE / {num}</div><h3>{name}</h3><p>{desc}</p><div class="big-lines">{lines}</div>'
        else:
            tags = "".join(f"<b>{s}</b>" for s in subs[:5])
            inner = f'<div class="icn">{icn}</div><span class="more">+</span><div class="num">SERVICE / {num}</div><h3>{name}</h3><p>{desc}</p><div class="tags">{tags}</div>'
        cards.append(f'<a href="services.html" class="mag-card {spans[i]} reveal">{inner}</a>')
    return f'<div class="mag">{"".join(cards)}</div>'

def counters_block(light=False):
    cells=[]
    for pre,val,suf,label,dec in COUNTERS:
        if val is None:
            v = f'<div class="v">{pre}</div>'
        else:
            v = f'<div class="v"><span data-count="{val}" data-prefix="{pre}" data-suffix="{suf}">{pre}0{suf}</span></div>'
        cells.append(f'<div class="count reveal">{v}<div class="l">{label}</div></div>')
    return f'<div class="counters">{"".join(cells)}</div>'

def why_grid(light=False):
    cells=[]
    for n,icn,title,desc in WHY:
        cells.append(f'<div class="feat reveal"><div class="fi">{icn}</div><div class="n">{n}</div><h4>{title}</h4><p>{desc}</p></div>')
    return f'<div class="feat-grid">{"".join(cells)}</div>'

def industries_grid(light=False):
    cells=[]
    for num,icn,title,desc,chips in INDUSTRIES:
        c="".join(f"<b>{x}</b>" for x in chips)
        cells.append(f'''<div class="ind reveal">
          <span class="ghostnum">{num}</span>
          <div class="fi" style="width:48px;height:48px;border-radius:12px;border:1px solid var(--line-strong);display:grid;place-items:center;color:var(--cyan);margin-bottom:18px">{icn}</div>
          <span class="badge">Industry / {num}</span>
          <h3>{title}</h3><p>{desc}</p>
          <div class="chips">{c}</div>
        </div>''')
    return f'<div class="ind-grid">{"".join(cells)}</div>'

def process_timeline():
    steps=[]
    for num,tag,title,desc in PROCESS:
        steps.append(f'''<div class="step reveal">
          <div class="stepnum"><small>STEP {num} · {tag}</small>{num}</div>
          <div><h3>{title}</h3><p>{desc}</p></div>
        </div>''')
    return f'<div class="timeline">{"".join(steps)}</div>'

def cta_band():
    return f'''<section class="section"><div class="wrap"><div class="cta-band reveal">
      <span class="eyebrow" style="justify-content:center">Let's build something great together</span>
      <h2 class="h-xl">Ready to scale with a partner that delivers results?</h2>
      <p class="lead">Whether you're building your first support team or searching for a reliable enterprise partner, we're ready to help.</p>
      <div class="hero-actions">
        <a href="contact.html" class="btn btn-primary">Get Free Consultation <span class="arw">→</span></a>
        <a href="contact.html" class="btn btn-ghost">Book a Discovery Call</a>
      </div>
    </div></div></section>'''

# ----------------------------------------------------------------------
# PAGES
# ----------------------------------------------------------------------
def page_home():
    marquee_items = ["Financial Services","Insurance","Home Services","Logistics","Recruitment",
                     "E-commerce","HVAC · Plumbing · Roofing · Solar","Global Delivery"]
    mq = "".join(f"<span>{m}</span>" for m in marquee_items*2)
    hero = f"""
<header class="hero">
  <div id="globe"></div>
  <div class="hero-fallback"></div>
  <div class="hero-inner">
    <div class="wrap">
      <div class="hero-copy">
        <span class="eyebrow">Global BPO &amp; Business Growth Partner</span>
        <h1 class="h-xxl">Powering businesses <span class="grad">across every timezone.</span></h1>
        <p class="lead">World-class customer support, sales, lead generation, and back-office operations — delivered by skilled teams that become a seamless extension of your business.</p>
        <div class="hero-actions">
          <a href="contact.html" class="btn btn-primary">Get Free Consultation <span class="arw">→</span></a>
          <a href="contact.html" class="btn btn-ghost">Book a Discovery Call</a>
        </div>
        <div class="hero-stats">
          <div class="s"><b>5<em>M+</em></b><span>Customer interactions</span></div>
          <div class="s"><b>100<em>+</em></b><span>Businesses supported</span></div>
          <div class="s"><b>24<em>/7</em></b><span>Global coverage</span></div>
        </div>
      </div>
    </div>
  </div>
  <div class="ticker">
    <div class="ticker-h"><span class="dot"></span> Live call routing</div>
    <div class="ticker-list" id="ticker-list"></div>
  </div>
  <div class="scroll-cue">Scroll<div class="bar"></div></div>
</header>
<div class="marquee"><div class="marquee-track">{mq}</div></div>"""

    what = f"""
<section class="section">
  <div class="wrap split">
    <div class="reveal">
      <span class="eyebrow">What we do</span>
      <h2 class="h-xl" style="margin:18px 0 20px">We become an extension of your organization.</h2>
      <p class="lead" style="margin-bottom:18px">We help companies reduce operational costs, improve customer satisfaction, generate more sales, and streamline operations with experienced outsourcing teams tailored to your goals.</p>
      <p style="color:var(--text-lo)">You focus on growth. We manage customer interactions, sales operations, and business support functions — with proven systems and measurable outcomes behind every seat.</p>
      <div class="hero-actions" style="margin-top:30px">
        <a href="services.html" class="btn btn-ghost">Explore services {IC['dot']}</a>
      </div>
    </div>
    <div class="media reveal d1" data-parallax="0.06">
      <div class="orbit">
        <div class="core">T</div>
        <div class="ring r1"></div><div class="ring r2"></div><div class="ring r3"></div>
        <div class="spin"><div class="sat" style="top:2%;left:48%">{IC['support']}</div></div>
        <div class="spin rev"><div class="sat" style="top:46%;left:2%">{IC['sales']}</div></div>
        <div class="spin"><div class="sat" style="bottom:4%;left:44%">{IC['back']}</div></div>
        <div class="spin rev"><div class="sat" style="top:44%;right:2%">{IC['bpo']}</div></div>
      </div>
    </div>
  </div>
</section>"""

    services = f"""
<section class="section light" id="services">
  <div class="wrap">
    <div class="sec-head">
      <div class="t"><span class="eyebrow ink">Our core services</span>
        <h2 class="h-xl">Four disciplines. One accountable partner.</h2></div>
      <p class="lead">From front-line customer conversations to back-office precision, every function is staffed, trained, and measured to lift your numbers.</p>
    </div>
    {mag_preview()}
  </div>
</section>"""

    why = f"""
<section class="section">
  <div class="wrap">
    <div class="sec-head">
      <div class="t"><span class="eyebrow">Why Trulinee</span>
        <h2 class="h-xl">Built for performance, priced for growth.</h2></div>
      <p class="lead">Experienced teams, transparent reporting, and flexible models designed around the way your business actually runs.</p>
    </div>
    {why_grid()}
  </div>
</section>"""

    industries = f"""
<section class="section light">
  <div class="wrap">
    <div class="sec-head">
      <div class="t"><span class="eyebrow ink">Industries we serve</span>
        <h2 class="h-xl">Deep expertise where it counts.</h2></div>
      <p class="lead">We support businesses across financial services, insurance, home services, logistics, staffing, and e-commerce.</p>
    </div>
    {industries_grid(light=True)}
  </div>
</section>"""

    process = f"""
<section class="section">
  <div class="wrap">
    <div class="sec-head">
      <div class="t"><span class="eyebrow">Our process</span>
        <h2 class="h-xl">From first call to fully scaled.</h2></div>
      <p class="lead">A clear, five-step path that turns your goals into a trained team delivering measurable results.</p>
    </div>
    {process_timeline()}
  </div>
</section>"""

    results = f"""
<section class="section light">
  <div class="wrap">
    <div class="sec-head">
      <div class="t"><span class="eyebrow ink">Results &amp; client success</span>
        <h2 class="h-xl">We measure our success by yours.</h2></div>
      <p class="lead">Our solutions help businesses cut costs, lift customer satisfaction, and generate sustainable revenue growth.</p>
    </div>
    {counters_block(light=True)}
    <p class="form-note" style="text-align:left;margin-top:20px;color:var(--ink-dim)">* Figures shown are illustrative placeholders — replace with verified business metrics before publishing.</p>
  </div>
</section>"""

    body = head("Trulinee Business Solutions — Global BPO &amp; Business Growth Partner",
                "Trulinee Business Solutions is a global BPO partner delivering customer support, sales, lead generation, and back-office outsourcing with measurable results.")
    body += nav("index") + hero + what + services + why + industries + process + results + cta_band() + footer() + scripts(globe=True)
    return body

def page_about():
    b = head("About Us — Trulinee Business Solutions","Who we are: a global outsourcing and business support company helping organizations operate efficiently and grow faster.")
    b += nav("about")
    b += phero("About Us","Who we are","A global partner built for operational excellence.",
        "Trulinee Business Solutions is a global outsourcing and business support company dedicated to helping organizations operate more efficiently and grow faster.")
    b += f"""
<section class="section">
  <div class="wrap two-col">
    <div class="reveal">
      <span class="eyebrow">Our story</span>
      <h2 class="h-l" style="margin:18px 0 18px">Skilled people, proven systems, real outcomes.</h2>
      <p style="color:var(--text-lo);margin-bottom:16px">We provide customized customer support, sales, lead generation, business process outsourcing, and back-office solutions designed around each client's unique requirements.</p>
      <p style="color:var(--text-lo)">Our mission is to become a trusted extension of every business we serve — delivering exceptional service, measurable performance, and long-term partnerships that compound over time.</p>
    </div>
    <div class="reveal d1" style="display:grid;gap:16px;align-content:start">
      <div class="mv-card"><span class="eyebrow">Our mission</span><h3>Reliable outsourcing that drives growth.</h3><p>To empower businesses with outsourcing solutions that improve efficiency, enhance customer experiences, and drive sustainable growth.</p></div>
      <div class="mv-card"><span class="eyebrow">Our vision</span><h3>A globally trusted partner.</h3><p>To become one of the world's most trusted outsourcing partners by consistently delivering operational excellence and business value.</p></div>
    </div>
  </div>
</section>

<section class="section light">
  <div class="wrap">
    <div class="sec-head">
      <div class="t"><span class="eyebrow ink">Our values</span><h2 class="h-xl">What we hold ourselves to.</h2></div>
      <p class="lead">Six principles that shape every team we deploy and every interaction we handle.</p>
    </div>
    <div class="values">
      {"".join(f'<div class="value reveal"><span class="vn">0{i+1}</span><div><h4>{v}</h4><p style="color:var(--ink-lo);font-size:14px;margin-top:6px">{VALUE_DESC[v]}</p></div></div>' for i,v in enumerate(VALUES))}
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="sec-head"><div class="t"><span class="eyebrow">Why businesses partner with us</span><h2 class="h-xl">Ten reasons clients stay.</h2></div>
    <p class="lead">Partnership isn't a slogan here — it's an operating model built on trust, security, and results.</p></div>
    <div class="checklist">
      {"".join(f'<div class="check reveal"><span class="tick">{IC["check"]}</span>{p}</div>' for p in PARTNER)}
    </div>
  </div>
</section>
"""
    b += cta_band() + footer() + scripts()
    return b

def page_services():
    # magazine grid + full expandable catalog
    accordion=[]
    for num,name,icn,desc,subs in FAMILIES:
        items="".join(f'<div class="svc-item">{IC["check"]}{s}</div>' for s in subs)
        accordion.append(f'''<div class="svc-cat reveal">
          <div class="svc-cat-head">
            <span class="idx">{num}</span>
            <div><h3>{name}</h3><p style="color:var(--text-lo);margin-top:8px;max-width:60ch">{desc}</p></div>
            <span class="plus"></span>
          </div>
          <div class="svc-cat-body"><div class="inner">{items}</div></div>
        </div>''')
    b = head("Our Services — Trulinee Business Solutions","Customer support, sales & revenue growth, business process outsourcing, and back-office services — fully managed, measured, and scaled.")
    b += nav("services")
    b += phero("Our Services","What we deliver","Every function your customers touch — handled with care.",
        "Experienced outsourcing teams for customer support, sales, business process outsourcing, and back-office operations — tailored to your goals and measured against your KPIs.")
    b += f"""
<section class="section" style="padding-top:0">
  <div class="wrap">{mag_preview()}</div>
</section>
<section class="section light">
  <div class="wrap">
    <div class="sec-head"><div class="t"><span class="eyebrow ink">Full service catalog</span><h2 class="h-xl">Explore every capability.</h2></div>
    <p class="lead">Tap any discipline to see the complete list of services we staff and manage end to end.</p></div>
    <div style="--line:var(--line-ink)">{"".join(accordion).replace('var(--text-lo)','var(--ink-lo)')}</div>
  </div>
</section>"""
    b += cta_band() + footer() + scripts()
    return b

def page_industries():
    b = head("Industries We Serve — Trulinee Business Solutions","Specialized BPO support for financial services, insurance, home services, recruitment, logistics, and e-commerce.")
    b += nav("industries")
    b += phero("Industries","Industries we serve","Sector expertise, not generic scripts.",
        "We bring trained specialists and industry-specific playbooks to every engagement — so your teams ramp faster and your customers feel the difference.")
    b += f'<section class="section" style="padding-top:0"><div class="wrap">{industries_grid()}</div></section>'
    b += f"""
<section class="section light">
  <div class="wrap">
    <div class="cta-band reveal" style="background:linear-gradient(135deg,#fff,var(--cloud-2));border-color:var(--line-ink)">
      <span class="eyebrow ink" style="justify-content:center">Confidentiality</span>
      <h2 class="h-l" style="color:var(--ink-hi)">Trusted across regulated and high-volume industries.</h2>
      <p class="lead" style="color:var(--ink-lo)">We proudly support businesses across financial services, insurance, home services, logistics, staffing, and e-commerce. Due to confidentiality agreements, some client identities remain undisclosed.</p>
      <div class="hero-actions"><a href="contact.html" class="btn btn-primary">Discuss your industry →</a></div>
    </div>
  </div>
</section>"""
    b += footer() + scripts()
    return b

def page_why():
    b = head("Why Choose Us — Trulinee Business Solutions","Experienced teams, scalable operations, cost efficiency, and transparent reporting — why businesses choose Trulinee.")
    b += nav("why-us")
    b += phero("Why Choose Us","Why Trulinee","Performance you can measure. Partnership you can feel.",
        "Experienced teams, transparent reporting, and flexible models built around your business — the reasons companies trust us with their customers.")
    b += f'<section class="section" style="padding-top:0"><div class="wrap">{why_grid()}</div></section>'
    b += f"""
<section class="section light">
  <div class="wrap">
    <div class="sec-head"><div class="t"><span class="eyebrow ink">The partnership difference</span><h2 class="h-xl">More than a vendor.</h2></div>
    <p class="lead">A dedicated account model, secure operations, and reporting that keeps you in control at every step.</p></div>
    <div class="checklist">
      {"".join(f'<div class="check reveal"><span class="tick">{IC["check"]}</span>{p}</div>' for p in PARTNER)}
    </div>
  </div>
</section>"""
    b += cta_band() + footer() + scripts()
    return b

def page_process():
    b = head("Our Process — Trulinee Business Solutions","A clear five-step process: discover, design, deploy, monitor, and scale — turning your goals into measurable results.")
    b += nav("process")
    b += phero("Our Process","How we work","From first call to fully scaled — a proven path.",
        "A clear, five-step process that turns your business goals into a trained team delivering consistent, measurable results.")
    b += f'<section class="section" style="padding-top:0"><div class="wrap">{process_timeline()}</div></section>'
    b += cta_band() + footer() + scripts()
    return b

def page_results():
    b = head("Results & Client Success — Trulinee Business Solutions","Measurable business growth: revenue generated, projects managed, customer interactions handled, and support hours delivered.")
    b += nav("results")
    b += phero("Results","Results &amp; client success","We believe our success is measured by yours.",
        "Our outsourcing solutions have helped businesses improve operational efficiency, reduce costs, increase customer satisfaction, and generate sustainable revenue growth.")
    b += f"""
<section class="section" style="padding-top:0">
  <div class="wrap">
    {counters_block()}
    <p class="form-note" style="text-align:left;margin-top:20px">* Figures shown are illustrative placeholders — replace with verified business metrics before publishing.</p>
  </div>
</section>
<section class="section light">
  <div class="wrap">
    <div class="sec-head"><div class="t"><span class="eyebrow ink">Companies we've worked with</span><h2 class="h-xl">Trusted by businesses across industries.</h2></div>
    <p class="lead">Due to confidentiality agreements, some client identities remain undisclosed — the results, however, speak for themselves.</p></div>
    <div class="feat-grid">
      {"".join(f'<div class="feat reveal" style="display:grid;place-items:center;min-height:120px"><span style="font-family:var(--f-display);font-weight:800;font-size:1.4rem;color:var(--ink-dim)">{n}</span></div>' for n in ["Financial","Insurance","Home Services","Logistics","Staffing","E-commerce"])}
    </div>
  </div>
</section>"""
    b += cta_band() + footer() + scripts()
    return b

def page_contact():
    countries = ["Select country","United States","United Kingdom","Canada","Australia","India","United Arab Emirates","Singapore","Germany","Other"]
    industries = ["Select industry","Financial Services & Banking","Insurance","Home Services","Recruitment & Staffing","Logistics & Transportation","E-commerce","Other"]
    services = ["Select a service","Customer Support","Sales & Revenue Growth","Lead Generation","Business Process Outsourcing","Back Office Services","Not sure yet"]
    sizes = ["Select size","1–10","11–50","51–200","201–500","500+"]
    def opts(arr): return "".join(f"<option{' value=\"\"' if i==0 else ''}>{o}</option>" for i,o in enumerate(arr))
    b = head("Contact Us — Trulinee Business Solutions","Let's build something great together. Contact Trulinee to outsource customer support, sales, lead generation, or business operations.")
    b += nav("contact")
    b += phero("Contact Us","Get in touch","Let's build something great together.",
        "Whether you're looking to outsource customer support, sales, lead generation, or business operations, our team is ready to help.")
    b += f"""
<section class="section" style="padding-top:0">
  <div class="wrap contact-grid">
    <div class="contact-info reveal">
      <div class="ci"><span class="ic">{IC['mail']}</span><div><div class="lbl">Email</div><a class="val" href="mailto:Connect@trulinee.com">Connect@trulinee.com</a></div></div>
      <div class="ci"><span class="ic">{IC['phone']}</span><div><div class="lbl">Phone</div><div class="val">Add your number</div></div></div>
      <div class="ci"><span class="ic">{IC['linkedin']}</span><div><div class="lbl">LinkedIn</div><div class="val">Add your profile URL</div></div></div>
      <div class="ci"><span class="ic">{IC['globe']}</span><div><div class="lbl">Coverage</div><div class="val">Global · 24/7 delivery</div></div></div>
      <p style="color:var(--text-lo);margin-top:26px;font-size:15px">Prefer to talk it through? Book a discovery call and we'll map a solution to your goals — no obligation.</p>
    </div>
    <div class="reveal d1">
      <form class="form" id="contact-form" novalidate>
        <div class="form-row">
          <div class="field"><label for="fn">Full name</label><input id="fn" name="fullname" required placeholder="Jane Doe"></div>
          <div class="field"><label for="co">Company name</label><input id="co" name="company" placeholder="Acme Inc."></div>
        </div>
        <div class="form-row">
          <div class="field"><label for="em">Business email</label><input id="em" type="email" name="email" required placeholder="jane@acme.com"></div>
          <div class="field"><label for="ph">Phone number</label><input id="ph" type="tel" name="phone" placeholder="+1 555 000 0000"></div>
        </div>
        <div class="form-row">
          <div class="field"><label for="cy">Country</label><select id="cy" name="country">{opts(countries)}</select></div>
          <div class="field"><label for="in">Industry</label><select id="in" name="industry">{opts(industries)}</select></div>
        </div>
        <div class="form-row">
          <div class="field"><label for="sv">Services interested in</label><select id="sv" name="service">{opts(services)}</select></div>
          <div class="field"><label for="sz">Number of employees</label><select id="sz" name="size">{opts(sizes)}</select></div>
        </div>
        <div class="field full"><label for="msg">Message</label><textarea id="msg" name="message" placeholder="Tell us what you're looking to outsource and any goals or timelines."></textarea></div>
        <button type="submit" class="btn btn-primary">Submit request <span class="arw">→</span></button>
        <p class="form-note">We'll reply within one business day. Your details stay confidential.</p>
      </form>
      <div class="form-success" id="form-success">
        <div class="tick-lg">{IC['check']}</div>
        <h3 class="h-l">Request received.</h3>
        <p style="color:var(--text-lo);margin-top:10px">Thanks for reaching out. A Trulinee specialist will be in touch within one business day.</p>
      </div>
    </div>
  </div>
</section>"""
    b += footer() + scripts()
    return b

PAGES = {
 "index.html": page_home,
 "about.html": page_about,
 "services.html": page_services,
 "industries.html": page_industries,
 "why-us.html": page_why,
 "process.html": page_process,
 "results.html": page_results,
 "contact.html": page_contact,
}

for fname, fn in PAGES.items():
    with open(os.path.join(OUT, fname), "w", encoding="utf-8") as f:
        f.write(fn())
    print("wrote", fname)
print("done")
