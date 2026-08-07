from task import combo_logger


@combo_logger
def multiply(a, b):
    return a * b


def run_tests():
    assert multiply(3, 4) == 12


if __name__ == "__main__":
    run_tests()
    print("All tests passed! ✅")
