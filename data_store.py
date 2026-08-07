"""
لایه‌ی داده‌ی Nova CRM
دیتابیس: SQLite (nova.db) — جایگزین leads.json قبلی، با مهاجرت خودکار
"""

import json
from collections import Counter

from recommendation import get_recommendation
import db

DEFAULT_BRAND = {
    "name": "minabweb",
    "tagline": "طراحی سایت با مسیر درست، قبل از هر تصمیمی",
    "bot_name": "نوا",
}


# ---------------------------------------------------------------------------
# لیدها
# ---------------------------------------------------------------------------

def load_leads():
    return db.fetch_leads()


def add_lead(lead):
    lead.setdefault("status", "جدید")
    return db.insert_lead(lead)


def update_lead(lead_id, updated_fields):
    db.update_lead_row(lead_id, updated_fields)


def delete_lead(lead_id):
    db.delete_lead_row(lead_id)


def clear_leads():
    db.clear_leads_table()


# ---------------------------------------------------------------------------
# کاربران (حافظه‌ی گفتگو)
# ---------------------------------------------------------------------------

def find_user(name):
    return db.find_user_row(name)


def remember_user(user):
    db.insert_user_row(user)


# ---------------------------------------------------------------------------
# آمار و تحلیل
# ---------------------------------------------------------------------------

def stats_summary(leads):
    if not leads:
        return {
            "total": 0,
            "avg_score": 0,
            "top_business": "—",
            "top_challenge": "—",
            "hottest": [],
            "business_counts": Counter(),
            "challenge_counts": Counter(),
        }

    scores = [l.get("score", 0) for l in leads]
    businesses = Counter(l.get("business", "نامشخص") for l in leads)
    challenges = Counter(l.get("challenge", "نامشخص") for l in leads)
    hottest = sorted(leads, key=lambda l: l.get("score", 0), reverse=True)[:3]

    return {
        "total": len(leads),
        "avg_score": round(sum(scores) / len(scores)),
        "top_business": businesses.most_common(1)[0][0],
        "top_challenge": challenges.most_common(1)[0][0],
        "hottest": hottest,
        "business_counts": businesses,
        "challenge_counts": challenges,
    }


def market_share(leads, key):
    counter = Counter(l.get(key, "نامشخص") for l in leads)
    total = sum(counter.values()) or 1
    return [
        {"label": label, "count": count, "pct": round(count / total * 100)}
        for label, count in counter.most_common()
    ]


def dashboard_insight(leads):
    if not leads:
        return (
            "هنوز لیدی ثبت نشده.",
            "به محض ثبت اولین مشتری، نوا اینجا تحلیلش را نشان می‌دهد.",
            None,
        )

    summary = stats_summary(leads)
    top_challenge = summary["top_challenge"]
    share = market_share(leads, "challenge")
    top_pct = share[0]["pct"] if share else 0

    body = (
        f"{top_pct}٪ از مشتریان اخیر دغدغه‌ی «{top_challenge}» داشته‌اند. "
        f"حوزه‌ی غالب لیدها هم «{summary['top_business']}» است."
    )

    suggestion = get_recommendation(top_challenge).strip()

    return (f"تحلیل نوا از {summary['total']} لید ثبت‌شده", body, suggestion)


def market_content_suggestion(leads):
    summary = stats_summary(leads)
    top_challenge = summary["top_challenge"]
    return get_recommendation(top_challenge).strip()


def market_sales_suggestion(leads):
    summary = stats_summary(leads)
    if summary["total"] == 0:
        return "به محض ثبت لید، پیشنهاد فروش نوا اینجا نمایش داده می‌شود."

    return (
        f"روی مشتریانی با حوزه‌ی «{summary['top_business']}» و دغدغه‌ی «{summary['top_challenge']}» "
        "تمرکز کن؛ بیشترین شباهت را به لیدهای داغ فعلی دارند و احتمال تبدیل‌شدنشان بالاتر است."
    )


# ---------------------------------------------------------------------------
# برند (ذخیره در جدول settings)
# ---------------------------------------------------------------------------

def load_brand():
    raw = db.get_setting("brand_config")
    merged = dict(DEFAULT_BRAND)
    if raw:
        try:
            merged.update(json.loads(raw))
        except json.JSONDecodeError:
            pass
    return merged


def save_brand(brand):
    db.set_setting("brand_config", json.dumps(brand, ensure_ascii=False))
