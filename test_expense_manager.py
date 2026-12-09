from expense_manager import (
    add_expense,
    calculate_total_expenses,
    calculate_category_totals,
    categorize_expenses,
    get_expenses_by_category,
    get_expenses_by_date,
    delete_expense,
    save_expenses,
    load_expenses,
    validate_amount,
    validate_date,
    validate_expense
)


def test_add_expense():
    expense = add_expense("Lunch", 2500, "Food", "2026-12-09")

    assert expense["description"] == "Lunch"
    assert expense["amount"] == 2500
    assert expense["category"] == "Food"


def test_calculate_total_expenses():
    expenses = [
        add_expense("Lunch", 2500, "Food", "2026-12-09"),
        add_expense("Transport", 1500, "Transport", "2026-12-09")
    ]

    assert calculate_total_expenses(expenses) == 4000


def test_calculate_category_totals():
    expenses = [
        add_expense("Lunch", 2500, "Food", "2026-12-09"),
        add_expense("Snacks", 1000, "Food", "2026-12-09"),
        add_expense("Bus", 1500, "Transport", "2026-12-09")
    ]

    assert calculate_category_totals(expenses) == {
        "Food": 3500,
        "Transport": 1500
    }


def test_get_expenses_by_category():
    expenses = [
        add_expense("Lunch", 2500, "Food", "2026-12-09"),
        add_expense("Bus", 1500, "Transport", "2026-12-09")
    ]

    assert len(get_expenses_by_category(expenses, "food")) == 1


def test_get_expenses_by_date():
    expenses = [
        add_expense("Lunch", 2500, "Food", "2026-12-09"),
        add_expense("Bus", 1500, "Transport", "2026-12-08")
    ]

    assert len(get_expenses_by_date(expenses, "2026-12-09")) == 1


def test_delete_expense():
    expenses = [
        add_expense("Lunch", 2500, "Food", "2026-12-09"),
        add_expense("Bus", 1500, "Transport", "2026-12-09")
    ]

    updated = delete_expense(expenses, 0)

    assert len(updated) == 1
    assert updated[0]["description"] == "Bus"

def test_categorize_expenses():
    expenses = [
        add_expense("Lunch", 2500, "Food", "2026-12-09"),
        add_expense("Snacks", 1000, "Food", "2026-12-09"),
        add_expense("Bus", 1500, "Transport", "2026-12-09")
    ]

    result = categorize_expenses(expenses)

    assert len(result["Food"]) == 2
    assert len(result["Transport"]) == 1



def test_save_and_load_expenses(tmp_path):
    filename = tmp_path / "test_expenses.csv"

    expenses = [
        add_expense("Lunch", 2500, "Food", "2026-12-09"),
        add_expense("Transport", 1500, "Transport", "2026-12-09")
    ]

    save_expenses(expenses, filename)
    loaded_expenses = load_expenses(filename)

    assert len(loaded_expenses) == 2
    assert loaded_expenses[0]["description"] == "Lunch"
    assert loaded_expenses[0]["amount"] == 2500


def test_load_expenses_when_file_does_not_exist(tmp_path):
    filename = tmp_path / "missing.csv"

    expenses = load_expenses(filename)

    assert expenses == []    

def test_validate_amount():
    assert validate_amount("2500") is True
    assert validate_amount("0") is False
    assert validate_amount("-500") is False
    assert validate_amount("hello") is False


def test_validate_date():
    assert validate_date("2026-12-09") is True
    assert validate_date("09-12-2026") is False
    assert validate_date("2026-15-40") is False


def test_validate_expense():
    assert validate_expense("Lunch", "2500", "Food") is True
    assert validate_expense("", "2500", "Food") is False
    assert validate_expense("Lunch", "2500", "") is False
    assert validate_expense("Lunch", "-500", "Food") is False

def test_delete_expense_with_negative_index():
    expenses = [
        add_expense("Lunch", 2500, "Food", "2026-12-09"),
        add_expense("Bus", 1500, "Transport", "2026-12-09")
    ]

    updated = delete_expense(expenses, -1)

    assert len(updated) == 2


def test_delete_expense_with_invalid_index():
    expenses = [
        add_expense("Lunch", 2500, "Food", "2026-12-09")
    ]

    updated = delete_expense(expenses, 5)

    assert len(updated) == 1
    assert updated[0]["description"] == "Lunch"

def test_expenses_remain_saved_after_multiple_sessions(tmp_path):
    filename = tmp_path / "expenses.csv"

    first_session = [
        add_expense("Lunch", 2500, "Food", "2026-12-09")
    ]

    save_expenses(first_session, filename)

    second_session = load_expenses(filename)

    second_session.append(
        add_expense("Transport", 1500, "Transport", "2026-12-09")
    )

    save_expenses(second_session, filename)

    third_session = load_expenses(filename)

    assert len(third_session) == 2
    assert third_session[0]["description"] == "Lunch"
    assert third_session[1]["description"] == "Transport"