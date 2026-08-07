import functools
import time


def combo_logger(func):
    """
    Декоратор, що поєднує кілька речей одразу:
    1. Друкує "Called {назва} with args={args}, kwargs={kwargs}" ДО виклику
    2. Заміряє час виконання (time.perf_counter())
    3. Друкує "Result: {результат}" ПІСЛЯ виклику
    4. Друкує "{назва} took {час:.4f} seconds"
    5. Повертає результат

    Приклад:
    @combo_logger
    def multiply(a, b):
        return a * b

    multiply(3, 4)
    # Called multiply with args=(3, 4), kwargs={}
    # Result: 12
    # multiply took 0.0000 seconds
    # -> 12
    """
    pass  # видали цей рядок і напиши свій код
