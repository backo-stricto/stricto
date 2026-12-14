# pylint: disable=duplicate-code
"""
test for String()
"""

import unittest

from stricto import String, STypeError, SConstraintError, Dict, List


class TestString(unittest.TestCase):  # pylint: disable=too-many-public-methods
    """
    Test on Strings
    """

    def test_error_type(self):
        """
        Test error
        """
        a = String()
        with self.assertRaises(STypeError) as e:
            a.set(12)
        self.assertEqual(e.exception.to_string(), '$: Must be a string (value="12")')
        a.set("yeah")
        self.assertEqual(a, "yeah")

    def test_add(self):
        """
        Add 2 strings
        """
        a = String()
        a.set("foo")
        b = String()
        b.set("bar")
        c = a + b
        self.assertEqual(type(c), str)
        self.assertEqual(c, "foobar")

    def test_compare(self):
        """
        String comparison
        """
        a = String()
        a.set("foo")
        b = String()
        b.set("bar")
        self.assertNotEqual(a, b)
        self.assertEqual(a, "foo")
        self.assertEqual(a == "foo", True)
        self.assertEqual(a != "foo", False)
        for c in [b, "bar"]:
            self.assertEqual(a < c, False)
            self.assertEqual(a <= c, False)
            self.assertEqual(a > c, True)
            self.assertEqual(a >= c, True)

        # check for non reference
        b.set(a)
        self.assertEqual(a, b)
        a.set("hop")
        self.assertNotEqual(a, b)

    def test_len(self):
        """
        length
        """
        a = String()
        a.set("foo")
        self.assertEqual(len(a), 3)

    def test_union(self):
        """
        union
        """
        with self.assertWarns(SyntaxWarning):
            a = String(union=["M", "F"])
        with self.assertRaises(SConstraintError) as e:
            a.set("foo")
        self.assertEqual(e.exception.to_string(), "$: Not in union list")
        a.set("F")
        self.assertEqual(a, "F")
        with self.assertRaises(SConstraintError) as e:
            a.set(None)
        self.assertEqual(e.exception.to_string(), "$: Not in union list")

    def test_union_error(self):
        """
        union error
        """
        with self.assertRaises(TypeError) as e:
            String(union=22)
        self.assertEqual(e.exception.args[0], 'key "union" must be list[typing.Any]')

    def test_not_null(self):
        """
        String not null
        """
        a = String(required=True, default="")
        with self.assertRaises(SConstraintError) as e:
            a.set(None)
        self.assertEqual(e.exception.to_string(), '$: Cannot be empty "None"')

    def test_default(self):
        """
        test default value
        """
        a = String(require=True, default="yoyo")
        self.assertEqual(a, "yoyo")

    def test_count(self):
        """
        test count function
        """
        a = String(required=True, default="yoyo")
        self.assertEqual(a.count("y"), 2)

    def test_regexp(self):
        """
        test regexps
        """
        # unique regexp
        with self.assertWarns(SyntaxWarning):
            a = String(regexp="^A")
        with self.assertRaises(SConstraintError) as e:
            a.set("Foo")
        self.assertEqual(e.exception.to_string(), '$: Dont match regexp (value="Foo")')
        with self.assertRaises(SConstraintError) as e:
            a.set(None)
        self.assertEqual(e.exception.to_string(), '$: Dont match regexp (value="None")')
        a.set("AZERTY")

        # list of regexp
        with self.assertWarns(SyntaxWarning):
            a = String(regexp=["^A", r".*Z$"])
        with self.assertRaises(SConstraintError) as e:
            a.set("Foo")
        self.assertEqual(e.exception.to_string(), '$: Dont match regexp (value="Foo")')
        a.set("AtoZ")

        # function return a regexp
        with self.assertWarns(SyntaxWarning):
            a = String(regexp=lambda value, root: r".*Z$")
        with self.assertRaises(SConstraintError) as e:
            a.set("Foo")
        self.assertEqual(e.exception.to_string(), '$: Dont match regexp (value="Foo")')
        a.set("AtoZ")

    def test_transform(self):
        """
        test transform
        """

        def brutal(_o, _value, _old_value) -> str:  # pylint: disable=unused-argument
            return "YOLO"

        a = String(required=True, default="", transform=brutal)
        a.set("toto")
        self.assertEqual(a.get_value(), "YOLO")

        a = Dict({"yo": String(required=True, default="", transform=brutal)})
        a.yo = "toto"
        self.assertEqual(a.yo, "YOLO")

        a.set({"yo": "toto"})
        self.assertEqual(a.yo, "YOLO")

        a = List(String(required=True, default="", transform=brutal))
        a.set(["toto", "tutu"])
        self.assertEqual(a[0], "YOLO")
        self.assertEqual(a[1], "YOLO")

        a = Dict({"yo": List(String(required=True, default="", transform=brutal))})
        a.set({"yo": ["toto", "tutu"]})
        self.assertEqual(a.yo[0], "YOLO")
        self.assertEqual(a.yo[1], "YOLO")
        self.assertEqual(a.get_value(), {"yo": ["YOLO", "YOLO"]})
