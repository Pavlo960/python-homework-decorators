from task import timestamp


@timestamp
def get_price():
    return 100


def run_tests():
    assert get_price() == 100


if __name__ == "__main__":
    run_tests()
    print("All tests passed! ✅")
