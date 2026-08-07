import streamlit as st

from style import (
    inject_css, brand_hero, section_title, status_badge_html,
    STATUS_OPTIONS,
)
from data_store import load_leads, add_lead, update_lead, delete_lead
from brain import analyze_business, analyze_challenge
from score import calculate_score

inject_css()

leads = load_leads()

brand_hero("مدیریت لیدها", f"{len(leads)} مشتری در حال حاضر ثبت شده")

# --- افزودن لید جدید ---------------------------------------------------
with st.expander("➕ افزودن لید جدید", expanded=False):
    with st.form("add_lead_form", clear_on_submit=True):
        c1, c2 = st.columns(2)
        with c1:
            new_name = st.text_input("نام مشتری")
            new_business = st.selectbox(
                "حوزه کاری", ["خدمات", "فروشگاه", "آموزش", "تازه شروع کردم", "سایر"]
            )
            new_status = st.selectbox("وضعیت", STATUS_OPTIONS)
        with c2:
            new_contact = st.text_input("راه ارتباطی (تلگرام، شماره و ...)")
            new_challenge = st.selectbox(
                "چالش اصلی", ["اعتمادسازی", "دیده شدن", "مشتری", "شروع", "سایر"]
            )
            auto_score = st.checkbox("امتیاز خودکار (بر اساس منطق نوا)", value=True)
            manual_score = st.slider("امتیاز دستی", 0, 100, 70, disabled=auto_score)

        submitted = st.form_submit_button("افزودن لید")
        if submitted:
            if not new_name.strip():
                st.warning("نام مشتری را وارد کن.")
            else:
                score = calculate_score(new_business, new_challenge) if auto_score else manual_score
                add_lead(
                    {
                        "name": new_name.strip(),
                        "business": new_business,
                        "challenge": new_challenge,
                        "score": score,
                        "contact": new_contact.strip(),
                        "status": new_status,
                    }
                )
                st.success(f"لید «{new_name}» با امتیاز {score}٪ ثبت شد.")
                st.rerun()

st.write("")

# --- جستجو و فیلتر -------------------------------------------------------
section_title("🔍", "جستجو و فیلتر")
f1, f2, f3, f4 = st.columns([2, 1.4, 1.4, 1.4])

with f1:
    search_term = st.text_input("جستجو بر اساس نام", "")

business_options = sorted({l.get("business", "نامشخص") for l in leads})
with f2:
    business_filter = st.multiselect("فیلتر حوزه کاری", business_options)

with f3:
    score_range = st.slider("بازه امتیاز", 0, 100, (0, 100))

with f4:
    sort_option = st.selectbox(
        "مرتب‌سازی", ["جدیدترین", "بیشترین امتیاز", "کمترین امتیاز"]
    )

filtered = list(leads)

if search_term:
    filtered = [l for l in filtered if search_term.strip() in l.get("name", "")]

if business_filter:
    filtered = [l for l in filtered if l.get("business") in business_filter]

filtered = [l for l in filtered if score_range[0] <= l.get("score", 0) <= score_range[1]]

if sort_option == "بیشترین امتیاز":
    filtered.sort(key=lambda l: l.get("score", 0), reverse=True)
elif sort_option == "کمترین امتیاز":
    filtered.sort(key=lambda l: l.get("score", 0))
# "جدیدترین" already matches DB order (id DESC)

st.write("")
section_title("👥", f"لیدها ({len(filtered)})")

if not filtered:
    st.info("لیدی مطابق فیلتر پیدا نشد.")

for lead in filtered:
    lead_id = lead["id"]
    header = (
        f"{lead['name']}   ·   {lead.get('business','—')} / {lead.get('challenge','—')}"
        f"   ·   {lead.get('score', 0)}٪"
    )
    with st.expander(header):
        badge_html = status_badge_html(lead.get("status", "جدید"))
        st.markdown(badge_html, unsafe_allow_html=True)
        st.write("")

        c1, c2 = st.columns(2)
        with c1:
            st.markdown(f"**📞 راه ارتباطی:** {lead.get('contact', '—')}")
            st.markdown(f"**💼 حوزه کاری:** {lead.get('business', '—')}")
        with c2:
            st.markdown(f"**⭐ امتیاز نوا:** {lead.get('score', 0)}٪")
            st.markdown(f"**🎯 چالش اصلی:** {lead.get('challenge', '—')}")

        biz_title, biz_tip = analyze_business(lead.get("business", ""))
        chal_title, chal_tip = analyze_challenge(lead.get("challenge", ""))
        st.markdown(
            f"""
            <div class="nova-card" style="margin-top:10px;">
                <p><b>🧭 {biz_title}:</b> {biz_tip}</p>
                <p><b>🧭 {chal_title}:</b> {chal_tip}</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

        s1, s2 = st.columns([3, 1])
        with s1:
            new_status = st.selectbox(
                "تغییر وضعیت",
                STATUS_OPTIONS,
                index=STATUS_OPTIONS.index(lead.get("status", "جدید")),
                key=f"status_{lead_id}",
            )
            if new_status != lead.get("status", "جدید"):
                lead["status"] = new_status
                update_lead(lead_id, lead)
                st.rerun()
        with s2:
            st.write("")
            st.write("")
            if st.button("🗑️ حذف", key=f"del_{lead_id}"):
                delete_lead(lead_id)
                st.rerun()
