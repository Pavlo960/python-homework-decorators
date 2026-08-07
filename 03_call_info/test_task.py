from task import call_info


@call_info
def add(a, b):
    return a + b


def run_tests():
    assert add(2, 3) == 5


if __name__ == "__main__":
    run_tests()
    print("All tests passed! ✅")
