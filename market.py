import streamlit as st

from style import inject_css, brand_hero, section_title, COLORS
from data_store import load_leads, market_share, market_content_suggestion, market_sales_suggestion

inject_css()

leads = load_leads()

brand_hero("تحلیل بازار", "روندهای حوزه کاری و مشکلات مشتریان بر پایه‌ی لیدهای ثبت‌شده")

if not leads:
    st.info("برای تحلیل بازار، حداقل یک لید لازم است.")
else:
    col1, col2 = st.columns(2)

    with col1:
        section_title("💼", "محبوب‌ترین خدمات")
        for item in market_share(leads, "business"):
            st.markdown(
                f"""
                <div class="nova-card" style="margin-bottom:10px;">
                    <div class="nova-lead-head">
                        <span class="nova-lead-name">{item['label']}</span>
                        <span style="font-weight:800; color:{COLORS['green_500']};">{item['pct']}٪</span>
                    </div>
                    <p class="nova-lead-meta">{item['count']} مشتری</p>
                </div>
                """,
                unsafe_allow_html=True,
            )

    with col2:
        section_title("🎯", "مشکلات پرتکرار")
        for item in market_share(leads, "challenge"):
            st.markdown(
                f"""
                <div class="nova-card" style="margin-bottom:10px;">
                    <div class="nova-lead-head">
                        <span class="nova-lead-name">{item['label']}</span>
                        <span style="font-weight:800; color:{COLORS['navy_800']};">{item['pct']}٪</span>
                    </div>
                    <p class="nova-lead-meta">{item['count']} مشتری</p>
                </div>
                """,
                unsafe_allow_html=True,
            )

    st.write("")
    section_title("💡", "پیشنهادهای نوا")

    sug_col1, sug_col2 = st.columns(2)
    with sug_col1:
        st.markdown(
            f"""
            <div class="nova-insight">
                <div class="insight-title">📝 پیشنهاد تولید محتوا</div>
                <div>{market_content_suggestion(leads)}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with sug_col2:
        st.markdown(
            f"""
            <div class="nova-insight">
                <div class="insight-title">💰 پیشنهاد فروش</div>
                <div>{market_sales_suggestion(leads)}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
