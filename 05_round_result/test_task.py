from task import round_result


@round_result
def divide(a, b):
    return a / b


def run_tests():
    assert divide(10, 3) == 3.33


if __name__ == "__main__":
    run_tests()
    print("All tests passed! ✅")
