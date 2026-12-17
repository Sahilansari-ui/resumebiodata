import os
import html
from datetime import datetime, timezone

BASE_URL = "https://sahilansari-ui.github.io/resumebiodata"
NOTEPRESS_URL = "https://sahilansari-ui.github.io/notepress/"
RESIZER_URL = "https://sahilansari-ui.github.io/sarkariphotoresizer/"
BRAND_NAME = "Reb ToolBox"
TELEGRAM_CHANNEL_URL = "https://t.me/rebtoolbox_in"

AD_CODE = """
<script async fetchpriority="high" data-cfasync="false" src="https://bauval.org/21/92cb693e2ae158b574c618b404f75177"></script>
<div id="container-92cb693e2ae158b574c618b404f75177"></div>
"""

# 15 Indian Resume Topics + 15 Marriage Biodata Topics = 30 SEO Pages
TOPICS = [
    ("fresher-resume-maker-free-no-watermark", "Free Fresher Resume Maker 2027 (Zero Watermark)", "JOB RESUME", "1-Page Clean A4 PDF", "3 ATS & Modern Templates", "Build a job-ready Indian fresher resume in 2 minutes on your phone with zero login or fees."),
    ("10th-pass-resume-format-pdf-download", "10th Pass Job Resume Format & PDF Maker 2027", "10TH PASS CV", "Simple 1-Page Format", "Hindi & English Friendly", "Create a neat, honest 10th pass job resume for office, delivery, retail and factory jobs."),
    ("12th-pass-fresher-resume-builder-free", "12th Pass Fresher Resume Builder Online 2027", "12TH PASS CV", "Clean Education Layout", "Instant Free Download", "Make a clean 12th pass resume for BPO, data entry, sales and back-office vacancies."),
    ("iti-electrician-fitter-resume-maker-free", "ITI Electrician & Fitter Resume Format Maker 2027", "ITI RESUME", "Trade & Workshop Ready", "Zero Watermark PDF", "Create an ITI diploma resume highlighting trade skills, apprenticeship and wiring experience."),
    ("diploma-engineering-fresher-resume-pdf", "Diploma Engineering Fresher Resume Maker 2027", "DIPLOMA CV", "Technical Skills Grid", "ATS Clean Layout", "Build a sharp Electrical, Mechanical or Civil Diploma resume for SIDCUL and MNC interviews."),
    ("data-entry-operator-resume-format-free", "Data Entry & Computer Operator Resume Maker 2027", "DATA ENTRY", "Typing & Excel Section", "1-Click A4 PDF", "Highlight MS Excel, Hindi/English typing speed and Tally skills on a crisp 1-page resume."),
    ("office-assistant-back-office-resume-maker", "Office Assistant & Back Office Resume Maker 2027", "OFFICE JOB", "Professional Blue Theme", "No Login Required", "Format a confident office executive and admin assistant CV free inside Chrome."),
    ("bcom-tally-accountant-resume-format-pdf", "B.Com & Tally Accountant Resume Builder 2027", "ACCOUNTS CV", "GST & Tally Highlight", "Clean Classic Style", "Build an accounting and billing resume for B.Com graduates and Tally Prime operators."),
    ("sales-marketing-executive-resume-maker", "Sales & Marketing Executive Resume Maker 2027", "SALES CV", "Target & Skills Ready", "Modern Sidebar Design", "Create an impressive field sales, retail store or telecaller resume in 2 minutes."),
    ("btech-bca-fresher-ats-resume-builder", "B.Tech & BCA Fresher ATS Resume Maker 2027", "TECH FRESHER", "ATS-Friendly Layout", "Zero Fees & Watermark", "Make a clean ATS-friendly software and IT fresher resume without paying Zety or Canva."),
    ("teacher-school-tutor-resume-format-free", "School Teacher & Tutor Resume Maker Free 2027", "TEACHING CV", "Qualification First", "Neat Printable A4", "Create a clean B.Ed, D.El.Ed, CTET or private school teacher CV with photo option."),
    ("nurse-pharma-medical-resume-maker-free", "Pharma, Lab Tech & Nursing Resume Maker 2027", "PHARMA / MED", "Clean Structured CV", "100% Browser Private", "Build a D.Pharm, B.Pharm, QA/QC or staff nurse resume for hospital and pharma companies."),
    ("warehouse-supervisor-storekeeper-resume", "Warehouse, Storekeeper & Dispatch Resume 2027", "LOGISTICS CV", "Inventory & Ops Focus", "Instant PDF Export", "Make a clear resume for weighbridge operator, dispatch, billing and warehouse roles."),
    ("hotel-management-receptionist-cv-maker", "Hotel & Receptionist Resume Format Maker 2027", "HOSPITALITY", "Photo-Ready Header", "Free A4 Download", "Create a smart front-desk, receptionist or hospitality resume right from your mobile."),
    ("simple-indian-job-biodata-pdf-maker", "Simple Indian Job Biodata Format PDF Maker 2027", "JOB BIODATA", "Classic Indian Layout", "No Signup Needed", "Make a traditional 1-page Indian job biodata with father name, DOB and declaration."),
    ("hindu-marriage-biodata-maker-free-pdf", "Hindu Marriage Biodata Maker 2027 (Free PDF)", "SHAADI BIODATA", "Shree Ganeshaya Header", "Royal Gold & Rose Frames", "Create a beautiful Hindu marriage biodata with photo for WhatsApp sharing — zero watermark."),
    ("muslim-marriage-biodata-format-maker-free", "Muslim Marriage Biodata Maker 2027 (Free PDF)", "NIKAH BIODATA", "Bismillah Header Option", "Clean Royal & Teal Style", "Make an elegant Muslim shaadi biodata PDF with family and contact details privately."),
    ("sikh-punjabi-marriage-biodata-maker-free", "Sikh & Punjabi Marriage Biodata Maker 2027", "SIKH BIODATA", "Ik Onkar Header Option", "Classy Border Templates", "Design a neat Punjabi marriage biodata for boy or girl in 2 minutes — 100% free."),
    ("marriage-biodata-format-for-boy-pdf-free", "Marriage Biodata Maker for Boy 2027 (Free PDF)", "GROOM BIODATA", "Job & Family Sections", "Instant WhatsApp PDF", "Prepare a clean, respectful shaadi biodata for boy with height, job and parents info."),
    ("marriage-biodata-format-for-girl-pdf-free", "Marriage Biodata Maker for Girl 2027 (Free PDF)", "BRIDE BIODATA", "Soft Rose & Gold Themes", "100% Private Tool", "Create an elegant marriage biodata for girl without uploading personal photos to any server."),
    ("simple-modern-marriage-biodata-pdf-free", "Simple Modern Marriage Biodata Maker Free 2027", "MODERN BIODATA", "Minimal Teal Frame", "No Watermark PDF", "Clean contemporary matrimonial biodata format without heavy clutter or paid locks."),
    ("whatsapp-marriage-biodata-pdf-maker-free", "WhatsApp Marriage Biodata PDF Maker 2027", "WHATSAPP READY", "Mobile-Crisp A4 PDF", "Share in 1 Tap", "Create a lightweight, crystal-clear marriage biodata PDF ready to send on WhatsApp."),
    ("royal-gold-frame-shaadi-biodata-maker", "Royal Gold Frame Shaadi Biodata Maker 2027", "ROYAL DESIGN", "Double Gold Border", "Classic Serif Title", "Make a premium traditional gold-bordered shaadi biodata completely free on phone."),
    ("marriage-biodata-with-photo-free-maker", "Marriage Biodata with Photo Maker Free 2027", "PHOTO BIODATA", "Balanced Photo Slot", "Stays On Your Device", "Add a crisp portrait photo to your shaadi biodata — photo never leaves your phone."),
    ("private-job-groom-marriage-biodata-format", "Private Job & Engineer Marriage Biodata 2027", "ENGINEER BIODATA", "Education & Role Focus", "Clean Professional Look", "Ready-to-fill matrimonial biodata layout for corporate, IT and private sector professionals."),
    ("govt-job-marriage-biodata-format-maker", "Government Employee Marriage Biodata Maker 2027", "GOVT JOB BIODATA", "Respectful Classic Grid", "Free Instant Download", "Create a dignified, well-structured marriage biodata for government job holders."),
    ("business-family-marriage-biodata-maker", "Business Family Marriage Biodata Maker 2027", "BUSINESS BIODATA", "Family & Native Focus", "Royal & Rose Styles", "Clean marriage biodata template tailored for self-employed and business families."),
    ("one-page-shaadi-biodata-pdf-generator", "1-Page Shaadi Biodata PDF Generator Free 2027", "1-PAGE BIODATA", "Exact A4 Single Sheet", "Zero Extra Pages", "Fit personal, education, family and contact details neatly on a single printable A4 page."),
    ("free-canva-alternative-biodata-maker", "Free Marriage Biodata Maker 2027 (No Login)", "NO LOGIN TOOL", "Zero Account Needed", "Instant PDF Download", "Skip Canva signups and paid watermarks — build and download your biodata in 2 minutes."),
    ("free-zety-alternative-indian-resume-maker", "Free Indian Resume Builder 2027 (No Paywall)", "NO PAYWALL CV", "100% Free Download", "Zero Hidden Charges", "Tired of resume sites asking money at the end? Build and download your CV 100% free."),
]

CSS = """
*{box-sizing:border-box;margin:0;padding:0;font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif}
body{background:#f8fafc;color:#0f172a;line-height:1.65;padding:18px}
.wrap{max-width:780px;margin:0 auto}
.topbar{display:flex;justify-content:space-between;align-items:center;padding:12px 0 20px;border-bottom:1px solid #e2e8f0;gap:12px;flex-wrap:wrap}
.brand{font-weight:800;font-size:18px;color:#4f46e5;text-decoration:none}
.navs{display:flex;gap:14px}
.navlink{color:#475569;text-decoration:none;font-size:13.5px;font-weight:600}
.navlink:hover{color:#4f46e5}
.hero{background:linear-gradient(145deg,#ffffff,#eef2ff);border:1px solid #e0e7ff;border-radius:20px;padding:30px 22px;margin:22px 0;text-align:center;box-shadow:0 10px 30px rgba(79,70,229,0.06)}
.badge{display:inline-block;background:#eef2ff;color:#4338ca;border:1px solid #c7d2fe;font-size:12px;font-weight:800;padding:5px 14px;border-radius:99px;letter-spacing:.5px;margin-bottom:12px}
h1{font-size:28px;color:#0f172a;line-height:1.25;margin-bottom:12px}
.sub{color:#475569;font-size:15px;margin-bottom:22px}
.cta{display:inline-block;background:#4f46e5;color:#ffffff;font-weight:800;font-size:16px;padding:14px 28px;border-radius:12px;text-decoration:none;box-shadow:0 8px 20px rgba(79,70,229,0.24)}
.tgbtn{display:inline-block;margin-top:12px;background:#0284c7;color:#ffffff;font-weight:700;font-size:13.5px;padding:10px 20px;border-radius:10px;text-decoration:none}
.adbox{margin:20px 0;padding:12px;background:#ffffff;border:1px solid #e2e8f0;border-radius:14px;text-align:center}
.specs{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin:20px 0}
.card{background:#ffffff;border:1px solid #e2e8f0;border-radius:14px;padding:16px}
.card h3{font-size:12px;color:#64748b;text-transform:uppercase;margin-bottom:6px;letter-spacing:.5px}
.card p{font-size:16px;font-weight:700;color:#0f172a}
.box{background:#ffffff;border:1px solid #e2e8f0;border-radius:16px;padding:22px;margin:18px 0}
.box h2{font-size:19px;color:#0f172a;margin-bottom:12px}
.box ol{padding-left:20px;color:#334155}
.box li{margin-bottom:8px}
.promo{background:linear-gradient(135deg,#ecfdf5,#ffffff);border:1px solid #a7f3d0;border-radius:16px;padding:20px;margin:22px 0;display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:14px}
.promo h3{color:#065f46;font-size:16px;margin-bottom:4px}
.promo p{color:#334155;font-size:14px}
.promo a{background:#059669;color:#ffffff;font-weight:700;padding:10px 18px;border-radius:10px;text-decoration:none;font-size:13.5px;white-space:nowrap}
.rel{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-top:12px}
.rel a{display:block;background:#f8fafc;border:1px solid #e2e8f0;color:#4f46e5;padding:12px;border-radius:10px;text-decoration:none;font-size:13.5px;font-weight:600}
footer{text-align:center;color:#64748b;font-size:12px;padding:24px 0;line-height:1.6}
@media(max-width:600px){.specs,.rel{grid-template-columns:1fr}h1{font-size:23px}}
"""

def main():
    os.makedirs("pages", exist_ok=True)
    today_iso = datetime.now(timezone.utc).date().isoformat()
    urls = [f"{BASE_URL}/"]

    tg_html = f'<br><a class="tgbtn" href="{html.escape(TELEGRAM_CHANNEL_URL)}" target="_blank" rel="noopener">Join {BRAND_NAME} Telegram (Daily Free Tools) &rarr;</a>'
    ad_html = f'<div class="adbox"><div style="font-size:10px;text-transform:uppercase;letter-spacing:1px;color:#94a3b8;margin-bottom:6px;">Sponsored</div>{AD_CODE}</div>'

    for i, (slug, title, badge, fmt_spec, style_spec, desc_line) in enumerate(TOPICS):
        page_url = f"{BASE_URL}/pages/{slug}.html"
        urls.append(page_url)
        is_bio = "biodata" in slug and "job-biodata" not in slug

        related_links = []
        for offset in (1, 2, 3, 4):
            r_slug, r_title = TOPICS[(i + offset) % len(TOPICS)][:2]
            related_links.append(f'<a href="{r_slug}.html">{html.escape(r_title)} &rarr;</a>')

        cta_label = "Open Free Marriage Biodata Maker &rarr;" if is_bio else "Open Free Zero-Watermark Resume Builder &rarr;"

        page_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{html.escape(title)} — {BRAND_NAME}</title>
  <meta name="description" content="{html.escape(desc_line)} {html.escape(fmt_spec)}, {html.escape(style_spec)}. 100% Free & private browser tool by {BRAND_NAME}.">
  <link rel="canonical" href="{page_url}">
  <meta property="og:title" content="{html.escape(title)} — Free Online Tool">
  <meta property="og:description" content="{html.escape(desc_line)}">
  <meta property="og:type" content="website">
  <meta property="og:url" content="{page_url}">
  <style>{CSS}</style>
</head>
<body>
  <div class="wrap">
    <div class="topbar">
      <a class="brand" href="../index.html">RebResume &bull; {BRAND_NAME}</a>
      <div class="navs">
        <a class="navlink" href="{RESIZER_URL}">Photo Resizer</a>
        <a class="navlink" href="{NOTEPRESS_URL}">NotePress PDF</a>
      </div>
    </div>

    <div class="hero">
      <div class="badge">{html.escape(badge)} &bull; 100% FREE</div>
      <h1>{html.escape(title)}</h1>
      <p class="sub">{html.escape(desc_line)} Zero Watermark &bull; No Login &bull; 100% Private in Your Browser.</p>
      <a class="cta" href="../index.html">{cta_label}</a>
      {tg_html}
    </div>

    {ad_html}

    <div class="specs">
      <div class="card">
        <h3>Output Format</h3>
        <p>{html.escape(fmt_spec)}</p>
      </div>
      <div class="card">
        <h3>Templates &amp; Privacy</h3>
        <p>{html.escape(style_spec)}</p>
      </div>
    </div>

    <div class="box">
      <h2>How to Create Your Clean PDF in 2 Minutes</h2>
      <ol>
        <li>Tap <strong>{cta_label.replace(' &rarr;', '')}</strong> above and switch between Job Resume or Shaadi Biodata mode.</li>
        <li>Pick your favourite clean template and optionally attach a photo (stays 100% on your phone/PC).</li>
        <li>Fill your details while watching the instant live A4 preview update in real time.</li>
        <li>Tap <strong>Download PDF</strong> to get a crisp, zero-watermark A4 PDF ready for WhatsApp or printing.</li>
      </ol>
    </div>

    <div class="promo">
      <div>
        <h3>Sarkari Form Photo 20KB/50KB Banana Hai?</h3>
        <p>SSC, UPSC, PAN Card aur Passport photo/signature ko 10 second mein exact KB size mein convert karo — bilkul free!</p>
      </div>
      <a href="{RESIZER_URL}">Open Photo Resizer &rarr;</a>
    </div>

    <div class="box">
      <h2>More Free Resume &amp; Biodata Templates</h2>
      <div class="rel">
        {''.join(related_links)}
      </div>
    </div>

    <footer>
      &copy; 2026 {BRAND_NAME} &bull; RebResume Free Utility<br>
      100% Client-Side Browser Tool: Your personal info &amp; photos never leave your device and are never saved on any server. Marriage Biodata is a personal matrimonial introduction sheet only &mdash; not a government marriage certificate.
    </footer>
  </div>
  <script src="https://sahilansari-ui.github.io/share-widget.js" defer></script>
</body>
</html>
"""
        with open(os.path.join("pages", f"{slug}.html"), "w", encoding="utf-8") as f:
            f.write(page_html)

    sm_entries = []
    for idx, u in enumerate(urls):
        prio = "1.0" if idx == 0 else "0.8"
        sm_entries.append(f"  <url>\n    <loc>{u}</loc>\n    <lastmod>{today_iso}</lastmod>\n    <priority>{prio}</priority>\n  </url>")

    with open("sitemap.xml", "w", encoding="utf-8") as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "\n".join(sm_entries) + "\n</urlset>\n")

    with open("robots.txt", "w", encoding="utf-8") as f:
        f.write(f"User-agent: *\nAllow: /\nSitemap: {BASE_URL}/sitemap.xml\n")

    print(f"Built {len(TOPICS)} RebResume SEO pages + sitemap.xml + robots.txt.")

if __name__ == "__main__":
    main()
