
import streamlit as st

from style import inject_css
from auth import is_logged_in, logout
from data_store import load_brand

st.set_page_config(
    page_title="Nova CRM · minabweb",
    page_icon="🌱",
    layout="wide",
    initial_sidebar_state="expanded",
)

inject_css()
brand = load_brand()

chat_page = st.Page("views/chat.py", title="چت با نوا", icon="💬", default=True)

if is_logged_in():
    dashboard_page = st.Page("views/dashboard.py", title="داشبورد", icon="🏠")
    leads_page = st.Page("views/leads.py", title="لیدها", icon="👥")
    market_page = st.Page("views/market.py", title="تحلیل بازار", icon="📊")
    brain_page = st.Page("views/brain_lab.py", title="مغز نوا", icon="🤖")
    settings_page = st.Page("views/settings.py", title="تنظیمات", icon="⚙️")

    pages = {
        "گفتگو": [chat_page],
        "پنل مدیریت": [dashboard_page, leads_page, market_page, brain_page, settings_page],
    }
else:
    login_page = st.Page("views/login.py", title="ورود مدیر", icon="🔐")
    pages = {
        "گفتگو": [chat_page],
        "مدیریت": [login_page],
    }

with st.sidebar:
    st.markdown(
        f"""
        <div style="padding: 10px 8px 20px 8px; border-bottom: 1px solid #E5E7EB; margin-bottom: 6px;">
            <div style="font-size:1.2rem; font-weight:800; color:#1F2937;">🌱 Nova CRM</div>
            <div style="font-size:0.8rem; color:#6B7280;">{brand['name']}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

nav = st.navigation(pages)

if is_logged_in():
    with st.sidebar:
        st.markdown("---")
        if st.button("🚪 خروج از حساب مدیر"):
            logout()
            st.rerun()

nav.run()
