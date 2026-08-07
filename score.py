def calculate_score(business, challenge):
    score = 50

    if business in ["خدمات", "فروشگاه", "آموزش"]:
        score += 20

    if challenge == "اعتمادسازی":
        score += 10
    elif challenge == "دیده شدن":
        score += 15
    elif challenge == "مشتری":
        score += 20

    return min(score, 100)


def stars(score):
    number = score // 20
    return "⭐" * number + "☆" * (5 - number)


def score_message(score):
    if score >= 80:
        return "تو مسیر خوبی هستی؛ حالا باید روی حرفه‌ای‌تر شدن و رشد تمرکز کنیم 🌱"
    elif score >= 60:
        return "پایه خوبی داری، اما چند بخش نیاز به تقویت دارد."
    else:
        return "اول باید مسیر کسب‌وکار و حضور دیجیتال را بهتر بسازیم."
