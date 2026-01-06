from datetime import date, timedelta
from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup

def build_calendar(booked_dates):
    today = date.today()
    start_day = today + timedelta(days=1)
    max_days = 14

    kb = []

    # Шапка
    header = ["Пн", "Вт", "Ср", "Чт", "Пт", "Сб", "Нд"]
    kb.append([InlineKeyboardButton(text=d, callback_data="ignore") for d in header])

    days_added = 0
    current_day = start_day

    # Сдвиг первой недели
    week = [None] * current_day.weekday()

    while days_added < max_days:
        if current_day.weekday() == 6:
            # воскресенье — всегда пусто
            week.append(None)
        else:
            if current_day in booked_dates:
                week.append(None)
            else:
                week.append(current_day)
                days_added += 1

        if len(week) == 7:
            kb.append(_build_row(week))
            week = []

        current_day += timedelta(days=1)

    if week:
        while len(week) < 7:
            week.append(None)
        kb.append(_build_row(week))

    return InlineKeyboardMarkup(inline_keyboard=kb)


def _build_row(week):
    row = []
    for d in week:
        if d is None:
            row.append(InlineKeyboardButton(text=" ", callback_data="ignore"))
        else:
            row.append(
                InlineKeyboardButton(
                    text=str(d.day),
                    callback_data=f"date_{d.isoformat()}"
                )
            )
    return row
