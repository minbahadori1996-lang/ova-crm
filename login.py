import streamlit as st

from style import inject_css, brand_hero
from auth import try_login

inject_css()

brand_hero("ورود مدیر", "برای دسترسی به پنل مدیریت Nova CRM وارد شو")

st.markdown('<div class="nova-login-wrap">', unsafe_allow_html=True)
st.markdown('<div class="nova-card">', unsafe_allow_html=True)

with st.form("admin_login_form"):
    password = st.text_input("رمز عبور", type="password")
    submitted = st.form_submit_button("ورود")

    if submitted:
        if try_login(password):
            st.success("خوش اومدی 🌱")
            st.rerun()
        else:
            st.error("رمز عبور اشتباه است.")

st.markdown("</div>", unsafe_allow_html=True)
st.caption("رمز پیش‌فرض: `minabweb1404` — بعد از ورود از بخش تنظیمات عوضش کن.")
st.markdown("</div>", unsafe_allow_html=True)
