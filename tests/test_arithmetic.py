from grin.token import GrinToken, GrinTokenKind, GrinLocation
from run_program import Run
from arithmetic import implement_math, conditions, implement_condition
import unittest

class TestArithmetic(unittest.TestCase):
    #Comprehensive tests for the arithmetic module

    def setUp(self):
        self.state = Run([])
        self.state.var["X"] = 10
        self.state.var["Y"] = 3
        self.state.var["Z"] = 0
        self.state.var["STR"] = "Hello"
        self.state.var["EMPTY"] = ""
        self.state.var["FLOAT"] = 3.5
        self.state.var["UNDEFINED"] = None

    def create_token(self, kind, text, value=None):
        return GrinToken(kind=kind, text=text, location=GrinLocation(1, 1), value=value)

    # ADD Tests
    def test_add_integers(self):
        tokens = [
            self.create_token(GrinTokenKind.ADD, "ADD"),
            self.create_token(GrinTokenKind.IDENTIFIER, "X"),
            self.create_token(GrinTokenKind.LITERAL_INTEGER, "5", 5)
        ]
        implement_math("ADD", tokens, self.state)
        self.assertEqual(self.state.var["X"], 15)

    def test_add_floats(self):
        tokens = [
            self.create_token(GrinTokenKind.ADD, "ADD"),
            self.create_token(GrinTokenKind.IDENTIFIER, "FLOAT"),
            self.create_token(GrinTokenKind.LITERAL_FLOAT, "2.5", 2.5)
        ]
        implement_math("ADD", tokens, self.state)
        self.assertEqual(self.state.var["FLOAT"], 6.0)

    def test_add_int_and_float(self):
        tokens = [
            self.create_token(GrinTokenKind.ADD, "ADD"),
            self.create_token(GrinTokenKind.IDENTIFIER, "X"),
            self.create_token(GrinTokenKind.LITERAL_FLOAT, "2.5", 2.5)
        ]
        implement_math("ADD", tokens, self.state)
        self.assertEqual(self.state.var["X"], 12.5)

    def test_add_strings(self):
        tokens = [
            self.create_token(GrinTokenKind.ADD, "ADD"),
            self.create_token(GrinTokenKind.IDENTIFIER, "STR"),
            self.create_token(GrinTokenKind.LITERAL_STRING, " World", " World")
        ]
        implement_math("ADD", tokens, self.state)
        self.assertEqual(self.state.var["STR"], "Hello World")

    def test_add_empty_strings(self):
        tokens = [
            self.create_token(GrinTokenKind.ADD, "ADD"),
            self.create_token(GrinTokenKind.IDENTIFIER, "EMPTY"),
            self.create_token(GrinTokenKind.LITERAL_STRING, "test", "test")
        ]
        implement_math("ADD", tokens, self.state)
        self.assertEqual(self.state.var["EMPTY"], "test")

    def test_add_variable_reference(self):
        tokens = [
            self.create_token(GrinTokenKind.ADD, "ADD"),
            self.create_token(GrinTokenKind.IDENTIFIER, "X"),
            self.create_token(GrinTokenKind.IDENTIFIER, "Y")
        ]
        implement_math("ADD", tokens, self.state)
        self.assertEqual(self.state.var["X"], 13)

    def test_add_undefined_variable(self):
        tokens = [
            self.create_token(GrinTokenKind.ADD, "ADD"),
            self.create_token(GrinTokenKind.IDENTIFIER, "X"),
            self.create_token(GrinTokenKind.IDENTIFIER, "UNDEF")
        ]
        implement_math("ADD", tokens, self.state)
        self.assertEqual(self.state.var["X"], 10)

    def test_add_invalid_type(self):
        tokens = [
            self.create_token(GrinTokenKind.ADD, "ADD"),
            self.create_token(GrinTokenKind.IDENTIFIER, "UNDEFINED"),
            self.create_token(GrinTokenKind.LITERAL_INTEGER, "5", 5)
        ]
        with self.assertRaises(ValueError):
            implement_math("ADD", tokens, self.state)

    # SUB Tests
    def test_sub_integers(self):
        tokens = [
            self.create_token(GrinTokenKind.SUB, "SUB"),
            self.create_token(GrinTokenKind.IDENTIFIER, "X"),
            self.create_token(GrinTokenKind.LITERAL_INTEGER, "3", 3)
        ]
        implement_math("SUB", tokens, self.state)
        self.assertEqual(self.state.var["X"], 7)

    def test_sub_floats(self):
        tokens = [
            self.create_token(GrinTokenKind.SUB, "SUB"),
            self.create_token(GrinTokenKind.IDENTIFIER, "FLOAT"),
            self.create_token(GrinTokenKind.LITERAL_FLOAT, "1.5", 1.5)
        ]
        implement_math("SUB", tokens, self.state)
        self.assertEqual(self.state.var["FLOAT"], 2.0)

    def test_sub_negative_result(self):
        tokens = [
            self.create_token(GrinTokenKind.SUB, "SUB"),
            self.create_token(GrinTokenKind.IDENTIFIER, "Y"),
            self.create_token(GrinTokenKind.LITERAL_INTEGER, "5", 5)
        ]
        implement_math("SUB", tokens, self.state)
        self.assertEqual(self.state.var["Y"], -2)

    def test_sub_strings(self):
        tokens = [
            self.create_token(GrinTokenKind.SUB, "SUB"),
            self.create_token(GrinTokenKind.IDENTIFIER, "STR"),
            self.create_token(GrinTokenKind.LITERAL_STRING, "lo", "lo")
        ]
        with self.assertRaises(ValueError):
            implement_math("SUB", tokens, self.state)

    # MULT Tests
    def test_mult_integers(self):
        tokens = [
            self.create_token(GrinTokenKind.MULT, "MULT"),
            self.create_token(GrinTokenKind.IDENTIFIER, "X"),
            self.create_token(GrinTokenKind.LITERAL_INTEGER, "2", 2)
        ]
        implement_math("MULT", tokens, self.state)
        self.assertEqual(self.state.var["X"], 20)

    def test_mult_floats(self):
        tokens = [
            self.create_token(GrinTokenKind.MULT, "MULT"),
            self.create_token(GrinTokenKind.IDENTIFIER, "FLOAT"),
            self.create_token(GrinTokenKind.LITERAL_FLOAT, "2.0", 2.0)
        ]
        implement_math("MULT", tokens, self.state)
        self.assertEqual(self.state.var["FLOAT"], 7.0)

    def test_mult_string_integer(self):
        tokens = [
            self.create_token(GrinTokenKind.MULT, "MULT"),
            self.create_token(GrinTokenKind.IDENTIFIER, "STR"),
            self.create_token(GrinTokenKind.LITERAL_INTEGER, "3", 3)
        ]
        implement_math("MULT", tokens, self.state)
        self.assertEqual(self.state.var["STR"], "HelloHelloHello")

    def test_mult_integer_string(self):
        tokens = [
            self.create_token(GrinTokenKind.MULT, "MULT"),
            self.create_token(GrinTokenKind.IDENTIFIER, "Y"),
            self.create_token(GrinTokenKind.LITERAL_STRING, "Hi", "Hi")
        ]
        implement_math("MULT", tokens, self.state)
        self.assertEqual(self.state.var["Y"], "HiHiHi")

    def test_mult_string_zero(self):
        tokens = [
            self.create_token(GrinTokenKind.MULT, "MULT"),
            self.create_token(GrinTokenKind.IDENTIFIER, "STR"),
            self.create_token(GrinTokenKind.LITERAL_INTEGER, "0", 0)
        ]
        implement_math("MULT", tokens, self.state)
        self.assertEqual(self.state.var["STR"], "")

    def test_mult_by_zero(self):
        tokens = [
            self.create_token(GrinTokenKind.MULT, "MULT"),
            self.create_token(GrinTokenKind.IDENTIFIER, "X"),
            self.create_token(GrinTokenKind.LITERAL_INTEGER, "0", 0)
        ]
        implement_math("MULT", tokens, self.state)
        self.assertEqual(self.state.var["X"], 0)

    # DIV Tests
    def test_div_integers(self):
        tokens = [
            self.create_token(GrinTokenKind.DIV, "DIV"),
            self.create_token(GrinTokenKind.IDENTIFIER, "X"),
            self.create_token(GrinTokenKind.LITERAL_INTEGER, "2", 2)
        ]
        implement_math("DIV", tokens, self.state)
        self.assertEqual(self.state.var["X"], 5)

    def test_div_integer_truncation(self):
        tokens = [
            self.create_token(GrinTokenKind.DIV, "DIV"),
            self.create_token(GrinTokenKind.IDENTIFIER, "X"),
            self.create_token(GrinTokenKind.LITERAL_INTEGER, "3", 3)
        ]
        implement_math("DIV", tokens, self.state)
        self.assertEqual(self.state.var["X"], 3)

    def test_div_floats(self):
        tokens = [
            self.create_token(GrinTokenKind.DIV, "DIV"),
            self.create_token(GrinTokenKind.IDENTIFIER, "FLOAT"),
            self.create_token(GrinTokenKind.LITERAL_FLOAT, "2.0", 2.0)
        ]
        implement_math("DIV", tokens, self.state)
        self.assertEqual(self.state.var["FLOAT"], 1.75)

    def test_div_int_by_float(self):
        tokens = [
            self.create_token(GrinTokenKind.DIV, "DIV"),
            self.create_token(GrinTokenKind.IDENTIFIER, "X"),
            self.create_token(GrinTokenKind.LITERAL_FLOAT, "2.5", 2.5)
        ]
        implement_math("DIV", tokens, self.state)
        self.assertEqual(self.state.var["X"], 4.0)

    def test_div_by_zero_int(self):
        tokens = [
            self.create_token(GrinTokenKind.DIV, "DIV"),
            self.create_token(GrinTokenKind.IDENTIFIER, "X"),
            self.create_token(GrinTokenKind.LITERAL_INTEGER, "0", 0)
        ]
        with self.assertRaises(ValueError):
            implement_math("DIV", tokens, self.state)

    def test_div_by_zero_float(self):
        tokens = [
            self.create_token(GrinTokenKind.DIV, "DIV"),
            self.create_token(GrinTokenKind.IDENTIFIER, "X"),
            self.create_token(GrinTokenKind.LITERAL_FLOAT, "0.0", 0.0)
        ]
        with self.assertRaises(ValueError):
            implement_math("DIV", tokens, self.state)

    def test_div_by_zero_variable(self):
        tokens = [
            self.create_token(GrinTokenKind.DIV, "DIV"),
            self.create_token(GrinTokenKind.IDENTIFIER, "X"),
            self.create_token(GrinTokenKind.IDENTIFIER, "Z")
        ]
        with self.assertRaises(ValueError):
            implement_math("DIV", tokens, self.state)

    def test_div_strings(self):
        tokens = [
            self.create_token(GrinTokenKind.DIV, "DIV"),
            self.create_token(GrinTokenKind.IDENTIFIER, "STR"),
            self.create_token(GrinTokenKind.LITERAL_STRING, "lo", "lo")
        ]
        with self.assertRaises(ValueError):
            implement_math("DIV", tokens, self.state)

    # Conditions Tests
    def test_conditions_equal_true(self):
        self.assertTrue(conditions(5, "=", 5))
        self.assertTrue(conditions("hello", "=", "hello"))
        self.assertTrue(conditions(0, "=", 0))
        self.assertTrue(conditions(3.14, "=", 3.14))

    def test_conditions_equal_false(self):
        self.assertFalse(conditions(5, "=", 3))
        self.assertFalse(conditions("hello", "=", "world"))
        self.assertFalse(conditions(0, "=", 1))

    def test_conditions_not_equal_true(self):
        self.assertTrue(conditions(5, "<>", 3))
        self.assertTrue(conditions("hello", "<>", "world"))
        self.assertTrue(conditions(0, "<>", 1))

    def test_conditions_not_equal_false(self):
        self.assertFalse(conditions(5, "<>", 5))
        self.assertFalse(conditions("hello", "<>", "hello"))
        self.assertFalse(conditions(0, "<>", 0))

    def test_conditions_less_than_true(self):
        self.assertTrue(conditions(3, "<", 5))
        self.assertTrue(conditions("a", "<", "b"))
        self.assertTrue(conditions(-1, "<", 0))
        self.assertTrue(conditions(1.5, "<", 2.0))

    def test_conditions_less_than_false(self):
        self.assertFalse(conditions(5, "<", 3))
        self.assertFalse(conditions(5, "<", 5))
        self.assertFalse(conditions("b", "<", "a"))

    def test_conditions_less_equal_true(self):
        self.assertTrue(conditions(3, "<=", 5))
        self.assertTrue(conditions(5, "<=", 5))
        self.assertTrue(conditions("a", "<=", "b"))
        self.assertTrue(conditions("a", "<=", "a"))

    def test_conditions_less_equal_false(self):
        self.assertFalse(conditions(5, "<=", 3))
        self.assertFalse(conditions("b", "<=", "a"))

    def test_conditions_greater_than_true(self):
        self.assertTrue(conditions(5, ">", 3))
        self.assertTrue(conditions("b", ">", "a"))
        self.assertTrue(conditions(0, ">", -1))

    def test_conditions_greater_than_false(self):
        self.assertFalse(conditions(3, ">", 5))
        self.assertFalse(conditions(5, ">", 5))
        self.assertFalse(conditions("a", ">", "b"))

    def test_conditions_greater_equal_true(self):
        self.assertTrue(conditions(5, ">=", 3))
        self.assertTrue(conditions(5, ">=", 5))
        self.assertTrue(conditions("b", ">=", "a"))
        self.assertTrue(conditions("a", ">=", "a"))

    def test_conditions_greater_equal_false(self):
        self.assertFalse(conditions(3, ">=", 5))
        self.assertFalse(conditions("a", ">=", "b"))

    def test_conditions_unknown_operator(self):
        with self.assertRaises(ValueError):
            conditions(5, "!=", 3)

if __name__ == '__main__':
    unittest.main()