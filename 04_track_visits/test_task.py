from task import track_visits


@track_visits
def show_page():
    return "Welcome!"


@track_visits
def show_other_page():
    return "Other page"


def run_tests():
    assert show_page() == "Welcome!"
    assert show_page() == "Welcome!"
    # переконайся, що лічильники незалежні один від одного
    assert show_other_page() == "Other page"


if __name__ == "__main__":
    run_tests()
    print("All tests passed! ✅")
