from task import exclaim


@exclaim
def get_message():
    return "great job"


def run_tests():
    assert get_message() == "great job!!!"


if __name__ == "__main__":
    run_tests()
    print("All tests passed! ✅")
