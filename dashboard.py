import pandas as pd
import plotly.express as px
import streamlit as st

from style import inject_css, brand_hero, kpi_card, insight_card, section_title, COLORS
from data_store import load_leads, stats_summary, dashboard_insight

inject_css()

leads = load_leads()
summary = stats_summary(leads)

brand_hero("داشبورد نوا", "نمای کلی از وضعیت لیدها و بازار در یک نگاه")

col1, col2, col3, col4, col5 = st.columns(5)
with col1:
    kpi_card("👥", "تعداد لیدها", summary["total"])
with col2:
    kpi_card("⭐", "کیفیت میانگین", f"{summary['avg_score']}٪")
with col3:
    hottest_name = summary["hottest"][0]["name"] if summary["hottest"] else "—"
    kpi_card("🔥", "داغ‌ترین لید", hottest_name)
with col4:
    kpi_card("💼", "بیشترین حوزه کاری", summary["top_business"])
with col5:
    kpi_card("🎯", "پرتکرارترین مشکل", summary["top_challenge"])

st.write("")

# --- تحلیل هوشمند --------------------------------------------------------
title, body, suggestion = dashboard_insight(leads)
insight_card(title, body, tag=suggestion.splitlines()[-1].strip() if suggestion else None)

st.write("")

# --- نمودارها --------------------------------------------------------------
if leads:
    chart_col1, chart_col2 = st.columns(2)

    with chart_col1:
        st.markdown('<div class="nova-card">', unsafe_allow_html=True)
        st.markdown("#### 💼 توزیع حوزه‌های کاری")
        biz_df = pd.DataFrame(
            summary["business_counts"].most_common(), columns=["حوزه", "تعداد"]
        )
        fig = px.bar(
            biz_df,
            x="تعداد",
            y="حوزه",
            orientation="h",
            color_discrete_sequence=[COLORS["green_500"]],
        )
        fig.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font_family="Vazirmatn",
            margin=dict(l=10, r=10, t=10, b=10),
            yaxis=dict(autorange="reversed"),
        )
        st.plotly_chart(fig, width="stretch")
        st.markdown("</div>", unsafe_allow_html=True)

    with chart_col2:
        st.markdown('<div class="nova-card">', unsafe_allow_html=True)
        st.markdown("#### 🎯 توزیع مشکلات مشتریان")
        chal_df = pd.DataFrame(
            summary["challenge_counts"].most_common(), columns=["چالش", "تعداد"]
        )
        fig2 = px.pie(
            chal_df,
            names="چالش",
            values="تعداد",
            hole=0.55,
            color_discrete_sequence=[
                COLORS["navy_800"], COLORS["green_500"], COLORS["amber"],
                COLORS["blue_grey"], COLORS["red"],
            ],
        )
        fig2.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            font_family="Vazirmatn",
            margin=dict(l=10, r=10, t=10, b=10),
            legend=dict(orientation="h"),
        )
        st.plotly_chart(fig2, width="stretch")
        st.markdown("</div>", unsafe_allow_html=True)

    # --- داغ‌ترین لیدها -----------------------------------------------------
    section_title("🔥", "داغ‌ترین لیدها")
    hot_cols = st.columns(len(summary["hottest"]))
    for col, lead in zip(hot_cols, summary["hottest"]):
        with col:
            st.markdown(
                f"""
                <div class="nova-card">
                    <p class="nova-lead-name">{lead['name']}</p>
                    <p class="nova-lead-meta">{lead['business']} · {lead['challenge']}</p>
                    <p style="font-size:1.3rem; font-weight:800; color:{COLORS['green_500']};">{lead['score']}٪</p>
                    <p class="nova-lead-meta">📞 {lead.get('contact', '—')}</p>
                </div>
                """,
                unsafe_allow_html=True,
            )
else:
    st.info("هنوز لیدی ثبت نشده. لیدها به‌محض تکمیل گفتگوی «چت با نوا» اینجا نمایش داده می‌شوند.")
