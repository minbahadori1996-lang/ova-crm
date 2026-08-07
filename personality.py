"""
سیستم طراحی مشترک Nova CRM
رنگ اصلی: مینیمال سفید + کمی سبز
فونت: Vazirmatn (فارسی، وزن متغیر)
"""

import streamlit as st

# ---------------------------------------------------------------------------
# توکن‌های رنگ و طراحی
# ---------------------------------------------------------------------------

COLORS = {
    "navy_900": "#1F2937",   # متن تیره / تاکید اصلی
    "navy_800": "#334155",   # تاکید ثانویه (مثلاً یکی از رنگ‌های نمودار)
    "navy_700": "#64748B",   # حالت hover / خنثی
    "green_500": "#2FA773",
    "green_100": "#EAF7EF",
    "bg": "#FAFAF9",
    "card": "#FFFFFF",
    "text": "#1F2937",
    "text_dim": "#6B7280",
    "border": "#E5E7EB",
    "amber": "#D9A441",
    "red": "#E0575C",
    "blue_grey": "#94A3B8",
}

STATUS_META = {
    "جدید": {"emoji": "🆕", "color": COLORS["blue_grey"], "bg": "#F1F4F8"},
    "در حال مذاکره": {"emoji": "🟡", "color": "#B9790A", "bg": "#FDF2DC"},
    "تبدیل شده": {"emoji": "🟢", "color": COLORS["green_500"], "bg": COLORS["green_100"]},
    "از دست رفته": {"emoji": "🔴", "color": COLORS["red"], "bg": "#FBEAEB"},
}

STATUS_OPTIONS = list(STATUS_META.keys())


def inject_css():
    st.markdown(
        f"""
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Vazirmatn:wght@400;500;600;700;800&display=swap');

        html, body, [class*="css"] {{
            font-family: 'Vazirmatn', sans-serif !important;
            direction: rtl;
        }}

        [data-testid="stAppViewContainer"] {{
            background: {COLORS['bg']};
        }}

        [data-testid="stHeader"] {{
            background: transparent;
        }}

        .block-container {{
            direction: rtl;
            text-align: right;
            padding-top: 2rem;
            max-width: 1100px;
        }}

        /* --- سایدبار --- */
        [data-testid="stSidebar"] {{
            background: {COLORS['card']};
            border-left: 1px solid {COLORS['border']};
            direction: rtl;
        }}
        [data-testid="stSidebarNav"] ul {{
            padding-right: 0;
        }}
        [data-testid="stSidebarNav"] a {{
            border-radius: 10px;
            margin: 2px 8px;
            direction: rtl;
            color: {COLORS['text']} !important;
        }}
        [data-testid="stSidebarNav"] a:hover {{
            background: #F3F4F6;
        }}
        [data-testid="stSidebarNav"] a[aria-current="page"] {{
            background: {COLORS['green_100']} !important;
        }}
        [data-testid="stSidebarNav"] a[aria-current="page"] * {{
            color: {COLORS['green_500']} !important;
            font-weight: 700;
        }}

        /* --- عناصر عمومی --- */
        h1, h2, h3, h4 {{
            color: {COLORS['text']};
            font-weight: 800 !important;
        }}
        p, span, label, div {{
            color: {COLORS['text']};
        }}

        /* --- دکمه‌ها --- */
        .stButton > button {{
            background: {COLORS['card']};
            color: {COLORS['green_500']} !important;
            border-radius: 10px;
            border: 1.5px solid {COLORS['green_500']};
            padding: 0.5rem 1.1rem;
            font-weight: 600;
            direction: rtl;
        }}
        .stButton > button:hover {{
            background: {COLORS['green_500']};
            color: #fff !important;
            border-color: {COLORS['green_500']};
        }}
        .stButton > button p {{
            color: inherit !important;
        }}
        .stFormSubmitButton > button {{
            background: {COLORS['green_500']} !important;
            color: #fff !important;
            border: none !important;
        }}
        .stFormSubmitButton > button:hover {{
            background: #278F63 !important;
        }}

        /* --- ورودی‌ها --- */
        .stTextInput input, .stTextArea textarea, .stSelectbox div[data-baseweb="select"] > div {{
            direction: rtl;
            text-align: right;
            border-radius: 8px !important;
            border: 1px solid {COLORS['border']} !important;
        }}
        .stSlider {{
            direction: ltr;
        }}

        /* --- سربرگ صفحه --- */
        .nova-hero {{
            padding: 4px 0 18px 0;
            margin-bottom: 22px;
            border-bottom: 1px solid {COLORS['border']};
            display: flex;
            align-items: center;
            justify-content: space-between;
            flex-wrap: wrap;
            gap: 12px;
        }}
        .nova-hero h1 {{
            color: {COLORS['text']} !important;
            font-size: 1.5rem;
            margin: 0;
        }}
        .nova-hero p {{
            color: {COLORS['text_dim']} !important;
            margin: 4px 0 0 0;
            font-size: 0.92rem;
        }}
        .nova-hero-badge {{
            background: {COLORS['green_100']};
            color: {COLORS['green_500']};
            font-weight: 700;
            padding: 5px 14px;
            border-radius: 999px;
            font-size: 0.8rem;
        }}

        /* --- کارت KPI --- */
        .nova-kpi {{
            background: {COLORS['card']};
            border: 1px solid {COLORS['border']};
            border-radius: 14px;
            padding: 16px 18px;
            box-shadow: 0 1px 3px rgba(31, 41, 55, 0.03);
            height: 100%;
        }}
        .nova-kpi .kpi-icon {{
            font-size: 1.3rem;
        }}
        .nova-kpi .kpi-label {{
            color: {COLORS['text_dim']} !important;
            font-size: 0.86rem;
            margin-top: 6px;
        }}
        .nova-kpi .kpi-value {{
            font-size: 1.7rem;
            font-weight: 800;
            margin-top: 2px;
            color: {COLORS['text']} !important;
        }}
        .nova-kpi .kpi-sub {{
            font-size: 0.78rem;
            color: {COLORS['green_500']} !important;
            margin-top: 4px;
        }}

        /* --- کارت عمومی محتوا --- */
        .nova-card {{
            background: {COLORS['card']};
            border: 1px solid {COLORS['border']};
            border-radius: 14px;
            padding: 18px 20px;
            box-shadow: 0 1px 3px rgba(31, 41, 55, 0.03);
            margin-bottom: 14px;
        }}
        .nova-card h4 {{
            margin-top: 0;
        }}

        /* --- کارت تحلیل هوشمند --- */
        .nova-insight {{
            background: {COLORS['green_100']};
            border-right: 4px solid {COLORS['green_500']};
            border-radius: 12px;
            padding: 16px 20px;
            margin-bottom: 14px;
        }}
        .nova-insight .insight-title {{
            font-weight: 800;
            font-size: 1rem;
            color: {COLORS['text']};
            display: flex;
            align-items: center;
            gap: 8px;
            margin-bottom: 6px;
        }}
        .nova-insight .insight-tag {{
            display: inline-block;
            background: {COLORS['card']};
            border: 1px solid {COLORS['green_500']};
            color: {COLORS['green_500']} !important;
            font-weight: 700;
            font-size: 0.76rem;
            padding: 3px 10px;
            border-radius: 999px;
            margin-top: 10px;
        }}

        /* --- بج وضعیت --- */
        .nova-badge {{
            display: inline-block;
            padding: 4px 12px;
            border-radius: 999px;
            font-size: 0.8rem;
            font-weight: 700;
        }}

        /* --- ردیف لید --- */
        .nova-lead-head {{
            display: flex;
            justify-content: space-between;
            align-items: center;
            width: 100%;
        }}
        .nova-lead-name {{
            font-weight: 700;
            font-size: 1rem;
        }}
        .nova-lead-meta {{
            color: {COLORS['text_dim']};
            font-size: 0.82rem;
        }}

        [data-testid="stExpander"] {{
            background: {COLORS['card']};
            border: 1px solid {COLORS['border']};
            border-radius: 12px;
            margin-bottom: 10px;
        }}

        hr {{
            border-color: {COLORS['border']};
        }}

        ::placeholder {{
            direction: rtl;
        }}

        /* --- حباب‌های چت نوا --- */
        .nova-chat-row {{
            display: flex;
            margin-bottom: 12px;
        }}
        .nova-chat-row.bot {{
            justify-content: flex-start;
        }}
        .nova-chat-row.user {{
            justify-content: flex-end;
        }}
        .nova-chat-bubble {{
            max-width: 62%;
            padding: 12px 16px;
            border-radius: 14px;
            white-space: pre-line;
            line-height: 1.8;
            font-size: 0.92rem;
        }}
        .nova-chat-bubble.bot {{
            background: {COLORS['green_100']};
            color: {COLORS['text']};
            border: 1px solid #DCF0E3;
            border-bottom-right-radius: 4px;
        }}
        .nova-chat-bubble.user {{
            background: #F3F4F6;
            color: {COLORS['text']};
            border-bottom-left-radius: 4px;
        }}
        .nova-chat-avatar {{
            font-size: 0.76rem;
            color: {COLORS['text_dim']};
            margin-bottom: 3px;
        }}

        /* --- ورود مدیر --- */
        .nova-login-wrap {{
            max-width: 380px;
            margin: 40px auto 0 auto;
        }}
        </style>
        """,
        unsafe_allow_html=True,
    )


def chat_bubble(role, text):
    label = "🌱 نوا" if role == "bot" else "🧑 تو"
    st.markdown(
        f"""
        <div class="nova-chat-row {role}">
            <div>
                <div class="nova-chat-avatar">{label}</div>
                <div class="nova-chat-bubble {role}">{text}</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def brand_hero(title, subtitle, badge=None):
    badge_html = f'<div class="nova-hero-badge">{badge}</div>' if badge else ""
    st.markdown(
        f"""
        <div class="nova-hero">
            <div>
                <h1>🌱 {title}</h1>
                <p>{subtitle}</p>
            </div>
            {badge_html}
        </div>
        """,
        unsafe_allow_html=True,
    )


def kpi_card(icon, label, value, sub=None):
    sub_html = f'<div class="kpi-sub">{sub}</div>' if sub else ""
    st.markdown(
        f"""
        <div class="nova-kpi">
            <div class="kpi-icon">{icon}</div>
            <div class="kpi-label">{label}</div>
            <div class="kpi-value">{value}</div>
            {sub_html}
        </div>
        """,
        unsafe_allow_html=True,
    )


def insight_card(title, body, tag=None):
    tag_html = f'<div class="insight-tag">💡 {tag}</div>' if tag else ""
    st.markdown(
        f"""
        <div class="nova-insight">
            <div class="insight-title">🤖 {title}</div>
            <div>{body}</div>
            {tag_html}
        </div>
        """,
        unsafe_allow_html=True,
    )


def status_badge_html(status):
    meta = STATUS_META.get(status, STATUS_META["جدید"])
    return (
        f'<span class="nova-badge" style="background:{meta["bg"]};color:{meta["color"]};">'
        f'{meta["emoji"]} {status}</span>'
    )


def section_title(icon, text):
    st.markdown(f"### {icon} {text}")
