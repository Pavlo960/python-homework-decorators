from task import multi_counter


@multi_counter
def get_status():
    return "OK"


def run_tests():
    assert get_status() == "OK (called 1 times)"
    assert get_status() == "OK (called 2 times)"


if __name__ == "__main__":
    run_tests()
    print("All tests passed! ✅")
