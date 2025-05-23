import unittest
from grin.token import GrinToken, GrinTokenKind, GrinLocation
from run_program import Run
from arithmetic import implement_math, conditions


class TestArithmetic(unittest.TestCase):
#Test the arithmetic module function

    def setUp(self):
        #Set up
        self.state = Run([])
        self.state.var["HI!!"] = 10
        self.state.var["BYE!!"] = "BYE"

    def test_add_integers(self):
        #Test ADD with ints
        tokens = [
            GrinToken(kind=GrinTokenKind.ADD, text="ADD", location=GrinLocation(1, 1), value="ADD"),
            GrinToken(kind=GrinTokenKind.IDENTIFIER, text="HI!!", location=GrinLocation(1, 5), value="HI!!"),
            GrinToken(kind=GrinTokenKind.LITERAL_INTEGER, text="5", location=GrinLocation(1, 7), value=5)
        ]
        implement_math("ADD", tokens, self.state)
        self.assertEqual(self.state.var["HI!!"], 15)

    def test_add_strings(self):
        #Test ADD with str
        tokens = [
            GrinToken(kind=GrinTokenKind.ADD, text="ADD", location=GrinLocation(2, 1), value="ADD"),
            GrinToken(kind=GrinTokenKind.IDENTIFIER, text="BYE!!", location=GrinLocation(2, 5), value="BYE!!"),
            GrinToken(kind=GrinTokenKind.LITERAL_STRING, text='" BYE"', location=GrinLocation(2, 10), value=" BYE")
        ]
        implement_math("ADD", tokens, self.state)
        self.assertEqual(self.state.var["BYE!!"], "BYE BYE")

    def test_sub_integers(self):
        #Test SUB with ints
        tokens = [
            GrinToken(kind=GrinTokenKind.SUB, text="SUB", location=GrinLocation(3, 1), value="SUB"),
            GrinToken(kind=GrinTokenKind.IDENTIFIER, text="HI!!", location=GrinLocation(3, 5), value="HI!!"),
            GrinToken(kind=GrinTokenKind.LITERAL_INTEGER, text="3", location=GrinLocation(3, 7), value=3)
        ]
        implement_math("SUB", tokens, self.state)
        self.assertEqual(self.state.var["HI!!"], 7)

    def test_mult_integers(self):
        #Test MULT with ints
        tokens = [
            GrinToken(kind=GrinTokenKind.MULT, text="MULT", location=GrinLocation(4, 1), value="MULT"),
            GrinToken(kind=GrinTokenKind.IDENTIFIER, text="HI!!", location=GrinLocation(4, 6), value="HI!!"),
            GrinToken(kind=GrinTokenKind.LITERAL_INTEGER, text="2", location=GrinLocation(4, 8), value=2)
        ]
        implement_math("MULT", tokens, self.state)
        self.assertEqual(self.state.var["HI!!"], 20)

    def test_mult_string_integer(self):
        #Test MULT with str and int
        tokens = [
            GrinToken(kind=GrinTokenKind.MULT, text="MULT", location=GrinLocation(5, 1), value="MULT"),
            GrinToken(kind=GrinTokenKind.IDENTIFIER, text="BYE!!", location=GrinLocation(5, 6), value="BYE!!"),
            GrinToken(kind=GrinTokenKind.LITERAL_INTEGER, text="3", location=GrinLocation(5, 11), value=3)
        ]
        implement_math("MULT", tokens, self.state)
        self.assertEqual(self.state.var["BYE!!"], "BYEBYEBYE")

    def test_div_integers(self):
        #Test DIV with ints
        tokens = [
            GrinToken(kind=GrinTokenKind.DIV, text="DIV", location=GrinLocation(6, 1), value="DIV"),
            GrinToken(kind=GrinTokenKind.IDENTIFIER, text="HI!!", location=GrinLocation(6, 5), value="HI!!"),
            GrinToken(kind=GrinTokenKind.LITERAL_INTEGER, text="2", location=GrinLocation(6, 7), value=2)
        ]
        implement_math("DIV", tokens, self.state)
        self.assertEqual(self.state.var["HI!!"], 5)

    def test_div_by_zero(self):
        #Test DIV by zero raises error
        tokens = [
            GrinToken(kind=GrinTokenKind.DIV, text="DIV", location=GrinLocation(7, 1), value="DIV"),
            GrinToken(kind=GrinTokenKind.IDENTIFIER, text="HI!!", location=GrinLocation(7, 5), value="HI!!"),
            GrinToken(kind=GrinTokenKind.LITERAL_INTEGER, text="0", location=GrinLocation(7, 7), value=0)
        ]
        with self.assertRaises(ValueError):
            implement_math("DIV", tokens, self.state)

    def test_conditions_equal(self):
        #Test equality condition
        self.assertTrue(conditions(5, "=", 5))
        self.assertFalse(conditions(5, "=", 3))

    def test_conditions_not_equal(self):
        #Test not equal condition
        self.assertTrue(conditions(5, "<>", 3))
        self.assertFalse(conditions(5, "<>", 5))

    def test_conditions_less_than(self):
        #Test less than condition
        self.assertTrue(conditions(3, "<", 5))
        self.assertFalse(conditions(5, "<", 3))

    def test_conditions_less_equal(self):
        #Test less than or equal condition
        self.assertTrue(conditions(3, "<=", 5))
        self.assertTrue(conditions(5, "<=", 5))
        self.assertFalse(conditions(5, "<=", 3))

    def test_conditions_greater_than(self):
        #Test greater than condition
        self.assertTrue(conditions(5, ">", 3))
        self.assertFalse(conditions(3, ">", 5))

    def test_conditions_greater_equal(self):
        #Test greater than or equal condition
        self.assertTrue(conditions(5, ">=", 3))
        self.assertTrue(conditions(5, ">=", 5))
        self.assertFalse(conditions(3, ">=", 5))


if __name__ == '__main__':
    unittest.main()
