"""EP Advisory site generator.

Run from anywhere:  python3 _build/build.py
Reads content/*.json and writes every .html page plus sitemap.xml into the repo root.
Add a case study by adding an entry to content/case-studies.json and re-running.
"""
import json, os, sys, html as _h
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from visuals import ICONS, hero_svg, growth_svg, flow_svg

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://epadvisorygroup.com/"
YEAR = 2026

def load(name):
    with open(os.path.join(ROOT, "content", name)) as f:
        return json.load(f)

CFG = load("site.json")
CASES = [c for c in load("case-studies.json")["case_studies"] if c.get("publish")]
EP_CASES = [c for c in CASES if c["type"] == "ep"]
PRIOR_CASES = [c for c in CASES if c["type"] == "prior"]
CASE_BY_SLUG = {c["slug"]: c for c in CASES}
INSIGHTS = [a for a in load("insights.json")["articles"] if a.get("publish")]

def e(s):
    return _h.escape(s, quote=True)

def case_url(c):
    return f"case-study-{c['slug']}.html"

NAV = [("services.html", "Services"), ("case-studies.html", "Case Studies"),
       ("who-we-serve.html", "Who We Serve"), ("about.html", "About")]
if INSIGHTS:
    NAV.append(("insights.html", "Insights"))

PEOPLE = {
    "tyler":   ("tyler-palermiti.jpg",   "Tyler Palermiti", "CPA"),
    "anthony": ("anthony-palermiti.jpg", "Anthony Palermiti", "CFE"),
    "charles": ("charles-eggleston.jpg", "Charles Eggleston", "MBA"),
}
PAGES = []  # (path, priority) for sitemap

# ------------------------------------------------------------------ shell
def head(title, desc, path, extra="", priority="0.7"):
    PAGES.append((path, priority))
    url = SITE + ("" if path == "index.html" else path)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">
<link rel="icon" href="favicon.ico" sizes="any">
<link rel="icon" href="favicon-32.png" type="image/png" sizes="32x32">
<link rel="icon" href="favicon-16.png" type="image/png" sizes="16x16">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<meta name="theme-color" content="#252420">
<meta property="og:type" content="website">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}og-image.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,400;0,9..144,500;1,9..144,400&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="styles.css">
{extra}</head>
<body>
<a class="skip-link" href="#main">Skip to main content</a>
"""

SERVICE_MENU = [("services.html#bookkeeping", "Bookkeeping &amp; Accounting"),
                ("services.html#reporting", "Financial Reporting &amp; Controller"),
                ("services.html#advisory", "Advisory, CFO &amp; Forecasting"),
                ("services.html#cleanup", "Cleanup &amp; Special Projects"),
                ("services.html#fraud", "Fraud Investigation Support"),
                ("tax-services.html", "Coordinated Tax Services"),
                ("services.html#levels", "Start, Grow &amp; Scale levels")]

def header(active):
    cur = ' aria-current="page"'
    sub = "".join(f'<li><a href="{h}">{t}</a></li>' for h, t in SERVICE_MENU)
    items = []
    for h, t in NAV:
        is_cur = h == active or (h == "services.html" and active == "tax-services.html")
        if h == "services.html":
            items.append(f'<li class="has-menu"><a href="{h}"{cur if is_cur else ""}>{t}<svg class="caret" viewBox="0 0 12 12" aria-hidden="true"><path d="M3 4.5 6 7.5 9 4.5" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/></svg></a><ul class="submenu">{sub}</ul></li>')
        else:
            items.append(f'<li><a href="{h}"{cur if is_cur else ""}>{t}</a></li>')
    mlinks = ['<li><a href="index.html">Home</a></li>']
    for h, t in NAV:
        mlinks.append(f'<li><a href="{h}">{t}</a></li>')
        if h == "services.html":
            mlinks.append('<li><ul class="drawer-sub">' + "".join(f'<li><a href="{x}">{y}</a></li>' for x, y in SERVICE_MENU[:-1]) + "</ul></li>")
    mlinks.append('<li><a href="contact.html">Contact</a></li>')
    return f"""<header class="site-header">
  <div class="header-inner">
    <a class="brand" href="index.html" aria-label="EP Advisory home"><img src="logo-icon.png" alt="" width="34" height="34">EP Advisory</a>
    <nav class="main-nav" aria-label="Primary">
      <ul class="nav-list">{"".join(items)}</ul>
      <a class="btn btn-primary" href="contact.html">Talk to a partner</a>
    </nav>
    <button class="nav-toggle" aria-label="Open menu" aria-expanded="false" aria-controls="mobile-drawer">
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><line x1="3" y1="7" x2="21" y2="7"/><line x1="3" y1="12" x2="21" y2="12"/><line x1="3" y1="17" x2="21" y2="17"/></svg>
    </button>
  </div>
</header>
<div class="mobile-drawer" id="mobile-drawer" aria-label="Menu">
  <div class="drawer-top">
    <a class="brand" href="index.html"><img src="logo-icon.png" alt="" width="34" height="34">EP Advisory</a>
    <button class="mobile-close" aria-label="Close menu">&times;</button>
  </div>
  <ul class="drawer-list">{"".join(mlinks)}</ul>
  <a class="btn btn-light" href="contact.html">Talk to a partner</a>
</div>
<main id="main">
"""

def faces(*keys):
    return '<div class="faces">' + "".join(
        f'<img src="{PEOPLE[k][0]}" alt="{PEOPLE[k][1]}" width="64" height="64">' for k in keys) + "</div>"

def closer(with_faces=True):
    fc = faces("tyler", "anthony", "charles") if with_faces else ""
    return f"""<section class="section band-forest">
  <div class="wrap closer">
    <div>
      <h2>Tell us where your books stand. We'll tell you honestly how we can help.</h2>
      <p>The first call is free, and it's with one of us, not a sales rep. Expect questions about your business, not a pitch.</p>
      <div class="btn-row" style="margin-top:30px"><a class="btn btn-primary" href="contact.html">Book a call with a partner</a></div>
    </div>
    <div>
      {fc}
      <div class="closer-contact">
        <a href="tel:+17273645369">(727) 364-5369</a>
        <a href="mailto:info@epadvisorygroup.com">info@epadvisorygroup.com</a>
        <span class="small" style="color:#b9b3a4">Based in Tampa Bay. Working with businesses across Florida and beyond.</span>
      </div>
    </div>
  </div>
</section>
"""

def footer():
    insights = '<li><a href="insights.html">Insights</a></li>' if INSIGHTS else ""
    return f"""</main>
<footer class="site-footer">
  <div class="wrap">
    <div class="footer-grid">
      <div class="footer-brand">
        <img src="logo-horizontal-reverse.png" alt="EP Advisory" width="220" height="74">
        <p>Accounting, financial reporting, controller services, and business advisory for small and growing businesses. Clarity for every decision.</p>
      </div>
      <div>
        <h4>Services</h4>
        <ul>
          <li><a href="services.html#bookkeeping">Bookkeeping &amp; Accounting</a></li>
          <li><a href="services.html#reporting">Reporting &amp; Controller</a></li>
          <li><a href="services.html#advisory">Advisory, CFO &amp; Forecasting</a></li>
          <li><a href="services.html#cleanup">Cleanup &amp; Special Projects</a></li>
          <li><a href="services.html#fraud">Fraud Investigation Support</a></li>
          <li><a href="tax-services.html">Coordinated Tax Services</a></li>
        </ul>
      </div>
      <div>
        <h4>Firm</h4>
        <ul>
          <li><a href="about.html">About the partners</a></li>
          <li><a href="case-studies.html">Case studies</a></li>
          <li><a href="who-we-serve.html">Who we serve</a></li>
          <li><a href="how-we-work.html">How we work</a></li>{insights}
          <li><a href="contact.html">Contact</a></li>
        </ul>
      </div>
      <div>
        <h4>Get in touch</h4>
        <ul>
          <li><a href="tel:+17273645369">(727) 364-5369</a></li>
          <li><a href="mailto:info@epadvisorygroup.com">info@epadvisorygroup.com</a></li>
          <li>Tampa Bay, Florida</li>
        </ul>
      </div>
    </div>
    <div class="footer-legal">
      <p>&copy; {YEAR} EP Advisory. All rights reserved. EP Advisory is a trade name of PP&amp;E LLC.</p>
      <p>Tax preparation is performed by an independent partner firm, not by EP Advisory.</p>
    </div>
  </div>
</footer>
<script src="script.js"></script>
</body>
</html>
"""

ARROW = '<svg viewBox="0 0 40 16" fill="none" stroke="currentColor" stroke-width="1.5" aria-hidden="true"><path d="M1 8h36M31 2l7 6-7 6"/><path d="M9 2L2 8l7 6" opacity=".55"/></svg>'

def write(name, text):
    with open(os.path.join(ROOT, name), "w") as f:
        f.write(text)

def badge(c):
    if c["type"] == "prior":
        return '<span class="badge badge-prior">Prior professional experience</span>'
    return '<span class="badge">Client story</span>'

def case_card(c):
    f = c["figures"][0]
    return f"""<a class="case-card" href="{case_url(c)}">
  <span class="case-art">{ICONS.get(c.get("icon", "clipboard"), "")}</span>
  <span class="case-industry">{e(c['industry'])}</span>
  <span class="case-fig">{e(f['value'])}</span><span class="case-fig-label">{e(f['label'])}</span>
  <h3>{e(c['title'])}</h3>
  <p>{e(c['summary'])}</p>
  {badge(c)}
</a>"""

PRIOR_NOTE = ("This example comes from a partner's professional experience before EP Advisory, not from an EP Advisory "
              "engagement. Client details are anonymized and shared to illustrate the kind of work our team brings.")

# ------------------------------------------------------------------ HOME
ld = {
    "@context": "https://schema.org", "@type": "ProfessionalService",
    "name": "EP Advisory", "legalName": "PP&E LLC", "url": SITE,
    "logo": SITE + "logo-mark-512.png", "image": SITE + "og-image.png",
    "email": "info@epadvisorygroup.com", "telephone": "+1-727-364-5369",
    "slogan": "Clarity for Every Decision",
    "areaServed": {"@type": "Place", "name": "Tampa Bay, Florida"},
    "founder": [{"@type": "Person", "name": n, "honorificSuffix": c} for _, n, c in PEOPLE.values()],
    "makesOffer": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": s}} for s in [
        "Bookkeeping & Accounting", "Financial Reporting & Controller Services",
        "Business Advisory, CFO Services & Cash-Flow Forecasting", "Cleanup & Special Projects",
        "Fraud Investigation Support", "Coordinated Tax Services (through an independent tax preparation partner)"]],
}
featured = [c for c in EP_CASES if c.get("featured")][:3]

home = head("EP Advisory | Bookkeeping, Reporting & CFO Advisory — Tampa Bay, FL",
            "Three partners in Tampa Bay providing bookkeeping, financial reporting, controller services, and CFO-level advisory for small and growing businesses.",
            "index.html", '<script type="application/ld+json">' + json.dumps(ld) + "</script>\n", "1.0")
home += header("index.html")
home += f"""<section class="hero-brand">
  <div class="wrap hero-brand-grid">
    <div class="hero-copy">
      <h1>Clarity for every decision.</h1>
      <p class="lead">Bookkeeping, financial reporting, and advisory for business owners who want to understand their numbers, and actually use them.</p>
      <div class="btn-row">
        <a class="btn btn-light" href="contact.html">Book a free first call</a>
        <a class="btn btn-ghost-light" href="services.html">Explore services</a>
      </div>
    </div>
    <div class="hero-visual">{hero_svg()}</div>
  </div>
  <div class="wrap hero-strip">
    <span>Accounting</span><span>Bookkeeping</span><span>Financial reporting</span><span>Advisory</span><span>Fraud examination</span>
  </div>
</section>

<section class="section statement">
  <div class="wrap">
    <h2 class="statement-line">Your books should tell you something.</h2>
    <p class="lead statement-sub">Clean books aren't the finish line. They're the starting point. The real value is what they reveal about your business, and what you do with it.</p>
    <div class="flow4">
      {flow_svg()}
      <ol>
        <li><span class="dot"></span><h3>Bookkeeping</h3><p>Accurate, reconciled, current. Every account tied out.</p></li>
        <li><span class="dot"></span><h3>Clarity</h3><p>Statements you can actually read: profit, cash, and trends in plain terms.</p></li>
        <li><span class="dot"></span><h3>Advisory</h3><p>What the numbers mean for pricing, hiring, and timing.</p></li>
        <li><span class="dot"></span><h3>Better decisions</h3><p>The confidence to plan ahead and grow on purpose.</p></li>
      </ol>
    </div>
  </div>
</section>

<section class="section band-cream">
  <div class="wrap">
    <div class="section-head">
      <h2>Start right. Grow right. Scale with confidence.</h2>
      <p>Monthly support in three levels. Each one builds on the last, so the financial side keeps pace with the business.</p>
    </div>
    <ol class="growth-row">
      <li>{growth_svg(0)}<h3>Start</h3><p>Dependable monthly books, reconciled accounts, and a clean close, without hiring in-house.</p></li>
      <li>{growth_svg(1)}<h3>Grow</h3><p>Monthly statements, KPIs, and budget-vs-actual reporting you can take to a lender or partner.</p></li>
      <li>{growth_svg(2)}<h3>Scale</h3><p>Rolling forecasts, pricing analysis, and standing strategy meetings for the bigger calls.</p></li>
    </ol>
    <p style="margin-top:36px"><a class="text-link" href="services.html#levels">Compare what's included</a></p>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="section-head">
      <h2>What we do</h2>
    </div>
    <div class="service-list with-icons">
      <a class="service-row" href="services.html#bookkeeping">{ICONS["ledger"]}<h3>Bookkeeping &amp; Accounting</h3><p>Reconciled, current books every month, the foundation everything else depends on.</p><span class="go">Details</span></a>
      <a class="service-row" href="services.html#reporting">{ICONS["report"]}<h3>Financial Reporting &amp; Controller</h3><p>Statements you'll actually read, and a close process that doesn't live in one person's head.</p><span class="go">Details</span></a>
      <a class="service-row" href="services.html#advisory">{ICONS["compass"]}<h3>Advisory, CFO &amp; Forecasting</h3><p>Cash-flow forecasting, budgets, and pricing decisions grounded in real numbers.</p><span class="go">Details</span></a>
      <a class="service-row" href="services.html#cleanup">{ICONS["refresh"]}<h3>Cleanup &amp; Special Projects</h3><p>Months or years behind, or switching systems? We get the books current and correct.</p><span class="go">Details</span></a>
      <a class="service-row" href="services.html#fraud">{ICONS["lens"]}<h3>Fraud Investigation Support</h3><p>When something doesn't add up, a Certified Fraud Examiner helps you find out why.</p><span class="go">Details</span></a>
    </div>
    <p class="aside-note">Need taxes handled too? We coordinate <a class="text-link" href="tax-services.html">tax preparation through an independent partner firm</a>, so you keep one relationship with us.</p>
  </div>
</section>

<section class="section band-forest-soft">
  <div class="wrap">
    <div class="section-head">
      <h2>Proof in the books</h2>
      <p>Recent engagements, with client details kept private.</p>
    </div>
    <div class="case-grid">
      {"".join(case_card(c) for c in featured)}
    </div>
    <p style="margin-top:32px"><a class="text-link light" href="case-studies.html">All case studies</a></p>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="section-head">
      <h2>Built for businesses with different financial realities</h2>
      <p>The businesses we work with most, not a limit on who we help.</p>
    </div>
    <ul class="industry-icons">
      <li>{ICONS["medical"]}<strong>Medical &amp; Healthcare</strong></li>
      <li>{ICONS["crane"]}<strong>Construction &amp; Trades</strong></li>
      <li>{ICONS["truck"]}<strong>Transportation &amp; Logistics</strong></li>
      <li>{ICONS["briefcase"]}<strong>Professional Services</strong></li>
      <li>{ICONS["sprout"]}<strong>Startups &amp; New Businesses</strong></li>
      <li>{ICONS["steps"]}<strong>Growing &amp; Established</strong></li>
      <li>{ICONS["heart"]}<strong>Nonprofits &amp; Clubs</strong></li>
      <li>{ICONS["play"]}<strong>Content Creators</strong></li>
    </ul>
    <p style="margin-top:32px"><a class="text-link" href="who-we-serve.html">More on who we serve</a></p>
  </div>
</section>

<section class="section band-cream">
  <div class="wrap split">
    <div class="section-head"><h2>Questions owners ask first</h2><p>Don't see yours? Ask on the first call. That's what it's for.</p></div>
    <div class="faq">
      <details><summary>Who will I work with?</summary><p>A partner leads every engagement and stays your main contact. No call centers and no rotating staff, just a direct line to someone who knows your books.</p></details>
      <details><summary>What does it cost?</summary><p>Monthly support comes in three levels, Start, Grow, and Scale. Final pricing depends on transaction volume, complexity, number of accounts, and reporting needs. After the first call you'll get a clear scope and price before any work starts.</p></details>
      <details><summary>Can you help with taxes?</summary><p>Yes, through coordination. Tax returns are prepared and signed by an independent tax preparation partner. We manage the relationship, organize your financial information, and keep the process on schedule, so you deal with one team.</p></details>
      <details><summary>My books are a mess. Is that a problem?</summary><p>Not at all. Cleanup is one of our core services. We'll get you current and correct first, then keep you there.</p></details>
      <details><summary>Do you only work with Tampa Bay businesses?</summary><p>We're based in Tampa Bay, and our work happens in the cloud, so we support businesses across Florida and beyond.</p></details>
    </div>
  </div>
</section>
"""
home += closer(with_faces=False) + footer()
write("index.html", home)

# ------------------------------------------------------------------ SERVICES
def svc(id_, title, intro, who, fixes, includes, lead_key=None, lead_note="", extra="", cases=()):
    pl = ""
    if lead_key:
        img, n, c = PEOPLE[lead_key]
        pl = f'<div class="partner-line"><img src="{img}" alt="">{lead_note or f"Led by {n}, {c}"}</div>'
    rel = ""
    live = [CASE_BY_SLUG[s] for s in cases if s in CASE_BY_SLUG]
    if live:
        rel = '<p class="related">Related: ' + ", ".join(f'<a class="text-link" href="{case_url(c)}">{e(c["title"])}</a>' for c in live) + "</p>"
    return f"""<article class="svc" id="{id_}">
  <div><h2>{title}</h2><p class="intro lead">{intro}</p>{pl}</div>
  <div><dl>
    <div><dt>Who it's for</dt><dd>{who}</dd></div>
    <div><dt>What it fixes</dt><dd>{fixes}</dd></div>
    <div><dt>What's included</dt><dd>{includes}</dd></div>
  </dl>{extra}{rel}</div>
</article>
"""

def tiers_html():
    out = []
    for t in CFG["tiers"]:
        price = f'<p class="tier-price"><span>Starting at</span> {e(t["price"])}<small>/month</small></p>' if CFG["show_prices"] else ""
        items = "".join(f'<li class="{"lead-in" if i.endswith(":") else ""}">{e(i)}</li>' for i in t["includes"])
        pop = ' tier-pop' if t.get("popular") else ""
        tag = '<span class="tier-tag">Most chosen</span>' if t.get("popular") else ""
        out.append(f'<div class="tier{pop}">{tag}<h3>{e(t["name"])}</h3>{price}<p class="tier-for">{e(t["for"])}</p><ul>{items}</ul></div>')
    cleanup = f'Starting at {e(CFG["cleanup_price"])}. ' if CFG["show_prices"] else ""
    adds = ", ".join(CFG["additional_services"])
    return f"""<section class="section band-cream" id="levels">
  <div class="wrap">
    <div class="section-head"><h2>Monthly support in three levels.</h2><p>Each level builds on the one before it, so moving up as the business grows is simple.</p></div>
    <div class="tiers">{"".join(out)}</div>
    <div class="tier-extras">
      <div><h3>Cleanup &amp; catch-up</h3><p>{cleanup}Historical cleanup, reconciliations, catch-up bookkeeping, chart-of-accounts restructuring, and QuickBooks conversions.</p></div>
      <div><h3>Also available</h3><p>{e(adds)}.</p></div>
    </div>
    <p class="small" style="margin-top:22px">{e(CFG["pricing_note"])}</p>
  </div>
</section>
"""

s = head("Services | Bookkeeping, Reporting, Controller & CFO Advisory | EP Advisory",
         "Bookkeeping, financial reporting and controller services, CFO advisory and cash-flow forecasting, cleanup projects, fraud investigation support, and coordinated tax services.",
         "services.html", priority="0.9")
s += header("services.html")
s += """<section class="page-head"><div class="wrap">
  <p class="crumbs"><a href="index.html">Home</a> / Services</p>
  <h1>One team that can take the whole financial function off your plate.</h1>
  <p class="lead">Every engagement starts with a clear scope and grows only when your business needs it to.</p>
</div></section>
"""
s += tiers_html()
s += '<section class="section--tight"><div class="wrap">\n'
s += svc("bookkeeping", "Bookkeeping &amp; Accounting",
         "Accurate, current books every month, the foundation everything else depends on.",
         "Businesses that need dependable books without hiring in-house, and owners who are done reconciling accounts at midnight.",
         "Books that are behind, inconsistent categorization, unreconciled accounts, and statements you can't trust when you need them.",
         "Monthly categorization, bank and credit card reconciliations, payables and receivables tracking, general ledger maintenance, and a clean month-end close in QuickBooks Online.")
s += svc("reporting", "Financial Reporting &amp; Controller",
         "Reporting and oversight that keep your numbers reliable and make them something you'll actually read.",
         "Businesses with clean books that now need to use them for planning, for a lender, for a board, or to run with more confidence.",
         "Reports nobody reads, no visibility into what drives margin, and a close that depends on one person remembering every step.",
         "GAAP-based monthly financial statements, KPI and budget-vs-actual reporting, a managed close with review checkpoints, and internal-control improvements. Independent quarterly reviews are available too.",
         cases=("construction-quarterly-review", "wealth-management-reporting-correction"))
s += svc("advisory", "Advisory, CFO &amp; Forecasting",
         "Cash-flow forecasting, budgeting, and financial planning that turn your reporting into decisions.",
         "Owners with solid reporting who want a financial partner in the room for pricing, growth, and cash-flow decisions.",
         "Growth decisions made on gut feel, pricing that doesn't reflect true margin, and no clear read on whether you can afford the next move.",
         "Rolling cash-flow and financial forecasts, budgets, profitability and pricing analysis, scenario and growth modeling, and standing strategy meetings with a partner.")
s += svc("cleanup", "Cleanup &amp; Special Projects",
         "One-time work to get your books current, correct, and ready for whatever comes next.",
         "Businesses that have fallen behind, are switching accounting systems, or are heading into a sale, loan, or other transition.",
         "Months or years of unreconciled transactions, a chart of accounts that no longer makes sense, and multi-entity records that don't agree.",
         "Catch-up bookkeeping, reconciliations, chart-of-accounts redesign, QuickBooks setup and conversions, and a hand-off into ongoing monthly work if you want it.",
         cases=("trucking-logistics-cleanup", "landscaping-nursery-conversion", "law-firm-accounting-remediation"))
s += svc("fraud", "Fraud Investigation Support",
         "When something in the numbers doesn't add up, we help you find out why.",
         "Owners and boards facing an unexplained discrepancy, a suspicious pattern in transactions, or a concern about how money moves through the organization.",
         "Missing funds, unexplained variances, unusual payments, and weak internal controls that leave an organization exposed.",
         "A careful review of financial records, transactions, and internal processes, led by a Certified Fraud Examiner, with a written findings report and recommendations to tighten controls.",
         "anthony", "Led by Anthony Palermiti, CFE",
         extra='<p class="callout" style="margin-top:22px">This is a financial records review service, not a law-enforcement or legal service. Where a matter needs legal action or law enforcement, we\'ll help you understand what we found and refer you to the right professionals.</p>',
         cases=("nonprofit-financial-review",))
s += """<article class="svc svc-quiet" id="tax">
  <div><h2>Coordinated Tax Services</h2></div>
  <div><p class="lead">Through our relationship with an established, independent tax preparation partner, we coordinate the tax process while keeping your accounting and financial information organized. You keep one relationship with us.</p>
  <p style="margin-top:18px"><a class="text-link" href="tax-services.html">How coordinated tax services work</a></p></div>
</article>
</div></section>
"""
s += closer() + footer()
write("services.html", s)

# ------------------------------------------------------------------ TAX
t = head("Coordinated Tax Services | EP Advisory, Tampa Bay",
         "EP Advisory coordinates tax preparation through an established, independent tax preparation partner, while you keep one relationship with us.",
         "tax-services.html", priority="0.6")
t += header("tax-services.html")
t += f"""<section class="page-head"><div class="wrap">
  <p class="crumbs"><a href="index.html">Home</a> / <a href="services.html">Services</a> / Coordinated Tax Services</p>
  <h1>Coordinated tax services.</h1>
  <p class="lead">Tax obligations are an important part of your financial picture. Through our relationship with an established tax preparation partner, EP Advisory helps coordinate the tax process while keeping your accounting and financial information organized.</p>
  <p class="lead" style="margin-top:14px">You keep a consistent relationship with us while getting specialized tax preparation support from our partner firm.</p>
</div></section>

<section class="section band-cream">
  <div class="wrap">
    <div class="section-head"><h2>Who does what.</h2><p>Each part of the work is handled by the right people, and you never have to manage two firms.</p></div>
    <div class="flow">
      <div class="flow-node"><h3>You</h3><p>Share what's needed when we ask, and work with one familiar team all year.</p></div>
      <div class="flow-link">{ARROW}</div>
      <div class="flow-node is-us"><h3>EP Advisory</h3><p>Owns the relationship, organizes your financial information, and coordinates timelines and communication.</p></div>
      <div class="flow-link">{ARROW}</div>
      <div class="flow-node"><h3>Tax partner</h3><p>An independent firm that prepares, reviews, and signs your returns and provides technical tax guidance.</p></div>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap roles">
    <div>
      <h2>What EP Advisory handles</h2>
      <ul class="checklist">
        <li>Managing your client relationship from start to finish</li>
        <li>Identifying your tax preparation needs</li>
        <li>Coordinating onboarding with the tax partner</li>
        <li>Gathering and organizing relevant financial information</li>
        <li>Keeping you informed on timelines and anything outstanding</li>
        <li>Coordinating communication between you and the tax firm</li>
      </ul>
    </div>
    <div>
      <h2>What our tax partner handles</h2>
      <ul class="checklist">
        <li>Tax return preparation</li>
        <li>The technical tax preparation and review process</li>
        <li>Tax-related technical guidance</li>
        <li>Preparing and signing applicable tax returns</li>
        <li>Responsibility for the tax engagement and its professional obligations</li>
      </ul>
    </div>
  </div>
</section>

<section class="section band-cream">
  <div class="wrap narrow">
    <h2>Why we work this way.</h2>
    <p class="lead" style="margin-top:18px">Our focus is accounting, financial reporting, controller-level work, and advisory. Partnering with a firm that specializes in tax lets your returns get specialist attention, while your books, your reporting, and your day-to-day questions stay with the team that already knows your business.</p>
    <p class="small" style="margin-top:22px">Tax preparation is performed by an independent tax preparation firm, not by EP Advisory. EP Advisory does not prepare, sign, or review tax returns. Details of the arrangement, including any fees between the firms, are provided in writing before an engagement begins.</p>
    <div class="btn-row" style="margin-top:30px"><a class="btn btn-primary" href="contact.html">Ask about coordinated tax services</a></div>
  </div>
</section>
"""
t += closer() + footer()
write("tax-services.html", t)

# ------------------------------------------------------------------ CASE STUDIES
cs = head("Case Studies | EP Advisory",
          "How EP Advisory has helped businesses and nonprofits get their books current, find discrepancies, and strengthen financial oversight.",
          "case-studies.html", priority="0.8")
cs += header("case-studies.html")
cs += f"""<section class="page-head"><div class="wrap">
  <p class="crumbs"><a href="index.html">Home</a> / Case Studies</p>
  <h1>What the work looks like in practice.</h1>
  <p class="lead">Real engagements, with client names and identifying details kept private. Each one follows the same shape: the challenge, the work, the outcome, and what other owners can take from it.</p>
</div></section>
<section class="section--tight" style="padding-top:0"><div class="wrap">
  <h2 class="group-title">Client stories</h2>
  <div class="case-grid">{"".join(case_card(c) for c in EP_CASES)}</div>
</div></section>
"""
if PRIOR_CASES:
    cs += f"""<section class="section band-cream"><div class="wrap">
  <div class="section-head"><h2>From our partners' professional experience.</h2><p>{e(PRIOR_NOTE.replace("This example comes", "These examples come").replace("an EP Advisory engagement", "EP Advisory engagements"))}</p></div>
  <div class="case-grid">{"".join(case_card(c) for c in PRIOR_CASES)}</div>
</div></section>
"""
cs += closer() + footer()
write("case-studies.html", cs)

for i, c in enumerate(CASES):
    facts = {"Industry": c["industry"], **c.get("facts", {})}
    facts_html = "".join(f"<div><dt>{e(k)}</dt><dd>{e(v)}</dd></div>" for k, v in facts.items())
    figs = "".join(f'<div class="fig"><span class="fig-value">{e(f["value"])}</span><span class="fig-label">{e(f["label"])}</span></div>' for f in c["figures"])
    issues = ""
    if c.get("issues"):
        issues = '<ul class="issues">' + "".join(f"<li><h3>{e(x['title'])}</h3><p>{e(x['text'])}</p></li>" for x in c["issues"]) + "</ul>"
    work = "".join(f"<li>{e(w)}</li>" for w in c["work"])
    note = f'<p class="callout callout-prior">{e(PRIOR_NOTE)}</p>' if c["type"] == "prior" else ""
    rest = [o for o in CASES if o["slug"] != c["slug"]]
    others = ([o for o in rest if o["type"] == c["type"]] + [o for o in rest if o["type"] != c["type"]])[:3]
    p = head(f"{c['title']} | Case Study | EP Advisory", c["summary"], case_url(c), priority="0.6")
    p += header("case-studies.html")
    p += f"""<section class="page-head case-head"><div class="wrap">
  <p class="crumbs"><a href="index.html">Home</a> / <a href="case-studies.html">Case Studies</a> / {e(c['title'])}</p>
  {badge(c)}
  <h1>{e(c['title'])}</h1>
  <p class="lead">{e(c['summary'])}</p>
  <dl class="facts-row">{facts_html}</dl>
  {note}
</div></section>
<section class="figures-band"><div class="wrap figures">{figs}</div></section>
<section class="section--tight"><div class="wrap case-body">
  <article>
    <h2>The challenge</h2><p class="lead">{e(c['challenge'])}</p>{issues}
    <h2>The work performed</h2><ul class="checklist">{work}</ul>
    <h2>The outcome</h2><p class="lead">{e(c['outcome'])}</p>
  </article>
</div></section>
<section class="section band-cream"><div class="wrap narrow">
  <p class="kicker">Key takeaway</p>
  <blockquote class="takeaway">{e(c['takeaway'])}</blockquote>
</div></section>
<section class="section"><div class="wrap">
  <div class="section-head"><h2>More case studies</h2></div>
  <div class="case-grid">{"".join(case_card(o) for o in others)}</div>
  <p style="margin-top:32px"><a class="text-link" href="case-studies.html">All case studies</a></p>
</div></section>
"""
    p += closer() + footer()
    write(case_url(c), p)

# ------------------------------------------------------------------ WHO WE SERVE
IND = [
 ("Medical &amp; Healthcare", "Financial clarity for practices built around patient care.", [
   ("Practice profitability", "See what the practice actually earns after overhead and staffing."),
   ("Cash flow &amp; staffing costs", "Visibility into the largest and most variable lines in the practice."),
   ("Owner-level reporting", "Reporting built for the person running the practice, not a hospital finance office."),
   ("Growth &amp; new providers", "Modeling for adding a provider, a location, or a service line.")], []),
 ("Construction &amp; Trades", "Financial insight for businesses built project by project.", [
   ("Job profitability", "Know which jobs actually make money, not just which ones closed."),
   ("WIP &amp; project visibility", "Work-in-process schedules, draws, payables, and cost tracking against budget."),
   ("Reliable books", "Reconciled accounts that hold up for bonding, lending, or bidding."),
   ("Owner reporting", "Plain-language numbers behind every bid, hire, and equipment decision.")],
   ["construction-quarterly-review", "landscaping-nursery-conversion"]),
 ("Transportation &amp; Logistics", "Books that keep up with fleets, loans, and related companies.", [
   ("Asset &amp; loan accounting", "Trucks, equipment loans, and depreciation recorded correctly."),
   ("Multi-entity books", "Intercompany activity that ties out across every company."),
   ("Cash flow", "A clear view of cash across fuel, payroll, and loan payments."),
   ("Catch-up", "Years of backlog brought current, then kept that way.")],
   ["trucking-logistics-cleanup"]),
 ("Professional Services", "Financial support for expertise-driven firms.", [
   ("Profitability", "True margin after time, overhead, and subcontractors."),
   ("Client economics", "See which clients and engagements are worth keeping."),
   ("Trust &amp; client funds", "Careful reconciliation where client money is involved."),
   ("Growth planning", "Model what adding staff or a service line really costs.")],
   ["law-firm-accounting-remediation", "wealth-management-reporting-correction"]),
 ("Startups &amp; New Businesses", "Build the financial foundation right from the beginning.", [
   ("Accounting setup", "QuickBooks and a chart of accounts built for how the business runs."),
   ("Repeatable process", "A monthly routine from month one, not a scramble later."),
   ("Early reporting", "Understand the numbers while decisions are still easy to change."),
   ("Runway planning", "Know what runway looks like before it becomes a surprise.")], []),
 ("Growing &amp; Established Businesses", "Financial infrastructure that grows with the business.", [
   ("Scaling systems", "Processes that still work when transaction volume triples."),
   ("Forecasting", "A forward-looking view so growth decisions aren't made blind."),
   ("Better reporting", "Built for the business you're becoming, not the one you started."),
   ("Decision support", "Reporting and controls that make bigger decisions easier.")], []),
 ("Nonprofits &amp; Clubs", "Clear reporting and oversight for mission-driven organizations.", [
   ("Board-ready statements", "Accurate reporting for board meetings and funder reviews."),
   ("Independent reviews", "A fresh look at past records when leadership has concerns."),
   ("Controls", "Processes that protect the organization and satisfy funders."),
   ("Leadership support", "A financial partner your director and board can rely on.")],
   ["nonprofit-financial-review"]),
 ("Content Creators &amp; Influencers", "Structure for income from platforms, brand deals, and payouts.", [
   ("Multi-platform income", "Ad revenue, sponsorships, and payouts in one clear picture."),
   ("Business structure", "The right setup as personal and business income separate."),
   ("Irregular cash", "Plan around deal-driven income instead of a steady paycheck."),
   ("Expense tracking", "Equipment, travel, and software categorized correctly.")], []),
]
w = head("Who We Serve | Construction, Healthcare, Professional Services & More | EP Advisory",
         "Bookkeeping, reporting, and advisory for healthcare practices, contractors, logistics companies, professional services firms, startups, nonprofits, and creators.",
         "who-we-serve.html", priority="0.8")
w += header("who-we-serve.html")
w += """<section class="page-head"><div class="wrap">
  <p class="crumbs"><a href="index.html">Home</a> / Who We Serve</p>
  <h1>Built for businesses with different financial realities.</h1>
  <p class="lead">These are the businesses we work with most, not a limit on who we help.</p>
</div></section>
<section class="section--tight" style="padding-top:0"><div class="wrap">
"""
for name, line, items, rel in IND:
    dl = "".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in items)
    live = [CASE_BY_SLUG[r] for r in rel if r in CASE_BY_SLUG]
    rel_html = ""
    if live:
        rel_html = '<p class="related">Case study: ' + ", ".join(f'<a class="text-link" href="{case_url(c)}">{e(c["title"])}</a>' for c in live) + "</p>"
    w += f'<article class="svc"><div><h2>{name}</h2><p class="intro lead">{line}</p>{rel_html}</div><div><dl>{dl}</dl></div></article>\n'
w += """<article class="svc"><div><h2>Don't see your industry?</h2></div><div><p class="lead">That's fine. What matters is that you're ready for real financial guidance, not just a place to send receipts. <a class="text-link" href="contact.html">Tell us about your business.</a></p></div></article>
</div></section>
""" + closer() + footer()
write("who-we-serve.html", w)

# ------------------------------------------------------------------ ABOUT
def partner(key, role, facts, edu, paras, outside, quote, focus):
    img, name, cred = PEOPLE[key]
    fl = "".join(f"<li>{x}</li>" for x in facts)
    ps = "".join(f"<p>{x}</p>" for x in paras)
    return f"""<article class="partner">
    <img src="{img}" alt="{name}, {cred}" width="480" height="480">
    <div>
      <h3>{name}, {cred}</h3><span class="role">{role}</span>
      <ul class="facts">{fl}</ul>
      {ps}
      <dl class="edu"><div><dt>Education</dt><dd>{edu}</dd></div><div><dt>Focus</dt><dd>{focus}</dd></div></dl>
      <details><summary>Outside of work</summary><p>{outside}</p></details>
      <blockquote>{quote}</blockquote>
    </div>
  </article>
"""

a = head("About the Partners | EP Advisory, Tampa Bay",
         "Meet Tyler Palermiti, CPA, Anthony Palermiti, CFE, and Charles Eggleston, MBA, the three partners behind EP Advisory in Tampa Bay.",
         "about.html", priority="0.7")
a += header("about.html")
a += """<section class="page-head"><div class="wrap">
  <p class="crumbs"><a href="index.html">Home</a> / About</p>
  <h1>Built on relationships, backed by experience.</h1>
  <p class="lead">EP Advisory brings together accounting, advisory, and investigative experience to help owners gain confidence in their financials. Strong service starts with understanding the people behind each business, not just the numbers on a page.</p>
</div></section>
<section class="section--tight" style="padding-top:0">
  <div class="wrap">
    <div class="letter">
      <p class="salute">To the business owner reading this,</p>
      <p>Charles grew up watching two CPA parents run their own business, with the long hours and the pride that came with it. Tyler spent years in public accounting and saw how often owners only heard from their accountant when a deadline was close. Anthony came from the Air Force and investigative work, where the details are what protect people.</p>
      <p>We started EP Advisory because we wanted to be the kind of firm we'd want for our own families' businesses. That means picking up the phone and explaining the numbers in plain English. It means telling you early when something doesn't look right.</p>
      <p>You shouldn't need to build an accounting department to get good financial leadership. You just need people who know your books and care how the story ends.</p>
      <div class="signoff">
        <div><img src="tyler-palermiti.jpg" alt=""><span><span class="sig">Tyler</span><span class="cred">Tyler Palermiti, CPA</span></span></div>
        <div><img src="anthony-palermiti.jpg" alt=""><span><span class="sig">Anthony</span><span class="cred">Anthony Palermiti, CFE</span></span></div>
        <div><img src="charles-eggleston.jpg" alt=""><span><span class="sig">Charles</span><span class="cred">Charles Eggleston, MBA</span></span></div>
      </div>
    </div>
  </div>
</section>
<section class="section--tight"><div class="wrap">
"""
a += partner("tyler", "Partner, Accounting &amp; Advisory", ["CPA", "Public accounting background", "Former college quarterback"],
             "McDaniel College",
             ["Tyler played quarterback at McDaniel College, where he learned discipline, leadership, and what it takes to work toward a common goal. He built his career in public accounting across outsourced accounting, financial reporting, client advisory, and audits, working directly with business owners.",
              "He helped start EP Advisory to build a firm that feels more personal, more accessible, and more involved than the traditional accounting experience. He helps owners understand their financial statements, interpret performance, and make informed decisions about what's next."],
             "Tyler enjoys staying active, following sports, traveling, and time with friends and family. He takes the work seriously, but doesn't believe business has to be stuffy.",
             "Work hard. Have fun. Build something worth being proud of.",
             "Financial reporting, advisory, leadership")
a += partner("anthony", "Partner, Fraud &amp; Controls", ["Certified Fraud Examiner", "Air Force veteran", "Law-enforcement professional"],
             "University of South Florida (undergraduate); West Virginia University (MS, Forensic &amp; Fraud Examination)",
             ["Anthony is a founder of EP Advisory and leads the firm's fraud, forensic, and internal-controls practice. He's an Air Force veteran and law-enforcement professional with a master's degree in Forensic and Fraud Examination.",
              "He brings an investigative, risk-focused mindset to financial analysis and internal-control assessments, helping owners strengthen their processes, assess risk, and protect what they've worked to build."],
             "Anthony is a husband and father of two boys. He's building EP Advisory around service, integrity, disciplined work, and clear decision-making.",
             "The integrity of the upright guides them. (Proverbs 11:3)",
             "Integrity, risk awareness, internal controls")
a += partner("charles", "Partner, Accounting &amp; Advisory", ["MBA", "Raised in a family of CPA business owners"],
             "Longwood University (undergraduate and MBA)",
             ["Charles grew up in Virginia with two parents who are both CPAs and owned their own business, so he had a front-row seat to the long hours, the relationships, and the pride of building something.",
              "He helped build EP Advisory around a more personal, accessible client experience. He builds lasting client relationships, helping owners understand their businesses and make confident decisions for long-term growth."],
             "Charles enjoys staying active, working out, meeting new people, and giving back to his community.",
             "Strong businesses are built on strong relationships. That's where we start.",
             "Client service, business insight, growth")
a += """</div></section>

<section class="section band-cream">
  <div class="wrap">
    <div class="section-head"><h2>The standards behind our work.</h2></div>
    <ul class="principles">
      <li><h3>CPA-level care</h3><p>Financials built on GAAP-based reporting, not shortcuts, with the rigor a lender or tax preparer expects to inherit.</p></li>
      <li><h3>Veteran-led discipline</h3><p>The accountability and follow-through you'd want from anyone handling your numbers: steady, on schedule, no excuses.</p></li>
      <li><h3>Built around owners</h3><p>Our processes fit how businesses actually operate, not what's easiest for us to deliver.</p></li>
      <li><h3>Straightforward about scope</h3><p>We don't perform audits or prepare tax returns. Tax preparation is handled by an independent partner firm, and we coordinate it for you.</p></li>
    </ul>
    <p style="margin-top:32px"><a class="text-link" href="case-studies.html">See our case studies</a></p>
  </div>
</section>
""" + closer() + footer()
write("about.html", a)

# ------------------------------------------------------------------ HOW WE WORK
h = head("How We Work | EP Advisory", "What happens from the first call to an ongoing partnership with EP Advisory.", "how-we-work.html", priority="0.5")
h += header("how-we-work.html")
h += """<section class="page-head"><div class="wrap">
  <p class="crumbs"><a href="index.html">Home</a> / How We Work</p>
  <h1>A clear path from first call to ongoing partnership.</h1>
  <p class="lead">No black box. Here's what happens when you start working with us.</p>
</div></section>
<section class="section--tight" style="padding-top:0"><div class="wrap narrow">
  <ol class="steps">
    <li><div><h3>Understand</h3><p>A partner learns the business: your goals, your current accounting setup, and where things are breaking down. It's a conversation, not an audit.</p></div></li>
    <li><div><h3>Organize</h3><p>We clean up the books and set up reliable processes: a chart of accounts that makes sense, reconciled accounts, and a repeatable monthly close.</p></div></li>
    <li><div><h3>Report</h3><p>You get accurate, timely, readable reporting on a set schedule, formatted for how you actually use it.</p></div></li>
    <li><div><h3>Advise</h3><p>With solid reporting in place, we turn the numbers into decisions on pricing, hiring, timing, and cash, and coordinate tax services with our partner firm when you need them.</p></div></li>
    <li><div><h3>Grow</h3><p>As the business grows, the support grows with it, from Start to Grow to Scale, whenever you're ready.</p></div></li>
  </ol>
</div></section>
""" + closer() + footer()
write("how-we-work.html", h)

# ------------------------------------------------------------------ CONTACT
def sel(id_, name, label, opts):
    o = "".join(f"<option>{x}</option>" for x in opts)
    return f'<div class="form-field"><label for="{id_}">{label}</label><select id="{id_}" name="{name}"><option value="">Select one</option>{o}</select></div>'

c = head("Contact | Book a Call with a Partner | EP Advisory",
         "Book a free first call with an EP Advisory partner. We reply within one business day. (727) 364-5369, info@epadvisorygroup.com",
         "contact.html", priority="0.8")
c += header("contact.html")
c += f"""<section class="page-head" style="padding-bottom:40px"><div class="wrap">
  <p class="crumbs"><a href="index.html">Home</a> / Contact</p>
  <h1>Book a call with a partner.</h1>
  <p class="lead">This is a conversation, not an application. Tell us a little about your business and we'll reply within one business day to find a time.</p>
</div></section>
<section class="section--tight" style="padding-top:0"><div class="wrap contact-grid">
  <div class="contact-info">
    <p>The first call is free and no-pressure. We'll ask about your business and your books, and tell you honestly whether and how we can help.</p>
    <dl>
      <div><dt>Phone</dt><dd><a href="tel:+17273645369">(727) 364-5369</a></dd></div>
      <div><dt>Email</dt><dd><a href="mailto:info@epadvisorygroup.com">info@epadvisorygroup.com</a></dd></div>
      <div><dt>Based in</dt><dd>Tampa Bay, Florida, working with clients nationwide</dd></div>
    </dl>
    <div class="who-reads">
      {faces("tyler", "anthony", "charles")}
      <p>Your message goes straight to Tyler, Anthony, and Charles. One of us will be the one who calls you back.</p>
    </div>
  </div>
  <div class="form-card">
    <form id="contact-form" action="https://formspree.io/f/xjybwdwq" method="POST">
      <div class="form-grid">
        <div class="form-field"><label for="name">Name</label><input type="text" id="name" name="name" autocomplete="name" required></div>
        <div class="form-field"><label for="business_name">Business name</label><input type="text" id="business_name" name="business_name" autocomplete="organization"></div>
        <div class="form-field"><label for="email">Email</label><input type="email" id="email" name="email" autocomplete="email" required></div>
        <div class="form-field"><label for="phone">Phone <span class="opt">(optional)</span></label><input type="tel" id="phone" name="phone" autocomplete="tel"></div>
        {sel("service", "service_interest", "What do you need most?", ["Monthly bookkeeping &amp; accounting", "Financial reporting / controller", "Advisory, CFO &amp; forecasting", "Cleanup / catch-up", "Fraud investigation support", "Coordinated tax services", "Not sure yet"])}
        {sel("industry", "industry", "Industry", ["Medical &amp; Healthcare", "Construction &amp; Trades", "Transportation &amp; Logistics", "Professional Services", "Startup / New Business", "Growing / Established Business", "Nonprofit", "Content Creator / Influencer", "Other"])}
        {sel("stage", "business_stage", "Business stage", ["Starting", "Growing", "Established", "Not sure"])}
        {sel("employees", "employee_count", "Number of employees", ["Just me", "2 – 10", "11 – 25", "26 – 50", "50+"])}
        {sel("revenue", "revenue_range", "Annual revenue", ["Under $250K", "$250K – $1M", "$1M – $5M", "$5M – $10M", "$10M+"])}
        {sel("books_current", "books_current", "Are your books current?", ["Yes, fully current", "Mostly, a little behind", "No, significantly behind", "Not sure"])}
        <div class="form-field"><label for="software">Accounting software <span class="opt">(optional)</span></label><input type="text" id="software" name="accounting_software" placeholder="e.g. QuickBooks Online"></div>
        {sel("timeline", "timeline", "When do you want to start?", ["Right away", "Within a month", "1 – 3 months", "Just exploring"])}
        <div class="form-field full"><label for="details">Anything we should know?</label><textarea id="details" name="details" rows="4"></textarea></div>
      </div>
      <button class="btn btn-primary" type="submit">Send to the partners</button>
      <p id="form-status" role="status" aria-live="polite" class="form-note"></p>
      <p class="form-note">We'll never share your information.</p>
    </form>
    <div class="form-success" role="status" aria-live="polite">
      <h3>Thanks, your message is with the partners.</h3>
      <p>One of us will reply within one business day to set up a time to talk.</p>
    </div>
  </div>
</div></section>
""" + footer()
write("contact.html", c)

# ------------------------------------------------------------------ INSIGHTS (only when articles exist)
if INSIGHTS:
    arts = sorted(INSIGHTS, key=lambda a: a["date"], reverse=True)
    rows = "".join(f'<a class="service-row" href="insight-{e(a["slug"])}.html"><h3>{e(a["title"])}</h3><p>{e(a["summary"])}</p><span class="go">{e(a["date"])}</span></a>' for a in arts)
    ip = head("Insights | EP Advisory", "Practical notes on bookkeeping, reporting, cash flow, and financial decisions from the EP Advisory partners.", "insights.html", priority="0.6")
    ip += header("insights.html")
    ip += f'<section class="page-head"><div class="wrap"><p class="crumbs"><a href="index.html">Home</a> / Insights</p><h1>Insights</h1><p class="lead">Practical notes for owners on the numbers behind their decisions.</p></div></section><section class="section--tight" style="padding-top:0"><div class="wrap"><div class="service-list">{rows}</div></div></section>'
    write("insights.html", ip + closer() + footer())
    for a in arts:
        img, name, cred = PEOPLE.get(a.get("author", "tyler"))
        body = "".join(f"<p>{para}</p>" for para in a["body"])
        ap = head(f'{a["title"]} | EP Advisory', a["summary"], f'insight-{a["slug"]}.html', priority="0.5")
        ap += header("insights.html")
        ap += f'<section class="page-head"><div class="wrap narrow"><p class="crumbs"><a href="index.html">Home</a> / <a href="insights.html">Insights</a></p><h1>{e(a["title"])}</h1><div class="partner-line"><img src="{img}" alt="">{name}, {cred} &middot; {e(a["date"])}</div></div></section><section class="section--tight" style="padding-top:0"><div class="wrap narrow article">{body}</div></section>'
        write(f'insight-{a["slug"]}.html', ap + closer() + footer())

# ------------------------------------------------------------------ SITEMAP
urls = "".join(
    f"  <url>\n    <loc>{SITE}{'' if p == 'index.html' else p}</loc>\n    <changefreq>monthly</changefreq>\n    <priority>{pr}</priority>\n  </url>\n"
    for p, pr in PAGES)
write("sitemap.xml", f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n')
print(f"built {len(PAGES)} pages ({len(CASES)} case studies)")
