# pylint: disable=duplicate-code
"""
test for Tuple()
"""

import unittest
import json

from stricto import (
    Tuple,
    Int,
    Bool,
    List,
    Dict,
    STypeError,
    SConstraintError,
    SSyntaxError,
)


class TestTuple(unittest.TestCase):
    """
    Tres Bool()
    """

    def test_good_type(self):
        """
        Test normal type
        """
        a = Tuple((Bool(), Int()))
        self.assertEqual(a, None)
        self.assertEqual(repr(a), "None")
        self.assertEqual(a[12], None)
        a.set((True, 22))
        self.assertEqual(a, (True, 22))
        self.assertEqual(a[0], True)
        self.assertEqual(type(a[0]), Bool)
        self.assertEqual(a[1], 22)
        self.assertEqual(type(a[1]), Int)
        self.assertEqual(repr(a), "(True, 22)")

    def test_equality(self):
        """
        Test equality()
        """

        a = Tuple((Bool(), Int()))
        self.assertEqual(a, a)

        self.assertEqual(a.get_root(), a)
        a.set((True, 22))
        self.assertEqual(a[0].get_root(), a)
        self.assertEqual(a, a)
        b = a.copy()
        self.assertEqual(a, b)
        self.assertEqual(b, b)
        a.set((True, 23))
        self.assertNotEqual(a, b)
        a.set((True, 22))
        self.assertEqual(a, b)
        self.assertNotEqual(a, b[0])

        a = Tuple((Bool(), Dict({"i": Bool()})))
        a.set((True, {"i": False}))
        self.assertEqual(a, a)

    def test_add(self):
        """
        Test add()
        """
        a = Tuple((Bool(), Int()))
        a.set((True, 22))
        self.assertEqual(a[0], True)
        self.assertEqual(a[1], 22)
        self.assertEqual(len(a), 2)
        b = a + ("aa", 11)
        self.assertEqual(len(b), 4)

    def test_get_encoded(self):
        """
        test get_encoded
        """
        a = Tuple((Bool(), Int()))
        b = a.copy()
        a.set((True, 22))

        v = a.get_encoded()
        self.assertEqual(v, (True, 22))
        b.set(v)
        self.assertEqual(a, b)

    def test_list_to_type(self):
        """
        Test list to tuple
        """
        a = Tuple((Bool(), Int()))
        a.set([True, 22])
        self.assertEqual(a, (True, 22))

        with self.assertRaises(STypeError) as e:
            a.set([12, 12])
        self.assertEqual(e.exception.to_string(), '$[0]: Not a bool "12"')

        # Wrong type
        b = List(Int())
        b.set([5, 22])
        a = Tuple((Bool(), Int()))
        with self.assertRaises(STypeError) as e:
            a.set(b)
        self.assertEqual(e.exception.to_string(), '$[0]: Not a bool "5"')
        self.assertEqual(a, None)

        # Ok
        with self.assertWarns(SyntaxWarning):
            a = Tuple((Int(), Int(max=10)))
        b.set([5, 6])
        a.set(b)
        self.assertEqual(a, (5, 6))

        # With max
        b.set([5, 22])
        with self.assertRaises(SConstraintError) as e:
            a.set(b)
        self.assertEqual(e.exception.to_string(), '$[1]: Must be below Maximal ("22")')

    def test_rollback(self):
        """
        test rollback
        """
        a = Tuple((Bool(), Int()))
        a.set((True, 1))
        self.assertEqual(len(a), 2)
        self.assertEqual(a[0], True)
        self.assertEqual(a[1], 1)
        a.set((False, 1))
        self.assertEqual(a[0], False)
        a.rollback()
        self.assertEqual(a[0], True)
        self.assertEqual(a[1], 1)

    def test_bad_type(self):
        """
        Test bad definition type
        """
        with self.assertRaises(SSyntaxError) as e:
            Tuple((Bool(), "test"))
        self.assertEqual(e.exception.to_string(), 'Not a schema ("test")')
        a = Tuple((Bool(), Int()))
        with self.assertRaises(STypeError) as e:
            a.set(32)
        self.assertEqual(
            e.exception.to_string(), '$: Must be a tuple or a Tuple (value="32)'
        )
        with self.assertRaises(STypeError) as e:
            a.set((12, 12))
        self.assertEqual(e.exception.to_string(), '$[0]: Not a bool "12"')
        a.set((True, 22))
        b = Tuple((Bool(), Int()))
        b.set(a)
        self.assertEqual(b, (True, 22))
        a.set((False, 11))
        self.assertEqual(b, (True, 22))

    def test_in_dict_type(self):
        """
        Test inside a dict
        """
        d = Dict({"a": Tuple((Bool(), Int()))})
        d.a = (True, 22)
        self.assertEqual(type(d.a), Tuple)
        self.assertEqual(d.a, (True, 22))
        self.assertEqual(d.a[0], True)
        self.assertEqual(type(d.a[0]), Bool)
        self.assertEqual(d.a[1], 22)
        self.assertEqual(type(d.a[1]), Int)
        b = Tuple((Bool(), Int()))
        b.set((False, 11))
        # no_ d.a = b
        # no_ self.assertEqual(d.a, (False, 11))
        # no_ b.set((True, 12))
        # no_ self.assertEqual(d.a, (True, 12))

    def test_cannot_modify_tuple(self):
        """
        Test error type
        """
        with self.assertWarns(SyntaxWarning):
            a = Tuple((Bool(), Int(max=30)))
        a.set((True, 22))
        with self.assertRaises(TypeError) as e:
            a[1] = 23
        self.assertEqual(
            e.exception.args[0], "'Tuple' object does not support item assignment"
        )

    def test_out_of_range(self):
        """
        Test error type
        """
        with self.assertWarns(SyntaxWarning):
            a = Tuple((Bool(), Int(max=30)))
        a.set((True, 22))
        with self.assertRaises(IndexError) as e:
            print(a[2])
        self.assertEqual(e.exception.args[0], "list index out of range")

    def test_error_type(self):
        """
        Test error type
        """
        with self.assertWarns(SyntaxWarning):
            a = Tuple((Bool(), Int(max=30)))
        a.set((True, 22))
        with self.assertRaises(STypeError) as e:
            a.set((True, "hey joe"))
        self.assertEqual(e.exception.to_string(), '$[1]: Must be a int ("hey joe")')

        with self.assertRaises(STypeError) as e:
            a.set((True, 22, 33))
        self.assertEqual(e.exception.to_string(), "$: Tuple schema to short")

        with self.assertRaises(SConstraintError) as e:
            a.set((True, 32))
        self.assertEqual(e.exception.to_string(), '$[1]: Must be below Maximal ("32")')

    def test_copy_type(self):
        """
        Test copy and ref
        """
        with self.assertWarns(SyntaxWarning):
            a = Tuple((Bool(), Int(max=30)))
        with self.assertRaises(SConstraintError) as e:
            a.set((True, 32))
        self.assertEqual(e.exception.to_string(), '$[1]: Must be below Maximal ("32")')

        a.set((True, 22))
        b = a
        c = a.copy()
        self.assertEqual(b, (True, 22))
        self.assertEqual(b[0], True)
        self.assertEqual(type(b[0]), Bool)
        self.assertEqual(b[1], 22)
        self.assertEqual(type(b[1]), Int)

        self.assertEqual(c, (True, 22))
        self.assertEqual(c[0], True)
        self.assertEqual(type(c[0]), Bool)
        self.assertEqual(c[1], 22)
        self.assertEqual(type(c[1]), Int)

        a.set((False, 11))
        self.assertEqual(b, (False, 11))
        self.assertEqual(c, (True, 22))

        with self.assertRaises(SConstraintError) as e:
            a.set((True, 32))
        self.assertEqual(e.exception.to_string(), '$[1]: Must be below Maximal ("32")')

        with self.assertRaises(SConstraintError) as e:
            c.set((True, 32))
        self.assertEqual(e.exception.to_string(), '$[1]: Must be below Maximal ("32")')

        with self.assertRaises(SConstraintError) as e:
            b.set((True, 32))
        self.assertEqual(e.exception.to_string(), '$[1]: Must be below Maximal ("32")')

    def test_inequality_type(self):
        """
        Test copy and ref
        """
        with self.assertWarns(SyntaxWarning):
            a = Tuple((Bool(), Int(max=30)))
        a.set((True, 22))
        b = a.copy()
        self.assertEqual(a, b)
        self.assertEqual(a == b, True)
        self.assertEqual(a != b, False)
        b.set((True, 23))
        self.assertEqual(a != b, True)
        self.assertEqual(a < b, True)
        self.assertEqual(a <= b, True)
        self.assertEqual(a >= b, False)
        self.assertEqual(a > b, False)
        b.set(None)

    def test_json_tuple(self):
        """
        Test tuple to json
        """
        with self.assertWarns(SyntaxWarning):
            d = Dict({"a": Tuple((Bool(), Int(max=30)))})
        d.a = (True, 22)

        self.assertEqual(d.get_value(), {"a": (True, 22)})
        sa = json.dumps(d.get_value())
        self.assertEqual(sa, '{"a": [true, 22]}')
        with self.assertWarns(SyntaxWarning):
            e = Dict({"a": Tuple((Bool(), Int(max=30)))})
        e.set(json.loads(sa))
        self.assertEqual(d, e)

    def test_pathname_tuple(self):
        """
        Test pathname
        """
        with self.assertWarns(SyntaxWarning):
            a = Tuple((Bool(), Int(max=30)))
        a.set((True, 22))

        self.assertEqual(a[0], True)
        self.assertEqual(type(a[0]), Bool)
        self.assertEqual(a[0]._attribute_name, "[0]")
        self.assertEqual(a[1]._attribute_name, "[1]")
        self.assertNotEqual(a[0]._parent, None)
        self.assertEqual(a[0].path_name(), "$[0]")
        self.assertEqual(a[1].path_name(), "$[1]")
