"""Кейс 4. Минимальный оконный калькулятор на Python/Tkinter."""
from decimal import Decimal, DecimalException, InvalidOperation, localcontext
import tkinter as tk


def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        raise ZeroDivisionError("Деление на ноль невозможно.")
    return a / b


def parse_number(text):
    text = text.strip().replace(",", ".")
    if not text:
        raise ValueError("Введите два числа.")
    try:
        number = Decimal(text)
    except InvalidOperation as error:
        raise ValueError("Введите корректные числа, а не текст.") from error
    if not number.is_finite():
        raise ValueError("Введите конечные числа.")
    return number


def calculate(first, second, operation):
    a, b = parse_number(first), parse_number(second)
    with localcontext() as context:
        context.prec = 28
        return operation(a, b)


def main():
    root = tk.Tk()
    root.title("Кейс 4 — Калькулятор")
    root.configure(bg="#e8eef7")
    root.resizable(False, False)
    frame = tk.Frame(root, bg="#e8eef7", padx=24, pady=24)
    frame.pack()
    tk.Label(frame, text="Калькулятор", font=("Arial", 20, "bold"),
             bg="#e8eef7", fg="#203854").grid(row=0, column=0, columnspan=2, pady=(0, 16))
    entries = []
    for index, text in enumerate(("Первое число", "Второе число")):
        tk.Label(frame, text=text, bg="#e8eef7").grid(
            row=1, column=index, sticky="w", padx=4)
        entry = tk.Entry(frame, width=19, font=("Arial", 12))
        entry.grid(row=2, column=index, padx=4, pady=(5, 16), ipady=5)
        entries.append(entry)
    result = tk.StringVar(value="")

    def show_result(operation):
        try:
            value = calculate(entries[0].get(), entries[1].get(), operation)
            result.set(str(value))
        except (ValueError, ZeroDivisionError) as error:
            result.set(f"Ошибка: {error}")
        except (DecimalException, OverflowError):
            result.set("Ошибка: числа слишком велики для вычисления.")

    operations = (
        ("сумма", add), ("разность", subtract),
        ("произведение", multiply), ("деление", divide),
    )
    for index, (title, operation) in enumerate(operations):
        tk.Button(
            frame, text=title, font=("Arial", 12), bg="#2e557e", fg="white",
            command=lambda action=operation: show_result(action),
        ).grid(row=3 + index // 2, column=index % 2,
               sticky="ew", padx=4, pady=4, ipady=5)
    tk.Label(frame, text="Результат", bg="#e8eef7").grid(
        row=5, column=0, columnspan=2, pady=(15, 5))
    tk.Label(
        frame, textvariable=result, bg="white", fg="#18283b",
        font=("Arial", 12), width=34, height=3, wraplength=320,
        relief="sunken",
    ).grid(row=6, column=0, columnspan=2, padx=4, sticky="ew")
    entries[0].focus_set()
    root.mainloop()


if __name__ == "__main__":
    main()
