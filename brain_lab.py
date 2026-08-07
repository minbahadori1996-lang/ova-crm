import streamlit as st

from style import inject_css, brand_hero, section_title, insight_card
from data_store import load_leads, stats_summary, market_share
from brain import analyze_business, analyze_challenge
from personality import get_personality
from recommendation import get_recommendation
from score import calculate_score, stars, score_message

inject_css()

leads = load_leads()

brand_hero("مغز نوا", "همان منطقی که در گفتگو با مشتری استفاده می‌شود، اینجا دوباره اجرا می‌شود")

# --- برداشت از داده‌های واقعی --------------------------------------------
section_title("📥", "ورودی: لیدهای واقعی")

if not leads:
    st.info("هنوز لیدی ثبت نشده؛ به محض ثبت لید، نوا اینجا نتیجه‌گیری می‌کند.")
else:
    summary = stats_summary(leads)
    share = market_share(leads, "business")
    top_share = share[0] if share else None

    if top_share:
        body = (
            f"{top_share['count']} مشتری اخیر مربوط به حوزه‌ی «{top_share['label']}» بوده‌اند "
            f"({top_share['pct']}٪ از کل لیدها)."
        )
        content_idea = get_recommendation(summary["top_challenge"]).strip().splitlines()
        content_idea = content_idea[-1] if content_idea else ""
        insight_card(
            f"خروجی نوا از {summary['total']} لید",
            body,
            tag=content_idea,
        )

st.write("")
st.write("")

# --- تست زنده‌ی منطق ارزیابی ---------------------------------------------
section_title("🧪", "آزمایش زنده‌ی منطق نوا")
st.caption("یک حوزه کاری و یک چالش انتخاب کن تا نوا دقیقاً همان چیزی را نشان دهد که به مشتری واقعی می‌گوید.")

c1, c2 = st.columns(2)
with c1:
    test_business = st.selectbox(
        "حوزه کاری", ["فروشگاه", "خدمات", "آموزش", "تازه شروع کردم", "سایر"], key="brain_biz"
    )
with c2:
    test_challenge = st.selectbox(
        "چالش اصلی", ["اعتمادسازی", "مشتری", "دیده شدن", "شروع", "سایر"], key="brain_chal"
    )

if st.button("🌱 اجرای تحلیل نوا"):
    biz_title, biz_tip = analyze_business(test_business)
    chal_title, chal_tip = analyze_challenge(test_challenge)
    personality_text = get_personality(test_business, test_challenge)
    recommendation_text = get_recommendation(test_challenge)
    score = calculate_score(test_business, test_challenge)

    r1, r2 = st.columns([1, 2])
    with r1:
        st.markdown(
            f"""
            <div class="nova-kpi">
                <div class="kpi-icon">⭐</div>
                <div class="kpi-label">امتیاز نوا</div>
                <div class="kpi-value">{score}٪</div>
                <div class="kpi-sub">{stars(score)}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with r2:
        st.markdown(
            f"""
            <div class="nova-card">
                <p>{score_message(score)}</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown(
        f"""
        <div class="nova-card">
            <h4>🧭 تحلیل حوزه و چالش</h4>
            <p><b>{biz_title}:</b> {biz_tip}</p>
            <p><b>{chal_title}:</b> {chal_tip}</p>
        </div>
        <div class="nova-card">
            <h4>🌱 شخصیت نوا</h4>
            <p>{personality_text}</p>
        </div>
        <div class="nova-insight">
            <div class="insight-title">🎁 پیشنهاد نوا</div>
            <div>{recommendation_text}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )
