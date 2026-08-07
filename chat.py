
import streamlit as st

from style import inject_css, chat_bubble
from data_store import find_user, remember_user, add_lead
from brain import analyze_challenge
from personality import get_personality
from recommendation import get_recommendation
from score import calculate_score, stars, score_message
from cta import get_cta
import bot_messages as messages

inject_css()
st.markdown(
    """
    <div style="padding-bottom: 14px; margin-bottom: 10px; border-bottom: 1px solid #E5E7EB;">
        <div style="font-size:1.15rem; font-weight:800; color:#1F2937;">💬 چت با نوا</div>
    </div>
    """,
    unsafe_allow_html=True,
)

BUSINESS_OPTIONS = ["فروشگاه", "خدمات", "آموزش", "تازه شروع کردم"]
CHALLENGE_OPTIONS = ["اعتمادسازی", "مشتری", "دیده شدن", "شروع"]


def _init_state():
    if "nova_step" not in st.session_state:
        st.session_state.nova_step = "name"
    if "nova_log" not in st.session_state:
        st.session_state.nova_log = []
    if "nova_data" not in st.session_state:
        st.session_state.nova_data = {}


def _say(role, text):
    st.session_state.nova_log.append({"role": role, "text": text})


def _reset():
    st.session_state.nova_step = "name"
    st.session_state.nova_log = []
    st.session_state.nova_data = {}


_init_state()

if not st.session_state.nova_log:
    _say("bot", messages.welcome_message.strip())

# --- تاریخچه‌ی گفتگو تا این لحظه ------------------------------------------
for entry in st.session_state.nova_log:
    chat_bubble(entry["role"], entry["text"])

st.write("")

# --- مرحله: نام -------------------------------------------------------------
if st.session_state.nova_step == "name":
    with st.form("nova_name_form"):
        name = st.text_input("اسمت چیه؟ 😊")
        submitted = st.form_submit_button("شروع گفتگو")

    if submitted and name.strip():
        name = name.strip()
        st.session_state.nova_data["name"] = name
        _say("user", name)

        old_user = find_user(name)
        st.session_state.nova_data["old_user"] = old_user

        if old_user:
            _say(
                "bot",
                messages.returning_user_message.format(
                    name=name,
                    business=old_user.get("business", "—"),
                    light=old_user.get("light", "—"),
                ).strip(),
            )
        else:
            _say("bot", messages.new_user_message.format(name=name).strip())

        st.session_state.nova_step = "business"
        st.rerun()

# --- مرحله: حوزه فعالیت -----------------------------------------------------
elif st.session_state.nova_step == "business":
    st.markdown("##### ✨ حوزه فعالیتت چیه؟")
    cols = st.columns(len(BUSINESS_OPTIONS))
    for col, option in zip(cols, BUSINESS_OPTIONS):
        with col:
            if st.button(option, key=f"biz_{option}", use_container_width=True):
                st.session_state.nova_data["business"] = option
                _say("user", option)
                st.session_state.nova_step = "challenge"
                st.rerun()

# --- مرحله: چالش اصلی --------------------------------------------------------
elif st.session_state.nova_step == "challenge":
    st.markdown("##### 🔦 بزرگ‌ترین چالشت الان چیه؟")
    cols = st.columns(len(CHALLENGE_OPTIONS))
    for col, option in zip(cols, CHALLENGE_OPTIONS):
        with col:
            if st.button(option, key=f"chal_{option}", use_container_width=True):
                st.session_state.nova_data["challenge"] = option
                _say("user", option)

                data = st.session_state.nova_data
                name = data["name"]
                business = data["business"]
                challenge = option

                light, challenge_suggestion = analyze_challenge(challenge)
                personality_message = get_personality(business, challenge)
                digital_score = calculate_score(business, challenge)
                score_text = score_message(digital_score)
                digital_stars = stars(digital_score)
                recommendation = get_recommendation(challenge)
                cta_message = get_cta()

                data["light"] = light
                data["score"] = digital_score

                remember_user(
                    {"name": name, "business": business, "challenge": challenge, "light": light}
                )

                _say("bot", personality_message.strip())
                _say(
                    "bot",
                    messages.final_message.format(
                        name=name, business=business, light=light,
                        suggestion=challenge_suggestion,
                    ).strip(),
                )
                _say(
                    "bot",
                    f"✨ ارزیابی نوا:\n\nآمادگی دیجیتال:\n{digital_stars}\n\nدرصد آمادگی:\n{digital_score}٪",
                )
                _say("bot", f"تفسیر نوا:\n\n{score_text}")
                _say("bot", recommendation.strip())
                _say("bot", cta_message.strip())

                st.session_state.nova_step = "contact"
                st.rerun()

# --- مرحله: راه ارتباطی ------------------------------------------------------
elif st.session_state.nova_step == "contact":
    with st.form("nova_contact_form"):
        contact = st.text_input(messages.ask_contact_message)
        submitted = st.form_submit_button("ثبت نهایی")

    if submitted and contact.strip():
        data = st.session_state.nova_data
        _say("user", contact.strip())

        add_lead(
            {
                "name": data["name"],
                "business": data["business"],
                "challenge": data["challenge"],
                "score": data["score"],
                "contact": contact.strip(),
                "status": "جدید",
            }
        )

        _say("bot", messages.thanks_message.format(name=data["name"]).strip())
        st.session_state.nova_step = "done"
        st.rerun()

# --- پایان --------------------------------------------------------------
elif st.session_state.nova_step == "done":
    if st.button("🔄 شروع یک گفتگوی جدید"):
        _reset()
        st.rerun()
