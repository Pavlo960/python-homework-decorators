import functools


def exclaim(func):
    """
    Декоратор, який бере РЕЗУЛЬТАТ функції (рядок) і додає "!!!" в кінець.

    Приклад:
    @exclaim
    def get_message():
        return "great job"

    get_message() -> "great job!!!"
    """
    pass  # видали цей рядок і напиши свій код
