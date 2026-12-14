# pylint: disable=duplicate-code
"""
test for List()
"""

import unittest

from stricto import (
    List,
    Dict,
    Int,
    String,
    SError,
    STypeError,
    SConstraintError,
)


class TestList(unittest.TestCase):  # pylint: disable=too-many-public-methods
    """
    Test on Lists
    """

    def __init__(self, *args, **kwargs):
        """
        init this tests
        """
        super().__init__(*args, **kwargs)

        self.event_name = None

    def test_error_type(self):
        """
        Test error
        """
        a = List(Int())
        with self.assertRaises(STypeError) as e:
            a.set(12.3)
        self.assertEqual(e.exception.to_string(), '$: Must be a list (value="12.3")')
        with self.assertRaises(STypeError) as e:
            a.set(["toto"])
        self.assertEqual(e.exception.to_string(), '$[0]: Must be a int ("toto")')
        a.set([11])
        self.assertEqual(a[0], 11)

    def test_len(self):
        """
        Test len
        """
        a = List(Int())
        a.set([11])
        self.assertEqual(len(a), 1)
        a.append(12)
        self.assertEqual(len(a), 2)
        a.set(None)
        self.assertEqual(len(a), 0)
        a.append(12)
        self.assertEqual(len(a), 1)
        a.set([])
        self.assertEqual(len(a), 0)
        a.append(12)
        self.assertEqual(len(a), 1)

    def test_set_json(self):
        """
        Test set json
        """
        a = List(Int())
        a.set("[1, 2, 3]")
        self.assertEqual(len(a), 3)
        with self.assertRaises(SError) as e:
            a.set("[1, toto, 3, 23 ]")
        self.assertEqual(
            e.exception.to_string(), "Expecting value: line 1 column 5 (char 4)"
        )
        self.assertEqual(len(a), 3)
        with self.assertRaises(STypeError) as e:
            a.set([666, "diabolo"])
        self.assertEqual(e.exception.to_string(), '$[1]: Must be a int ("diabolo")')
        self.assertEqual(len(a), 3)

    def test_extend(self):
        """
        Test len
        """
        a = List(Int())
        a.set([11, 12])
        a.extend([22, 23])
        self.assertEqual(repr(a), "[11, 12, 22, 23]")
        self.assertEqual(len(a), 4)
        with self.assertRaises(STypeError) as e:
            a.extend([666, "diabolo"])
        self.assertEqual(e.exception.to_string(), '$[5]: Must be a int ("diabolo")')
        self.assertEqual(repr(a), "[11, 12, 22, 23]")
        self.assertEqual(len(a), 4)

    def test_get_encoded(self):
        """
        test get_encoded
        """
        a = List(String())
        b = a.copy()
        a.set(["m", "n"])

        v = a.get_encoded()
        self.assertEqual(v, ["m", "n"])
        b.set(v)
        self.assertEqual(a, b)

    def no_test_list_none(self):
        """
        Test notnull value
        """
        a = List(Int(), require=True)
        with self.assertRaises(SConstraintError) as e:
            a.set(None)
        self.assertEqual(e.exception.to_string(), '$: Cannot be empty "None"')
        a = List(Int(), require=True, default=[])
        with self.assertRaises(SConstraintError) as e:
            a.set(None)
        self.assertEqual(e.exception.to_string(), '$: Cannot be empty "None"')
        a = List(Int())
        a.set(None)
        self.assertEqual(a, None)

    def test_repr(self):
        """
        Test repr()
        """
        a = List(Int())
        self.assertEqual(repr(a), "None")
        a.set([1, 2, 3])
        self.assertEqual(repr(a), "[1, 2, 3]")
        a = List(List(Int()))
        a.set([[1, 2, 3], [0, 4]])
        self.assertEqual(repr(a), "[[1, 2, 3], [0, 4]]")

    def test_equality(self):
        """
        Test equality()
        """
        a = List(Int())
        self.assertEqual(a, a)
        self.assertEqual(a, None)
        self.assertEqual(a != None, False)  # pylint: disable=singleton-comparison
        a.set([1, 2, 3])
        self.assertEqual(a, a)
        b = a.copy()
        self.assertEqual(a, b)
        self.assertEqual(b, b)
        b.append(2)
        self.assertEqual(a == b, False)
        self.assertNotEqual(a, b)
        self.assertNotEqual(a, b[0])
        b = List(String())
        self.assertNotEqual(a, b)
        a = List(Dict({"i": String()}))
        self.assertEqual(a, a)
        a.set([{"i": "fir"}, {"i": "sec"}])
        self.assertEqual(a, a)
        self.assertEqual(a == Int(), False)
        self.assertNotEqual(a, Int())

    def test_default(self):
        """
        Test default()
        """
        a = List(Int(), default=[12])
        self.assertEqual(len(a), 1)
        self.assertEqual(a[0], 12)

        with self.assertRaises(TypeError) as e:
            a = List(Int(), default=22)
        self.assertEqual(e.exception.to_string(), '$: Must be a list (value="22")')

    def test_copy_permissions(self):
        """
        Test copy permissionq
        """
        a = List(Int())
        a.disable_permissions()
        a.set([1, 2, 3])
        self.assertEqual(a._permissions._enabled, False)
        b = a.copy()
        a.enable_permissions()
        self.assertEqual(b._permissions._enabled, False)
        self.assertEqual(a._permissions._enabled, True)

    def test_clear(self):
        """
        Test clear()
        """
        a = List(Int())
        a.set([1, 2, 3])
        a.clear()
        self.assertEqual(len(a), 0)
        a = List(Int(), default=[1])
        self.assertEqual(isinstance(a[0], Int), True)
        a.set([1, 2, 3])
        a.clear()
        self.assertEqual(len(a), 0)

    def no_test_none_append(self):
        """
        Test append on None list
        """
        a = List(Int())
        a.set(None)
        self.assertEqual(a, None)
        self.assertEqual(a.get_value(), None)
        a.append(12)
        self.assertEqual(a[0], 12)

    def no_test_none_extend(self):
        """
        Test extend on None list
        """
        a = List(Int())
        a.set(None)
        self.assertEqual(a, None)
        a.extend([12, 32])
        self.assertEqual(a[0], 12)

    def test_pop(self):
        """
        Test pop
        """
        a = List(Int())
        a.set([12, 32])
        self.assertEqual(len(a), 2)
        b = a.pop()
        self.assertEqual(b, 32)
        self.assertEqual(len(a), 1)

    def test_pop_index(self):
        """
        Test pop with index
        """
        a = List(Int())
        a.set([12, 32])
        self.assertEqual(len(a), 2)
        b = a.pop(0)
        self.assertEqual(b, 12)
        self.assertEqual(len(a), 1)

    def test_del(self):
        """
        Test del element
        """
        a = List(Int())
        a.set([12, 32])
        self.assertEqual(len(a), 2)
        del a[0]
        self.assertEqual(a[0], 32)
        self.assertEqual(len(a), 1)

    def test_remove(self):
        """
        Test remove
        """
        a = List(Int())
        a.set([12, 32])
        self.assertEqual(len(a), 2)
        with self.assertRaises(ValueError) as e:
            a.remove(44)
        self.assertEqual(e.exception.args[0], "list.remove(x): x not in list")
        a.remove(32)
        self.assertEqual(a[0], 12)
        self.assertEqual(len(a), 1)

    def test_set_item(self):
        """
        Test set a[index]=...
        """
        a = List(Int())
        a.set([12, 32])
        self.assertEqual(len(a), 2)
        self.assertEqual(a[0], 12)
        a[0] = 22
        self.assertEqual(a[0], 22)

    def test_set_append_item_complex(self):
        """
        Test set a[index]=...
        """
        a = List(Dict({"a": Int()}))
        a.set([{"a": 12}, {"a": 32}])
        self.assertEqual(len(a), 2)
        self.assertEqual(a[0].a, 12)
        a[0] = {"a": 22}
        self.assertEqual(a[0].a, 22)
        a.append({"a": 24})
        self.assertEqual(len(a), 3)
        b = Dict({"a": Int()})
        b._parent = a
        b.a = 11
        a.append(b)
        self.assertEqual(len(a), 4)

    def test_set_item_slice(self):
        """
        Test set a[i:j]=[...]
        """
        a = List(Int())
        a.set([12, 32])
        self.assertEqual(len(a), 2)
        self.assertEqual(a[0], 12)
        a[0:1] = [22, 44]
        self.assertEqual(a[0], 22)
        self.assertEqual(a[1], 44)
        a[0:3] = [22, 44, 66, 88]
        self.assertEqual(len(a), 4)
        self.assertEqual(a[0], 22)
        self.assertEqual(a[3], 88)

    def test_insert(self):
        """
        Test insert
        """
        a = List(Int())
        a.set([12, 32])
        self.assertEqual(len(a), 2)
        self.assertEqual(a[0], 12)
        a.insert(0, 23)
        self.assertEqual(len(a), 3)
        self.assertEqual(a[0], 23)
        self.assertEqual(a[1], 12)
        self.assertEqual(a[2], 32)

    def no_test_insert_none(self):
        """
        Test insert into a none list
        """
        a = List(Int())
        a.insert(0, 23)
        self.assertEqual(len(a), 1)
        self.assertEqual(a[0], 23)

        a = List(Int())
        a.insert(10, 23)
        self.assertEqual(len(a), 1)
        self.assertEqual(a[0], 23)

        a.set(None)
        a.insert(10, 23)
        self.assertEqual(len(a), 1)
        self.assertEqual(a[0], 23)

    def test_sort(self):
        """
        Test sort
        """
        a = List(String())
        a.set(["Ford", "BMW", "Volvo"])
        a.sort()
        self.assertEqual(a[0], "BMW")
        self.assertEqual(a[2], "Volvo")
        a.sort(reverse=True)
        self.assertEqual(a[0], "Volvo")
        self.assertEqual(a[2], "BMW")
        a.set(None)
        a.sort()

    def test_set_as_list(self):
        """
        Test set as a list
        """
        a = List(String())
        a.set(["Ford", "BMW", "Volvo"])
        b = List(String())
        b.check(a)
        b.set(a)

    def test_add(self):
        """
        Test __add__
        """
        a = List(String())
        a.set(["Ford", "BMW", "Volvo"])
        b = a + ["Renault"]
        self.assertEqual(len(b), 4)
        self.assertEqual(type(b), list)

    def test_in(self):
        """
        Test in
        """
        a = List(String())
        a.set(["Ford", "BMW", "Volvo"])
        b = String()
        b.set("BMW")
        self.assertEqual(b in a, True)
        self.assertEqual("Volvo" in a, True)
        self.assertEqual("Dacia" in a, False)
        b.set("Jeep")
        self.assertEqual(b in a, False)

    def test_index(self):
        """
        Test index
        """
        a = List(String())
        a.set(["Ford", "BMW", "Volvo"])
        b = String()
        b.set("BMW")
        self.assertEqual(a.index(b), 1)
        a.remove(b)
        self.assertEqual(len(a), 2)

    def test_ref(self):
        """
        Test ref on list
        """
        a = List(String())
        a.set(["Ford", "BMW", "Volvo"])
        b = a
        b[1] = "Renault"
        self.assertEqual(a[1], "Renault")
        self.assertEqual(b[1], "Renault")

    def test_copy(self):
        """
        Test copy()
        """
        a = List(String())
        a.set(["Ford", "BMW", "Volvo"])
        b = a.copy()
        self.assertEqual(isinstance(b, List), True)
        b[1] = "Renault"
        self.assertEqual(a[1], "BMW")
        self.assertEqual(b[1], "Renault")
        a.clear()
        self.assertEqual(b[1], "Renault")

    def test_uniq(self):
        """
        Test uniq()
        """
        with self.assertWarns(SyntaxWarning):
            a = List(String(), uniq=True)
        a.set(["Ford", "BMW", "Volvo"])
        with self.assertRaises(SConstraintError) as e:
            a[1] = "Ford"
        self.assertEqual(
            e.exception.to_string(),
            "$: duplicate value in list (value=\"['Ford', 'Ford', 'Volvo']\")",
        )
        with self.assertRaises(SConstraintError) as e:
            a[1].set("Ford")
        self.assertEqual(
            e.exception.to_string(),
            "$: duplicate value in list (value=\"['Ford', 'Ford', 'Volvo']\")",
        )
        with self.assertRaises(SConstraintError) as e:
            a.set(a + ["BMW", "yolo"])
        self.assertEqual(
            e.exception.to_string(),
            "$: duplicate value in list (value=\"['Ford', 'BMW', 'Volvo', 'BMW', 'yolo']\")",
        )

    def test_rollback(self):
        """
        test rollback
        """
        a = List(String())
        a.set(["a", "b"])
        self.assertEqual(len(a), 2)
        self.assertEqual(a[0], "a")
        self.assertEqual(a[1], "b")
        a[0] = "top"
        self.assertEqual(a[0], "top")
        a.rollback()
        self.assertEqual(a[0], "a")
        self.assertEqual(a[1], "b")
        a.append("test")
        self.assertEqual(a[2], "test")
        a.rollback()
        self.assertEqual(len(a), 2)

    def test_min_max(self):
        """
        Test min and max()
        """

        a = List(String(), min=2, default=["a", "b"])  #
        a.set(["Ford", "BMW"])
        with self.assertRaises(SConstraintError) as e:
            a.pop()
        self.assertEqual(
            e.exception.to_string(), "$: Must be above Minimal (value=\"['Ford']\")"
        )

    def no_test_event(self):
        """
        test for events
        """

        def trigged_event(event_name, root, me):  # pylint: disable=unused-argument
            self.event_name = event_name

        a = List(String(on=[("event1", trigged_event), ("event2", trigged_event)]))
        a.set(["Ford", "BMW", "Volvo"])
        self.event_name = None
        self.assertEqual(a[0].get_root(), a)
        self.assertEqual(a[1].get_root(), a)

        a.trigg("event1")
        self.assertEqual(self.event_name, "event1")
        self.event_name = None
        a.trigg("event1")
        self.assertEqual(self.event_name, "event1")
        self.event_name = None
        a.trigg("event2")
        self.assertEqual(self.event_name, "event2")
        self.event_name = None
        a.trigg("event2")
        self.assertEqual(self.event_name, "event2")

    def test_complex_match_list(self):
        """
        Test list matching with complexity
        """
        a = List(Int())
        a.set([12, 13])
        self.assertEqual(a.match(("$contains", 12)), True)
        self.assertEqual(a.match(("$contains", 14)), False)
        self.assertEqual(a.match(("$contains", ("$gt", 10))), True)
        self.assertEqual(
            a.match(("$contains", ("$and", [("$gt", 10), ("$lt", 13)]))), True
        )

    def test_list_copy(self):
        """
        Test copy of list
        """
        b = List(String(require=False), require=True, default=[".*"])
        b.copy()
        Dict({"b": List(String(require=False), default=[".*"])})

    def test_list_dict(self):
        """
        Test list Dict
        """
        a = Dict({"aa": Int(), "bb": List(String())})
        a.set({"aa": 1, "bb": ["titi"]})

        a.aa = 1
        self.assertEqual(repr(a.bb), "['titi']")
        a.aa = 1
        self.assertEqual(repr(a.bb), "['titi']")

    def test_patch(self):
        """
        test a patch
        """
        a = Dict({"bb": List(String())})
        a.set({"bb": ["hey"]})
        self.assertEqual(len(a.bb), 1)
        a.patch("replace", "$.bb", ["hey", "gros"])
        self.assertEqual(len(a.bb), 2)

    def test_auto_set_sub_list(self):
        """
        Test autoset for a list
        """
        a = Dict(
            {
                "b": List(
                    Int(),
                    set=lambda o: [o.e, o.e + 1, o.e + 2],
                ),
                "e": Int(default=0),
            }
        )
        self.assertEqual(repr(a), "{'b': None, 'e': 0}")
        a.e = 22
        self.assertEqual(repr(a), "{'b': [22, 23, 24], 'e': 22}")
        self.assertEqual(type(a.b[0]), Int)
        self.assertEqual(type(a.b[1]), Int)
        self.assertEqual(type(a.b[2]), Int)
