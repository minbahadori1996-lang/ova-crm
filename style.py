"""
سیستم طراحی مشترک Nova CRM
رنگ اصلی: سرمه‌ای (Navy) + سبز مینیمال (Green)
فونت: Vazirmatn (فارسی، وزن متغیر)
"""

import streamlit as st

# ---------------------------------------------------------------------------
# توکن‌های رنگ و طراحی
# ---------------------------------------------------------------------------

COLORS = {
    "navy_900": "#0B1526",
    "navy_800": "#111E33",
    "navy_700": "#1B2C48",
    "green_500": "#2FA773",
    "green_100": "#E4F5EC",
    "bg": "#F5F7FA",
    "card": "#FFFFFF",
    "text": "#16233A",
    "text_dim": "#66748C",
    "border": "#E5E9F0",
    "amber": "#F2A93B",
    "red": "#E5484D",
    "blue_grey": "#7C8BA3",
}

STATUS_META = {
    "جدید": {"emoji": "🆕", "color": COLORS["blue_grey"], "bg": "#EEF1F6"},
    "در حال مذاکره": {"emoji": "🟡", "color": "#B9790A", "bg": "#FDF2DC"},
    "تبدیل شده": {"emoji": "🟢", "color": COLORS["green_500"], "bg": COLORS["green_100"]},
    "از دست رفته": {"emoji": "🔴", "color": COLORS["red"], "bg": "#FBE7E8"},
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
            max-width: 1180px;
        }}

        /* --- سایدبار --- */
        [data-testid="stSidebar"] {{
            background: {COLORS['navy_900']};
            direction: rtl;
        }}
        [data-testid="stSidebar"] * {{
            color: #E8ECF3 !important;
        }}
        [data-testid="stSidebarNav"] ul {{
            padding-right: 0;
        }}
        [data-testid="stSidebarNav"] a {{
            border-radius: 10px;
            margin: 2px 8px;
            direction: rtl;
        }}
        [data-testid="stSidebarNav"] a:hover {{
            background: {COLORS['navy_700']};
        }}
        [data-testid="stSidebarNav"] a[aria-current="page"] {{
            background: {COLORS['green_500']} !important;
        }}
        [data-testid="stSidebarNav"] a[aria-current="page"] * {{
            color: {COLORS['navy_900']} !important;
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
            background: {COLORS['navy_800']};
            color: #fff !important;
            border-radius: 10px;
            border: none;
            padding: 0.5rem 1.1rem;
            font-weight: 600;
            direction: rtl;
        }}
        .stButton > button:hover {{
            background: {COLORS['green_500']};
            color: {COLORS['navy_900']} !important;
        }}
        .stButton > button p {{
            color: inherit !important;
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

        /* --- کارت برند بالای صفحه --- */
        .nova-hero {{
            background: linear-gradient(135deg, {COLORS['navy_900']} 0%, {COLORS['navy_700']} 100%);
            border-radius: 20px;
            padding: 28px 32px;
            margin-bottom: 26px;
            display: flex;
            align-items: center;
            justify-content: space-between;
            flex-wrap: wrap;
            gap: 12px;
        }}
        .nova-hero h1 {{
            color: #fff !important;
            font-size: 1.7rem;
            margin: 0;
        }}
        .nova-hero p {{
            color: #B9C4D6 !important;
            margin: 4px 0 0 0;
            font-size: 0.95rem;
        }}
        .nova-hero-badge {{
            background: {COLORS['green_500']};
            color: {COLORS['navy_900']};
            font-weight: 700;
            padding: 6px 16px;
            border-radius: 999px;
            font-size: 0.85rem;
        }}

        /* --- کارت KPI --- */
        .nova-kpi {{
            background: {COLORS['card']};
            border: 1px solid {COLORS['border']};
            border-radius: 16px;
            padding: 18px 20px;
            box-shadow: 0 2px 10px rgba(17, 30, 51, 0.04);
            height: 100%;
        }}
        .nova-kpi .kpi-icon {{
            font-size: 1.4rem;
        }}
        .nova-kpi .kpi-label {{
            color: {COLORS['text_dim']} !important;
            font-size: 0.88rem;
            margin-top: 6px;
        }}
        .nova-kpi .kpi-value {{
            font-size: 1.9rem;
            font-weight: 800;
            margin-top: 2px;
            color: {COLORS['navy_900']} !important;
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
            border-radius: 16px;
            padding: 20px 22px;
            box-shadow: 0 2px 10px rgba(17, 30, 51, 0.04);
            margin-bottom: 16px;
        }}
        .nova-card h4 {{
            margin-top: 0;
        }}

        /* --- کارت تحلیل هوشمند --- */
        .nova-insight {{
            background: {COLORS['navy_800']};
            border-radius: 16px;
            padding: 20px 22px;
            margin-bottom: 16px;
        }}
        .nova-insight * {{
            color: #EDF1F7 !important;
        }}
        .nova-insight .insight-title {{
            font-weight: 800;
            font-size: 1.02rem;
            display: flex;
            align-items: center;
            gap: 8px;
            margin-bottom: 8px;
        }}
        .nova-insight .insight-tag {{
            display: inline-block;
            background: {COLORS['green_500']};
            color: {COLORS['navy_900']} !important;
            font-weight: 700;
            font-size: 0.78rem;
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
            border-radius: 14px;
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
            margin-bottom: 14px;
        }}
        .nova-chat-row.bot {{
            justify-content: flex-start;
        }}
        .nova-chat-row.user {{
            justify-content: flex-end;
        }}
        .nova-chat-bubble {{
            max-width: 78%;
            padding: 14px 18px;
            border-radius: 16px;
            white-space: pre-line;
            line-height: 1.9;
            font-size: 0.94rem;
        }}
        .nova-chat-bubble.bot {{
            background: {COLORS['navy_800']};
            color: #EDF1F7;
            border-bottom-right-radius: 4px;
        }}
        .nova-chat-bubble.bot * {{
            color: #EDF1F7 !important;
        }}
        .nova-chat-bubble.user {{
            background: {COLORS['green_100']};
            color: {COLORS['navy_900']};
            border-bottom-left-radius: 4px;
        }}
        .nova-chat-avatar {{
            font-size: 0.78rem;
            color: {COLORS['text_dim']};
            margin-bottom: 4px;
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
