import html
import io
import json
import os
import sys
import textwrap
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timedelta, timezone
from PIL import Image, ImageDraw, ImageFont, ImageOps

BASE_URL = "https://sahilansari-ui.github.io/resumebiodata"
RESIZER_URL = "https://sahilansari-ui.github.io/sarkariphotoresizer/"
BRAND_NAME = "Reb ToolBox"
MAX_POSTS_PER_DAY = 2

# 30 Topics x 9 Hooks = 270 Unique Posts (135 Days Zero-Repeat at 2/day)
TOPICS = [
    ("fresher-resume-maker-free-no-watermark", "Fresher Resume Maker", "JOB RESUME", "Zero Watermark A4 PDF", "3 Clean Templates"),
    ("hindu-marriage-biodata-maker-free-pdf", "Hindu Shaadi Biodata", "SHAADI BIODATA", "Royal Gold & Rose Frames", "WhatsApp Ready PDF"),
    ("10th-pass-resume-format-pdf-download", "10th Pass Job Resume", "10TH PASS CV", "Simple 1-Page Format", "No Login Needed"),
    ("muslim-marriage-biodata-format-maker-free", "Muslim Marriage Biodata", "NIKAH BIODATA", "Bismillah & Teal Styles", "100% Private Tool"),
    ("12th-pass-fresher-resume-builder-free", "12th Pass Fresher CV", "12TH PASS CV", "Clean Education Layout", "Instant Free PDF"),
    ("marriage-biodata-format-for-boy-pdf-free", "Boy Marriage Biodata", "GROOM BIODATA", "Job & Family Format", "Zero Fees & Watermark"),
    ("iti-electrician-fitter-resume-maker-free", "ITI Trade Resume Maker", "ITI RESUME", "Electrician & Fitter Ready", "Phone Browser Tool"),
    ("marriage-biodata-format-for-girl-pdf-free", "Girl Marriage Biodata", "BRIDE BIODATA", "Elegant Rose & Gold", "Photo Stays Private"),
    ("diploma-engineering-fresher-resume-pdf", "Diploma Fresher Resume", "DIPLOMA CV", "ATS Technical Layout", "1-Click A4 PDF"),
    ("sikh-punjabi-marriage-biodata-maker-free", "Punjabi Marriage Biodata", "SIKH BIODATA", "Ik Onkar Header Ready", "Crisp Printable PDF"),
    ("data-entry-operator-resume-format-free", "Data Entry Operator CV", "DATA ENTRY", "Excel & Typing Section", "Free Instant Download"),
    ("whatsapp-marriage-biodata-pdf-maker-free", "WhatsApp Biodata Maker", "WHATSAPP PDF", "Crisp 1-Page A4 Sheet", "Zero App Needed"),
    ("office-assistant-back-office-resume-maker", "Office Assistant Resume", "OFFICE JOB", "Classic Blue Design", "No Signup Required"),
    ("royal-gold-frame-shaadi-biodata-maker", "Royal Gold Shaadi Biodata", "ROYAL DESIGN", "Double Gold Border", "2-Minute Builder"),
    ("bcom-tally-accountant-resume-format-pdf", "B.Com & Tally Resume", "ACCOUNTS CV", "GST & Billing Highlight", "Clean Classic PDF"),
    ("simple-modern-marriage-biodata-pdf-free", "Modern Minimal Biodata", "MODERN BIODATA", "Clean Teal Border", "No Paid Watermark"),
    ("sales-marketing-executive-resume-maker", "Sales Executive Resume", "SALES CV", "Modern Sidebar Layout", "Phone Ready PDF"),
    ("marriage-biodata-with-photo-free-maker", "Photo Marriage Biodata", "PHOTO BIODATA", "Neat Portrait Frame", "Zero Server Upload"),
    ("btech-bca-fresher-ats-resume-builder", "B.Tech & BCA ATS Resume", "TECH FRESHER", "ATS Recruiter Friendly", "Zero Hidden Paywall"),
    ("private-job-groom-marriage-biodata-format", "Corporate & IT Biodata", "ENGINEER BIODATA", "Clean Structured Grid", "Instant PDF Export"),
    ("teacher-school-tutor-resume-format-free", "Teacher & Tutor Resume", "TEACHING CV", "B.Ed / CTET Friendly", "Free A4 Download"),
    ("govt-job-marriage-biodata-format-maker", "Govt Job Shaadi Biodata", "GOVT BIODATA", "Dignified Classic Theme", "Zero Watermark"),
    ("nurse-pharma-medical-resume-maker-free", "Pharma & Nursing Resume", "PHARMA / MED", "QA/QC & Hospital Ready", "100% Free Online"),
    ("business-family-marriage-biodata-maker", "Business Family Biodata", "BUSINESS BIODATA", "Family & Native Focus", "Royal & Rose Frames"),
    ("warehouse-supervisor-storekeeper-resume", "Warehouse & Ops Resume", "LOGISTICS CV", "Dispatch & Stock Ready", "No Login Needed"),
    ("one-page-shaadi-biodata-pdf-generator", "1-Page Shaadi Biodata", "1-PAGE BIODATA", "Exact Single A4 Sheet", "Share on WhatsApp"),
    ("hotel-management-receptionist-cv-maker", "Receptionist & Hotel CV", "HOSPITALITY", "Photo Header Design", "2-Minute Free PDF"),
    ("free-canva-alternative-biodata-maker", "No-Login Biodata Maker", "NO LOGIN TOOL", "Zero Account Needed", "Free Forever"),
    ("simple-indian-job-biodata-pdf-maker", "Indian Job Biodata PDF", "JOB BIODATA", "Traditional 1-Page CV", "Instant Print Ready"),
    ("free-zety-alternative-indian-resume-maker", "Free No-Paywall Resume", "NO PAYWALL CV", "No End-Screen Fees", "Zero Watermark PDF"),
]

HOOKS = [
    ("Free {topic} — Zero Watermark PDF", "Stop paying Rs.299 at download! Make a clean {topic} free in 2 minutes on phone."),
    ("Phone Se {topic} 2 Minute Mein Banao", "No laptop, no signup, no watermark — instant A4 PDF download for {topic}."),
    ("Best Free {topic} (No Login Needed)", "Your details and photo stay 100% private inside Chrome — create {topic} free."),
    ("Clean 1-Page {topic} PDF Generator", "Pick a classy template, fill your details, and download crisp {topic} instantly."),
    ("Stop Paying Apps for {topic}", "Zety & Canva ask money at the end — get 100% free zero-watermark {topic} here."),
    ("Instant WhatsApp-Ready {topic} PDF", "Generate sharp, print-ready A4 {topic} directly from your mobile browser."),
    ("Studio-Clean {topic} Template Free", "Modern light designs made for Indian families and job seekers — free {topic}."),
    ("Zero-Signup {topic} Online Tool", "Fill in 2 minutes, preview live A4 page, and export crisp {topic} PDF free."),
    ("Smart Free Tool for {topic}", "Clean typography, neat alignment, zero fees — download your {topic} today."),
]

AI_SCENES = [
    "bright airy modern minimalist desk with sleek white laptop, neat printed resume document, gold pen, small green plant and coffee cup, soft morning sunlight, clean editorial vertical lifestyle photo",
    "confident young Indian professional smiling warmly while reviewing a clean printed resume on a bright sunlit wooden office desk, soft natural daylight, crisp modern lifestyle vertical photography",
    "elegant bright flatlay of a classy cream and gold framed invitation card beside subtle pastel flowers, brass pen and clean desk surface, airy warm sunlight, high end vertical editorial photo",
    "young Indian graduate sitting in a bright sunlit modern room using a smartphone and laptop happily, light pastel aesthetic workspace, realistic crisp vertical portrait photography",
]

TG_OPENERS = [
    "💼 <b>Download Par Paise Maangne Wali Sites Chhodo!</b>",
    "✨ <b>Phone Se 2 Minute Mein Clean A4 PDF Banao!</b>",
    "🔥 <b>100% Free • Zero Watermark • No Login!</b>",
    "📄 <b>Job Resume Aur Shaadi Biodata — Dono Free!</b>",
    "🔒 <b>100% Private — Koi Photo Server Par Upload Nahi!</b>",
]

LIGHT_THEMES = [
    ("#eef2ff", "#4f46e5", "#312e81", "#ffffff"),
    ("#ecfdf5", "#059669", "#064e3b", "#ffffff"),
    ("#fffbeb", "#d97706", "#78350f", "#ffffff"),
    ("#fff1f2", "#e11d48", "#881337", "#ffffff"),
]

def load_font(size, bold=False):
    candidates = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
    ]
    for path in candidates:
        if os.path.exists(path):
            return ImageFont.truetype(path, size)
    return ImageFont.load_default(size=size)

def fetch_ai_background(scene_prompt, seed):
    url = (
        "https://image.pollinations.ai/prompt/"
        + urllib.parse.quote(scene_prompt)
        + f"?width=1000&height=1500&seed={seed}&nologo=true"
    )
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (compatible; RebToolBox/2.0)"})
    try:
        with urllib.request.urlopen(req, timeout=28) as resp:
            raw = resp.read()
        im = Image.open(io.BytesIO(raw)).convert("RGB")
        if im.width >= 400 and im.height >= 400:
            resample = getattr(Image, "Resampling", Image).LANCZOS
            return ImageOps.fit(im, (1000, 1500), method=resample)
    except Exception as e:
        print(f"AI image fallback triggered (safe): {e}")
    return None

def render_ai_lifestyle(bg, badge, headline, spec1, spec2):
    overlay = Image.new("RGBA", (1000, 1500), (0, 0, 0, 0))
    od = ImageDraw.Draw(overlay)
    for y in range(0, 240):
        alpha = int(165 * (1 - y / 240))
        od.line([(0, y), (1000, y)], fill=(15, 23, 42, alpha))
    for y in range(620, 1500):
        alpha = int(238 * min(1.0, (y - 620) / 460))
        od.line([(0, y), (1000, y)], fill=(15, 23, 42, alpha))

    img = Image.alpha_composite(bg.convert("RGBA"), overlay).convert("RGB")
    draw = ImageDraw.Draw(img)

    f_badge = load_font(28, bold=True)
    f_title = load_font(62, bold=True)
    f_sub = load_font(34, bold=False)
    f_cta = load_font(36, bold=True)
    f_url = load_font(25, bold=False)

    draw.rounded_rectangle([58, 56, 475, 120], radius=32, fill="#ffffff")
    draw.text((88, 72), badge, fill="#4338ca", font=f_badge)
    draw.rounded_rectangle([685, 56, 942, 120], radius=32, fill="#4f46e5")
    draw.text((718, 72), BRAND_NAME, fill="#ffffff", font=f_badge)

    draw.rounded_rectangle([58, 785, 640, 847], radius=16, fill="#10b981")
    draw.text((84, 800), spec1[:28].upper(), fill="#052e16", font=f_badge)

    lines = textwrap.wrap(headline, width=20)[:3]
    y = 875
    for line in lines:
        draw.text((58, y), line, fill="#ffffff", font=f_title)
        y += 80

    draw.text((58, max(1130, y + 18)), f"{spec2} • 100% Free & Private", fill="#e2e8f0", font=f_sub)
    draw.rounded_rectangle([58, 1255, 942, 1365], radius=24, fill="#ffffff")
    draw.text((190, 1290), "CREATE FREE PDF NOW ->", fill="#312e81", font=f_cta)
    draw.text((180, 1405), "sahilansari-ui.github.io/resumebiodata", fill="#cbd5e1", font=f_url)
    return img

def render_paid_vs_free(badge, headline, spec1, spec2):
    img = Image.new("RGB", (1000, 1500), "#f8fafc")
    draw = ImageDraw.Draw(img)

    f_badge = load_font(28, bold=True)
    f_title = load_font(54, bold=True)
    f_lbl = load_font(30, bold=True)
    f_txt = load_font(28, bold=False)
    f_big = load_font(38, bold=True)
    f_cta = load_font(36, bold=True)
    f_url = load_font(25, bold=False)

    draw.rectangle([0, 0, 1000, 340], fill="#ffffff")
    draw.line([(0, 340), (1000, 340)], fill="#e2e8f0", width=3)
    draw.rounded_rectangle([55, 45, 450, 105], radius=30, fill="#eef2ff", outline="#6366f1", width=2)
    draw.text((82, 60), badge, fill="#4338ca", font=f_badge)
    draw.text((715, 60), BRAND_NAME, fill="#475569", font=f_badge)

    lines = textwrap.wrap(headline, width=23)[:3]
    y = 130
    for line in lines:
        draw.text((55, y), line, fill="#0f172a", font=f_title)
        y += 66

    draw.rounded_rectangle([55, 385, 480, 960], radius=26, fill="#fff1f2", outline="#fda4af", width=4)
    draw.rounded_rectangle([85, 415, 405, 475], radius=14, fill="#e11d48")
    draw.text((112, 429), "OTHER APPS", fill="#ffffff", font=f_lbl)
    draw.rounded_rectangle([85, 515, 450, 720], radius=16, fill="#ffffff", outline="#fecdd3", width=2)
    draw.text((115, 560), "Pay Rs.299 to", fill="#9f1239", font=f_lbl)
    draw.text((115, 610), "Download PDF!", fill="#e11d48", font=f_lbl)
    draw.text((115, 665), "Login Required", fill="#be123c", font=f_txt)
    draw.text((88, 775), "x  Hidden Paywall", fill="#9f1239", font=f_txt)
    draw.text((88, 825), "x  Ugly Watermark", fill="#9f1239", font=f_txt)
    draw.text((88, 875), "x  Stores Your Data", fill="#9f1239", font=f_txt)

    draw.rounded_rectangle([520, 385, 945, 960], radius=26, fill="#ffffff", outline="#4f46e5", width=5)
    draw.rounded_rectangle([550, 415, 895, 475], radius=14, fill="#4f46e5")
    draw.text((585, 429), "REBRESUME FREE", fill="#ffffff", font=f_lbl)
    draw.rounded_rectangle([550, 515, 915, 720], radius=16, fill="#eef2ff", outline="#818cf8", width=3)
    draw.text((580, 560), "Rs.0 FOREVER", fill="#312e81", font=f_lbl)
    draw.text((580, 615), spec1[:24], fill="#4338ca", font=f_txt)
    draw.text((580, 665), spec2[:24], fill="#4338ca", font=f_txt)
    draw.text((552, 775), "✓  Zero Watermark", fill="#047857", font=f_txt)
    draw.text((552, 825), "✓  No Login Needed", fill="#047857", font=f_txt)
    draw.text((552, 875), "✓  100% Phone Private", fill="#047857", font=f_txt)

    draw.rounded_rectangle([55, 1005, 945, 1170], radius=24, fill="#eef2ff", outline="#6366f1", width=3)
    draw.text((90, 1030), "Both Job Resume & Shaadi Biodata Free", fill="#312e81", font=f_big)
    draw.text((90, 1098), "6 Premium Light Templates • Instant A4 Download", fill="#4338ca", font=f_txt)

    draw.rounded_rectangle([55, 1215, 945, 1335], radius=24, fill="#4f46e5")
    draw.text((195, 1254), "BUILD YOUR FREE PDF ->", fill="#ffffff", font=f_cta)
    draw.text((180, 1385), "sahilansari-ui.github.io/resumebiodata", fill="#475569", font=f_url)
    return img

def render_light_paper_card(badge, headline, spec1, spec2):
    img = Image.new("RGB", (1000, 1500), "#fffdf7")
    draw = ImageDraw.Draw(img)

    draw.rounded_rectangle([38, 38, 962, 1462], radius=34, fill="#ffffff", outline="#d97706", width=5)
    draw.rounded_rectangle([56, 56, 944, 1444], radius=26, outline="#fde68a", width=3)

    f_badge = load_font(28, bold=True)
    f_title = load_font(62, bold=True)
    f_big = load_font(42, bold=True)
    f_sub = load_font(34, bold=False)
    f_cta = load_font(36, bold=True)
    f_url = load_font(25, bold=False)

    draw.rounded_rectangle([95, 98, 495, 160], radius=30, fill="#fef3c7", outline="#d97706", width=2)
    draw.text((125, 113), badge, fill="#92400e", font=f_badge)
    draw.text((690, 113), BRAND_NAME, fill="#64748b", font=f_badge)

    lines = textwrap.wrap(headline, width=18)[:4]
    y = 225
    for line in lines:
        draw.text((95, y), line, fill="#0f172a", font=f_title)
        y += 82

    cy = max(610, y + 35)
    draw.rounded_rectangle([95, cy, 905, cy + 225], radius=24, fill="#fffbeb", outline="#f59e0b", width=3)
    draw.text((135, cy + 30), "CLEAN TEMPLATE HIGHLIGHTS:", fill="#b45309", font=f_badge)
    draw.text((135, cy + 80), spec1[:30], fill="#78350f", font=f_big)
    draw.text((135, cy + 150), f"{spec2} • Crisp A4 Format", fill="#92400e", font=f_badge)

    bullets = [
        "✓  Download Crisp PDF in 2 Minutes",
        "✓  Zero Watermark • Zero Login",
        "✓  Works Privately Inside Phone Chrome",
    ]
    by = cy + 275
    for b in bullets:
        draw.text((105, by), b, fill="#1e293b", font=f_sub)
        by += 68

    draw.rounded_rectangle([95, 1215, 905, 1330], radius=24, fill="#b45309")
    draw.text((210, 1252), "CREATE FREE PDF NOW ->", fill="#ffffff", font=f_cta)
    draw.text((180, 1378), "sahilansari-ui.github.io/resumebiodata", fill="#64748b", font=f_url)
    return img

def render_pastel_editorial(seq, badge, headline, spec1, spec2):
    bg_col, accent_col, dark_col, card_col = LIGHT_THEMES[seq % len(LIGHT_THEMES)]
    img = Image.new("RGB", (1000, 1500), bg_col)
    draw = ImageDraw.Draw(img)

    f_badge = load_font(30, bold=True)
    f_title = load_font(62, bold=True)
    f_big = load_font(42, bold=True)
    f_sub = load_font(34, bold=False)
    f_cta = load_font(36, bold=True)
    f_url = load_font(25, bold=False)

    draw.rounded_rectangle([42, 42, 958, 1458], radius=38, fill=card_col, outline=accent_col, width=5)
    draw.rounded_rectangle([85, 92, 515, 160], radius=34, fill=bg_col, outline=accent_col, width=2)
    draw.text((115, 109), badge, fill=dark_col, font=f_badge)
    draw.text((685, 109), BRAND_NAME, fill="#475569", font=f_badge)

    lines = textwrap.wrap(headline, width=18)[:4]
    y = 225
    for line in lines:
        draw.text((85, y), line, fill="#0f172a", font=f_title)
        y += 82

    cy = max(610, y + 35)
    draw.rounded_rectangle([85, cy, 915, cy + 215], radius=24, fill=bg_col, outline=accent_col, width=3)
    draw.text((120, cy + 32), spec1[:32], fill=dark_col, font=f_big)
    draw.text((120, cy + 115), f"{spec2} • 100% Free", fill="#334155", font=f_sub)

    bullets = [
        "✓  Job Resume + Shaadi Biodata in 1 Tool",
        "✓  Live A4 Preview Before Downloading",
        "✓  Zero Server Upload — Full Privacy",
    ]
    by = cy + 265
    for b in bullets:
        draw.text((95, by), b, fill="#1e293b", font=f_sub)
        by += 70

    draw.rounded_rectangle([85, 1215, 915, 1330], radius=24, fill=accent_col)
    draw.text((200, 1252), "TRY FREE BUILDER ->", fill="#ffffff", font=f_cta)
    draw.text((180, 1380), "sahilansari-ui.github.io/resumebiodata", fill="#64748b", font=f_url)
    return img

def build_post():
    os.makedirs("pins", exist_ok=True)
    ist_now = datetime.now(timezone.utc) + timedelta(hours=5, minutes=30)
    today = ist_now.date()
    today_str = today.isoformat()

    old = {}
    if os.path.exists("last_post.json"):
        try:
            with open("last_post.json", "r", encoding="utf-8") as f:
                old = json.load(f)
        except Exception:
            old = {}

    prev_seq = int(old.get("seq", -1))
    prev_date = str(old.get("post_date", ""))
    posts_today = int(old.get("posts_today", 0)) if prev_date == today_str else 0

    # Daily Max-2 Spam Shield
    if posts_today >= MAX_POSTS_PER_DAY:
        old["skip_publish"] = True
        with open("last_post.json", "w", encoding="utf-8") as f:
            json.dump(old, f, ensure_ascii=False, indent=2)
        print(f"Daily limit ({MAX_POSTS_PER_DAY}) already reached for {today_str}. Skipping to prevent spam.")
        return

    # Always move to the next unique topic + hook (never repeats same image)
    total_combos = len(TOPICS) * len(HOOKS)
    seq = (prev_seq + 1) % total_combos
    new_posts_today = posts_today + 1

    slug, topic_name, badge, spec1, spec2 = TOPICS[seq % len(TOPICS)]
    hook_title_tmpl, hook_desc_tmpl = HOOKS[(seq // len(TOPICS)) % len(HOOKS)]

    headline = hook_title_tmpl.format(topic=topic_name)
    hook_desc = hook_desc_tmpl.format(topic=topic_name)

    d_str = today.strftime("%Y%m%d")
    filename = f"auto_{d_str}_s{seq}.jpg"
    out_path = os.path.join("pins", filename)

    style_idx = seq % 4
    img = None
    if style_idx == 0:
        scene = AI_SCENES[(seq // 4) % len(AI_SCENES)]
        bg = fetch_ai_background(scene, seed=8000 + seq * 37)
        if bg is not None:
            img = render_ai_lifestyle(bg, badge, headline, spec1, spec2)
    if img is None:
        if style_idx == 1:
            img = render_paid_vs_free(badge, headline, spec1, spec2)
        elif style_idx == 2:
            img = render_light_paper_card(badge, headline, spec1, spec2)
        else:
            img = render_pastel_editorial(seq, badge, headline, spec1, spec2)

    img.save(out_path, "JPEG", quality=88, optimize=True)

    cutoff = today - timedelta(days=5)
    for fname in os.listdir("pins"):
        if fname.startswith("auto_") and fname.endswith(".jpg") and fname != filename:
            parts = fname.split("_")
            if len(parts) >= 2 and len(parts[1]) == 8 and parts[1].isdigit():
                try:
                    fdate = datetime.strptime(parts[1], "%Y%m%d").date()
                    if fdate < cutoff:
                        os.remove(os.path.join("pins", fname))
                except ValueError:
                    pass

    page_url = f"{BASE_URL}/pages/{slug}.html"
    pin_link = f"{page_url}?utm_source=pinterest&utm_medium=auto&post={d_str}_s{seq}"
    img_url = f"{BASE_URL}/pins/{filename}"

    opener = TG_OPENERS[seq % len(TG_OPENERS)]
    tg_caption = (
        f"{opener}\n\n"
        f"📌 <b>{html.escape(headline)}</b>\n\n"
        f"✨ {html.escape(hook_desc)}\n\n"
        f"🎨 <b>Format:</b> {html.escape(spec1)}\n"
        f"⚡ <b>Style:</b> {html.escape(spec2)}\n"
        f"🔒 100% Free • Zero Watermark • No Server Upload\n\n"
        f"👇 <b>Neeche button dabakar 2 minute mein PDF banao!</b>"
    )

    pin_desc = (
        f"{headline}. {hook_desc} {spec1} | {spec2}. "
        f"100% Free Zero-Watermark Indian Job Resume & Shaadi Marriage Biodata PDF Maker by {BRAND_NAME}. "
        f"#ResumeFormat #FresherResume #MarriageBiodata #ShaadiBiodata #FreeResumeMaker #RebToolBox"
    )

    meta = {
        "site": "resumebiodata",
        "seq": seq,
        "post_date": today_str,
        "posts_today": new_posts_today,
        "skip_publish": False,
        "generated_at": ist_now.isoformat(),
        "title": headline[:100],
        "description": pin_desc[:500],
        "link": pin_link,
        "page_url": page_url,
        "image_url": img_url,
        "image_path": out_path,
        "alt_text": f"{headline} - {BRAND_NAME} Free Resume & Biodata Maker"[:500],
        "telegram_caption": tg_caption[:1000],
    }
    with open("last_post.json", "w", encoding="utf-8") as f:
        json.dump(meta, f, ensure_ascii=False, indent=2)

    print(f"Built unique RebResume post #{seq + 1} (today {new_posts_today}/{MAX_POSTS_PER_DAY}, style {style_idx}): {out_path}")

def send_telegram_photo(token, chat_id, meta):
    boundary = "----RebResumeBoundary12345"
    reply_markup = json.dumps({
        "inline_keyboard": [
            [{"text": "🚀 Create Free PDF (Zero Watermark)", "url": meta["page_url"]}],
            [{"text": "📸 Sarkari Form Photo Resizer", "url": RESIZER_URL}],
        ]
    })

    fields = {
        "chat_id": chat_id,
        "caption": meta["telegram_caption"],
        "parse_mode": "HTML",
        "reply_markup": reply_markup,
    }

    parts = []
    for k, v in fields.items():
        parts.append(f"--{boundary}\r\n".encode("utf-8"))
        parts.append(f'Content-Disposition: form-data; name="{k}"\r\n\r\n'.encode("utf-8"))
        parts.append(f"{v}\r\n".encode("utf-8"))

    with open(meta["image_path"], "rb") as img_f:
        img_bytes = img_f.read()

    parts.append(f"--{boundary}\r\n".encode("utf-8"))
    parts.append(b'Content-Disposition: form-data; name="photo"; filename="post.jpg"\r\n')
    parts.append(b"Content-Type: image/jpeg\r\n\r\n")
    parts.append(img_bytes)
    parts.append(f"\r\n--{boundary}--\r\n".encode("utf-8"))

    body = b"".join(parts)
    url = f"https://api.telegram.org/bot{token}/sendPhoto"
    req = urllib.request.Request(
        url,
        data=body,
        headers={"Content-Type": f"multipart/form-data; boundary={boundary}"},
    )
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            print("Telegram Photo+Buttons sent:", resp.status)
    except urllib.error.HTTPError as e:
        err_body = e.read().decode("utf-8", errors="ignore")
        print(f"TELEGRAM ERROR {e.code}: {err_body}")
        raise

def wait_for_image_live(img_url, max_wait=90):
    print(f"Waiting for GitHub Pages to serve: {img_url}")
    deadline = time.time() + max_wait
    while time.time() < deadline:
        try:
            req = urllib.request.Request(img_url, method="HEAD", headers={"User-Agent": "RebToolBox/2.0"})
            with urllib.request.urlopen(req, timeout=10) as resp:
                if resp.status == 200:
                    print("Image is LIVE on GitHub Pages (200 OK)!")
                    return True
        except Exception:
            pass
        time.sleep(5)
    print("Warning: wait timed out, proceeding with webhook.")
    return False

def send_make_webhook(webhook_url, meta):
    payload = json.dumps({
        "site": meta["site"],
        "title": meta["title"],
        "description": meta["description"],
        "link": meta["link"],
        "image_url": meta["image_url"],
        "alt_text": meta["alt_text"],
    }).encode("utf-8")
    req = urllib.request.Request(
        webhook_url,
        data=payload,
        headers={"Content-Type": "application/json", "User-Agent": "RebToolBox/2.0"},
    )
    try:
        with urllib.request.urlopen(req, timeout=25) as resp:
            print("Make.com Webhook triggered:", resp.status)
    except urllib.error.HTTPError as e:
        err_body = e.read().decode("utf-8", errors="ignore")
        print(f"MAKE WEBHOOK ERROR {e.code}: {err_body}")
        raise

def publish_post():
    with open("last_post.json", "r", encoding="utf-8") as f:
        meta = json.load(f)

    if meta.get("skip_publish"):
        print("Publish skipped cleanly (daily limit reached).")
        return

    token = os.environ.get("TELEGRAM_BOT_TOKEN", "").strip()
    chat_id = os.environ.get("TELEGRAM_CHAT_ID", "").strip()
    webhook_url = os.environ.get("MAKE_WEBHOOK_URL", "").strip()

    if not token or not chat_id:
        print("ERROR: TELEGRAM_BOT_TOKEN ya TELEGRAM_CHAT_ID missing hai.")
        sys.exit(1)

    send_telegram_photo(token, chat_id, meta)

    if webhook_url:
        wait_for_image_live(meta["image_url"])
        send_make_webhook(webhook_url, meta)
    else:
        print("ERROR: MAKE_WEBHOOK_URL secret missing hai.")
        sys.exit(1)

if __name__ == "__main__":
    if "--build" in sys.argv:
        build_post()
    elif "--publish" in sys.argv:
        publish_post()
    else:
        build_post()
        publish_post()
