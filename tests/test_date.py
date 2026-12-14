# pylint: disable=duplicate-code
"""
test for Datetime()
"""

import unittest
import json
import time

from datetime import datetime, timedelta
from stricto import (
    Datetime,
    StrictoEncoder,
    STypeError,
    SConstraintError,
    SError,
    Dict,
    SFilter,
    Operator,
)


def strptime(_o, value, _old_value):
    """
    return the value if par, or value +1
    """
    if isinstance(value, (Datetime, datetime)):
        return value
    if isinstance(value, str):
        return datetime.strptime(value, "%Y/%m/%d")
    return None


def check_before_june(_o, value, _old_value) -> bool:
    """
    return true if pair
    """
    return value.month < 7


class TestDate(unittest.TestCase):  # pylint: disable=too-many-public-methods
    """
    Test on Datetime
    """

    def __init__(self, m):
        unittest.TestCase.__init__(self, m)
        self.on_change_bool = False

    def test_error_type(self):
        """
        Test error of type
        """
        a = Datetime()
        with self.assertRaises(STypeError) as e:
            a.set(12.3)
        self.assertEqual(
            e.exception.to_string(), '$: Must be a datetime (value="12.3")'
        )

    def test_default(self):
        """
        Test default value
        """
        now = datetime.now().replace(microsecond=0)
        a = Datetime()
        self.assertEqual(a, None)
        a = Datetime(default=now)
        b = a + timedelta(days=1)
        self.assertEqual(a, now)
        self.assertGreater(b, a)

    def test_min(self):
        """
        Test min
        """
        five_min_ago = datetime.now() - timedelta(minutes=5)
        with self.assertWarns(SyntaxWarning):
            a = Datetime(min=five_min_ago)
        with self.assertRaises(SConstraintError) as e:
            a.set(datetime.now() - timedelta(minutes=6))
        self.assertEqual(
            e.exception.args[0], '{0}: Must be above Minimal (value="{value}")'
        )

    def test_max(self):
        """
        Test max
        """
        with self.assertWarns(SyntaxWarning):
            a = Datetime(max=datetime.now())
        with self.assertRaises(SConstraintError) as e:
            a.set(datetime.now() + timedelta(minutes=6))
        self.assertEqual(
            e.exception.args[0], '{0}: Must be below Maximal (value="{value}")'
        )

    def test_copy(self):
        """
        Test ref and copy()
        """
        with self.assertWarns(SyntaxWarning):
            a = Datetime(max=datetime.now() + timedelta(minutes=1))
        a.set_now()
        b = a.copy()
        self.assertEqual(b, a)
        with self.assertRaises(SConstraintError) as e:
            b.set(a + timedelta(minutes=10))
        self.assertEqual(
            e.exception.args[0], '{0}: Must be below Maximal (value="{value}")'
        )

    def test_comparison(self):
        """
        test comparison operators
        """
        a = Datetime()
        a.set_now()
        b = Datetime()
        b.set(a)
        self.assertEqual(b, a)
        b.set(a + timedelta(10))
        self.assertNotEqual(b, a)
        self.assertGreater(b, a)
        self.assertLess(a, b)
        self.assertGreaterEqual(b, a)
        self.assertLessEqual(a, b)
        self.assertLessEqual(a, datetime.now() + timedelta(minutes=1))

    def test_object_affectation(self):
        """
        Test __add__
        """
        with self.assertWarns(SyntaxWarning):
            a = Datetime(max=datetime.now() + timedelta(minutes=1))
        a.set_now()
        b = Datetime()
        b.set_now()
        with self.assertRaises(TypeError) as e:
            print(a + b)
        self.assertEqual(
            e.exception.args[0],
            "unsupported operand type(s) for +: 'datetime.datetime' and 'datetime.datetime'",
        )

    def notest_transform(self):
        """
        Test transform= option
        """
        a = Datetime(transform=strptime)
        a.set("2025/01/20")
        self.assertLessEqual(a, datetime.now())

    def test_constraint(self):
        """
        Test constraints
        """
        a = Datetime(constraint=check_before_june)
        with self.assertRaises(SConstraintError) as e:
            a.set(datetime.strptime("2025/12/25", "%Y/%m/%d"))
        self.assertEqual(
            e.exception.args[0], '{0}: Constraint not validated for value="{value}"'
        )
        a = Datetime(constraint=[check_before_june])
        with self.assertRaises(SConstraintError) as e:
            a.set(datetime.strptime("2025/12/25", "%Y/%m/%d"))
        self.assertEqual(
            e.exception.args[0], '{0}: Constraint not validated for value="{value}"'
        )
        a.set(datetime.strptime("2025/01/25", "%Y/%m/%d"))
        self.assertLessEqual(a, datetime.now())

    def test_string_error(self):
        """
        Test json string error
        """
        a = Datetime()
        with self.assertRaises(SError) as e:
            a.set("coucou")
        self.assertEqual(e.exception.to_string(), "Invalid isoformat string: 'coucou'")

    def test_rollback(self):
        """
        test rollback
        """
        a = Datetime()
        now = datetime.now()
        now_no_micro = now.replace(microsecond=0)
        a.set(now)
        self.assertEqual(a, now_no_micro)
        a.set(datetime.strptime("2025/01/25", "%Y/%m/%d"))
        self.assertNotEqual(a, now)
        a.rollback()
        self.assertEqual(a, now_no_micro)

    def test_json(self):
        """
        Test json Date
        """
        a = Datetime()
        b = Datetime()
        a.set_now()

        sa = json.dumps(a, cls=StrictoEncoder)
        b.set(json.loads(sa))
        self.assertEqual(b, a)

    def test_filter(self):
        """
        Test filter on Date
        """
        a = Dict({"d": Datetime()})

        now = datetime.now()
        now_no_micro = now.replace(microsecond=0)

        a.set({"d": now})

        my_filter = SFilter("$.d", Operator.EQ, now_no_micro)
        rep = my_filter.check(a)
        self.assertTrue(rep)

        time.sleep(1)
        new_now = datetime.now()
        new_now_no_micro = new_now.replace(microsecond=0)
        my_filter = SFilter("$.d", Operator.LT, new_now_no_micro)
        rep = my_filter.check(a)
        self.assertTrue(rep)

        my_filter = SFilter("$.d", Operator.LT, str(new_now_no_micro))
        rep = my_filter.check(a)
        self.assertTrue(rep)
