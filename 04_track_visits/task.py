import functools


def track_visits(func):
    """
    Декоратор, який рахує, скільки разів викликали задекоровану функцію,
    і щоразу друкує "Page viewed {N} times". Використай nonlocal -
    той самий патерн, що й у вікторині з балами на уроці.

    Кожна ОКРЕМА задекорована функція повинна мати свій власний,
    незалежний лічильник.

    Приклад:
    @track_visits
    def show_page():
        return "Welcome!"

    show_page()  # Page viewed 1 times
    show_page()  # Page viewed 2 times
    """
    pass  # видали цей рядок і напиши свій код
