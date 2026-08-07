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
