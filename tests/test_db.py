
import pytest
import csv
import db


@pytest.fixture
def test_database(tmp_path, monkeypatch):
    test_path = tmp_path / "test_expenses.db"
    monkeypatch.setattr(db, "DB_PATH", test_path)
    db.create_table()
    return test_path


def test_add_expense(test_database):
    result = db.add_expense(
        "2026-12-15", "Food", "Snacks", 100
    )

    expenses = db.get_all()

    assert result is True
    assert len(expenses) == 1
    assert expenses[0]["amount"] == 100


def test_duplicate_expense(test_database):
    db.add_expense("2026-12-15", "Food", "Snacks", 100)

    result = db.add_expense(
        "2026-12-15", "Food", "Snacks", 100
    )

    assert result is False
    assert len(db.get_all()) == 1


def test_category_totals(test_database):
    db.add_expense("2026-12-01", "Food", "Lunch", 100)
    db.add_expense("2026-12-02", "Food", "Dinner", 200)
    db.add_expense("2026-12-03", "Travel", "Metro", 50)

    totals = {
        row["category"]: row["total"]
        for row in db.totals_by_category()
    }

    assert totals["Food"] == 300
    assert totals["Travel"] == 50


def test_month_filter(test_database):
    db.add_expense("2026-12-01", "Food", "Lunch", 100)
    db.add_expense("2026-11-01", "Travel", "Metro", 50)

    expenses = db.get_all("2026-12")

    assert len(expenses) == 1
    assert expenses[0]["category"] == "Food"


def test_invalid_amount(test_database):
    with pytest.raises(ValueError):
        db.add_expense("2026-12-15", "Food", "Snacks", "invalid")
