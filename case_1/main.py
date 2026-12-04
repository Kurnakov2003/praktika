"""Кейс 1. Информация о дате рождения и цифры из звёздочек."""

import calendar
from datetime import date


DAYS = (
    "понедельник", "вторник", "среда", "четверг",
    "пятница", "суббота", "воскресенье",
)
DIGITS = {
    "0": ("***", "* *", "* *", "* *", "***"),
    "1": (" * ", "** ", " * ", " * ", "***"),
    "2": ("***", "  *", "***", "*  ", "***"),
    "3": ("***", "  *", "***", "  *", "***"),
    "4": ("* *", "* *", "***", "  *", "  *"),
    "5": ("***", "*  ", "***", "  *", "***"),
    "6": ("***", "*  ", "***", "* *", "***"),
    "7": ("***", "  *", "  *", "  *", "  *"),
    "8": ("***", "* *", "***", "* *", "***"),
    "9": ("***", "* *", "***", "  *", "***"),
    " ": ("   ", "   ", "   ", "   ", "   "),
}


def weekday(birthday):
    """Возвращает день недели на русском языке."""
    return DAYS[birthday.weekday()]


def is_leap_year(year):
    return calendar.isleap(year)


def calculate_age(birthday, today=None):
    """Полных лет; для 29 февраля в обычный год возраст меняется 1 марта."""
    today = today or date.today()
    if birthday > today:
        raise ValueError("Дата рождения не может быть в будущем.")
    return today.year - birthday.year - (
        (today.month, today.day) < (birthday.month, birthday.day)
    )


def draw_date(birthday):
    text = f"{birthday.day:02d} {birthday.month:02d} {birthday.year:04d}"
    return "\n".join(
        " ".join(DIGITS[char][row] for char in text) for row in range(5)
    )


def main():
    print("Дата рождения")
    while True:
        try:
            day = int(input("Введите день: "))
            month = int(input("Введите месяц: "))
            year = int(input("Введите год: "))
            birthday = date(year, month, day)
            age = calculate_age(birthday)
            break
        except ValueError as error:
            print(f"Некорректная дата: {error} Попробуйте ещё раз.\n")
        except (EOFError, KeyboardInterrupt):
            print("\nВвод завершён.")
            return
    print(f"День недели: {weekday(birthday)}")
    print("Високосный год:", "да" if is_leap_year(year) else "нет")
    print(f"Полных лет: {age}")
    print("\nДата рождения (дд мм гггг):")
    print(draw_date(birthday))


if __name__ == "__main__":
    main()
