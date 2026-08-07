import streamlit as st

from style import inject_css, brand_hero, section_title
from data_store import load_leads, clear_leads, load_brand, save_brand
from db import DB_FILE
from auth import change_password

inject_css()

brand_hero("تنظیمات", "اطلاعات برند، وضعیت دیتابیس و مدیریت داده‌های تستی")

leads = load_leads()
brand = load_brand()

col1, col2 = st.columns(2)

with col1:
    section_title("📦", "وضعیت دیتابیس")
    st.markdown(
        f"""
        <div class="nova-card">
            <p><b>تعداد لیدها:</b> {len(leads)}</p>
            <p><b>مسیر فایل دیتابیس:</b> <code>{DB_FILE}</code></p>
            <p><b>نوع دیتابیس:</b> SQLite</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    section_title("🧹", "پاک کردن داده تست")
    st.caption("این کار همه‌ی لیدهای موجود در دیتابیس را برای همیشه حذف می‌کند.")
    confirm = st.checkbox("مطمئنم و می‌خواهم همه‌ی لیدها پاک شوند")
    if st.button("🗑️ پاک کردن همه‌ی لیدها", disabled=not confirm):
        clear_leads()
        st.success("همه‌ی لیدها پاک شدند.")
        st.rerun()

    section_title("🔑", "تغییر رمز عبور مدیر")
    with st.form("change_password_form"):
        current_password = st.text_input("رمز فعلی", type="password")
        new_password = st.text_input("رمز جدید", type="password")
        confirm_password = st.text_input("تکرار رمز جدید", type="password")
        change_submitted = st.form_submit_button("ذخیره رمز جدید")

        if change_submitted:
            if new_password != confirm_password:
                st.error("رمز جدید و تکرار آن یکسان نیستند.")
            else:
                ok, message = change_password(current_password, new_password)
                if ok:
                    st.success(message)
                else:
                    st.error(message)

with col2:
    section_title("🏷️", "اطلاعات برند")
    with st.form("brand_form"):
        name = st.text_input("نام برند", value=brand["name"])
        tagline = st.text_input("شعار برند", value=brand["tagline"])
        bot_name = st.text_input("نام ربات", value=brand["bot_name"])
        saved = st.form_submit_button("ذخیره تغییرات")
        if saved:
            save_brand({"name": name, "tagline": tagline, "bot_name": bot_name})
            st.success("اطلاعات برند ذخیره شد.")
            st.rerun()
