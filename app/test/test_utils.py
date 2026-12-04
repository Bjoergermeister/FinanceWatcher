from __future__ import annotations

from datetime import date
from unittest import TestCase

from app.utils.dates import add_to_date, DateUnits

class AddToDateTestCase(TestCase):
    def test_unitIsYear_addOneYear_returnedDateIsCorrect(self: AddToDateTestCase) -> None:
        today = date.today()

        new_date = add_to_date(today, DateUnits.YEAR, 1)
        self.assertEqual(today.year + 1, new_date.year)
        self.assertEqual(today.month, new_date.month)
        self.assertEqual(today.day, new_date.day)

    def test_unitIsYear_addMultipleYears_returnedDateIsCorrect(self: AddToDateTestCase) -> None:
        today = date.today()

        new_date = add_to_date(today, DateUnits.YEAR, 3)
        self.assertEqual(today.year + 3, new_date.year)
        self.assertEqual(today.month, new_date.month)
        self.assertEqual(today.day, new_date.day)

    def test_unitIsMonth_isNovember_addsOneMonth_returnsDezember(self: AddToDateTestCase) -> None:
        start_date = date(2026, 11, 1)
        new_date = add_to_date(start_date, DateUnits.MONTH, 1)
        self.assertEqual(2026, new_date.year)
        self.assertEqual(12, new_date.month)
        self.assertEqual(1, new_date.day)

    def test_unitIsMonth_addOneMonth_doesNotAdvanceAYear_returnedDateIsCorrect(self: AddToDateTestCase) -> None:
        original_date = date(2026, 5, 3)

        new_date = add_to_date(original_date, DateUnits.MONTH, 1)
        self.assertEqual(original_date.year, new_date.year)
        self.assertEqual(original_date.month + 1, new_date.month)
        self.assertEqual(original_date.day, new_date.day)

    def test_unitIsMonth_addOneMonth_advancesAYear_returnedDateIsCorrect(self: AddToDateTestCase) -> None:
        original_date = date(2026, 12, 3)

        new_date = add_to_date(original_date, DateUnits.MONTH, 1)
        self.assertEqual(original_date.year + 1, new_date.year)
        self.assertEqual(1, new_date.month)
        self.assertEqual(original_date.day, new_date.day)

    def test_unitIsMonth_addMultipleMonths_doesNotAdvanceAYear_returnedDateIsCorrect(self: AddToDateTestCase) -> None:
        original_date = date(2026, 5, 3)

        new_date = add_to_date(original_date, DateUnits.MONTH, 3)
        self.assertEqual(original_date.year, new_date.year)
        self.assertEqual(original_date.month + 3, new_date.month)
        self.assertEqual(original_date.day, new_date.day)

    def test_unitIsMonth_addMultipleMonths_advancesOneYear_returnedDateIsCorrect(self: AddToDateTestCase) -> None:
        original_date = date(2026, 10, 3)

        new_date = add_to_date(original_date, DateUnits.MONTH, 3)
        self.assertEqual(original_date.year + 1, new_date.year)
        self.assertEqual(1, new_date.month)
        self.assertEqual(original_date.day, new_date.day)

    def test_unitIsMonth_addMultipleMonths_advancesMultipleYears_returnedDateIsCorrect(self: AddToDateTestCase) -> None:
        original_date = date(2026, 10, 3)

        new_date = add_to_date(original_date, DateUnits.MONTH, 25)
        self.assertEqual(original_date.year + 2, new_date.year)
        self.assertEqual(11, new_date.month)
        self.assertEqual(original_date.day, new_date.day)

    def test_unitIsDay_addOneDay_doesNotAdvance_returnedDateIsCorrect(self: AddToDateTestCase) -> None:
        original_date = date(2026, 10, 3)

        new_date = add_to_date(original_date, DateUnits.DAY, 1)
        self.assertEqual(original_date.year, new_date.year)
        self.assertEqual(original_date.month, new_date.month)
        self.assertEqual(original_date.day + 1, new_date.day)

    def test_unitIsDay_addMultipleDays_doesNotAdvance_returnedDateIsCorrect(self: AddToDateTestCase) -> None:
        original_date = date(2026, 10, 3)

        new_date = add_to_date(original_date, DateUnits.DAY, 3)
        self.assertEqual(original_date.year, new_date.year)
        self.assertEqual(original_date.month, new_date.month)
        self.assertEqual(original_date.day + 3, new_date.day)

    def test_unitIsDay_addMultipleDays_advancesAMonth_returnedDateIsCorrect(self: AddToDateTestCase) -> None:
        original_date = date(2026, 10, 3)

        new_date = add_to_date(original_date, DateUnits.DAY, 30)
        self.assertEqual(original_date.year, new_date.year)
        self.assertEqual(original_date.month + 1, new_date.month)
        self.assertEqual(2, new_date.day)

    def test_unitIsDay_addMultipleDays_advancesAYear_returnedDateIsCorrect(self: AddToDateTestCase) -> None:
        original_date = date(2026, 10, 3)

        new_date = add_to_date(original_date, DateUnits.DAY, 90)
        self.assertEqual(original_date.year + 1, new_date.year)
        self.assertEqual(1, new_date.month)
        self.assertEqual(1, new_date.day)