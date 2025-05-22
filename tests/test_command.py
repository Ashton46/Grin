import unittest
import sys
from io import StringIO
from grin.token import GrinToken, GrinTokenKind, GrinLocation
from grin.parsing import parse
from run_program import Run, execute
from command import implement_let
from handling_var import implement_print, implement_goto, implement_gosub, implement_return, implement_innum, implement_instr
from arithmetic import implement_math, implement_condition, conditions


class TestCommand(unittest.TestCase):
    #This will test the command function
    def setUp(self):
        self.state = Run([])

    def test_implement_let_integer(self):
        #Tests LET having int value
        tokens = [
            GrinToken(kind = GrinTokenKind.LET, text = "LET", location = GrinLocation(1, 1),
                      value = "LET"),
            GrinToken(kind = GrinTokenKind.IDENTIFIER, text = "Hello", location = GrinLocation(1, 5),
                      value = "Hello"),
            GrinToken(kind = GrinTokenKind.LITERAL_INTEGER, text = "5",
                      location = GrinLocation(1, 7), value = 5)
        ]

        implement_let(tokens, self.state)
        self.assertEqual(self.state.var["Hello"], 5)

    def test_implement_let_float(self):
        #Test LET with float value
        tokens = [
            GrinToken(kind = GrinTokenKind.LET, text = "LET", location = GrinLocation(2, 1),
                      value = "LET"),
            GrinToken(kind = GrinTokenKind.IDENTIFIER, text = "Hi", location = GrinLocation(2, 5),
                      value = "Hi"),
            GrinToken(kind = GrinTokenKind.LITERAL_FLOAT, text = "2.89",
                      location = GrinLocation(2, 7), value = 2.89)
        ]
        implement_let(tokens, self.state)
        self.assertEqual(self.state.var["Hi"], 2.89)

    def test_implement_let_string(self):
        #Test LET with string value
        tokens = [
            GrinToken(kind = GrinTokenKind.LET, text = "LET", location = GrinLocation(3, 1),
                      value = "LET"),
            GrinToken(kind = GrinTokenKind.IDENTIFIER, text = "NAME", location = GrinLocation(3, 5),
                      value = "NAME"),
            GrinToken(kind = GrinTokenKind.LITERAL_STRING, text = '"Hello"',
                      location = GrinLocation(3, 10), value = "Hello")
        ]
        implement_let(tokens, self.state)
        self.assertEqual(self.state.var["NAME"], "Hello")

    def test_implement_let_variable(self):
        #Test LET with variable reference
        self.state.var["WAWA"] = 10
        tokens = [
            GrinToken(kind = GrinTokenKind.LET, text = "LET", location = GrinLocation(4, 1),
                      value = "LET"),
            GrinToken(kind = GrinTokenKind.IDENTIFIER, text = "BYEE!!", location = GrinLocation(4, 5),
                      value = "BYEE!!"),
            GrinToken(kind = GrinTokenKind.IDENTIFIER, text = "WAWA", location = GrinLocation(4, 7),
                      value = "WAWA")
        ]
        implement_let(tokens, self.state)
        self.assertEqual(self.state.var["BYEE!!"], 10)

    def test_implement_let_undefined_variable(self):
        #Test LET with variable reference no defined
        tokens = [
            GrinToken(kind = GrinTokenKind.LET, text = "LET", location = GrinLocation(5, 1),
                      value = "LET"),
            GrinToken(kind = GrinTokenKind.IDENTIFIER, text = "BLlew", location = GrinLocation(5, 5),
                      value = "BLlEW"),
            GrinToken(kind = GrinTokenKind.IDENTIFIER, text = "UNDEFINED",
                      location = GrinLocation(5, 7), value = "UNDEFINED")
        ]
        implement_let(tokens, self.state)
        self.assertEqual(self.state.var["BLlew"], 0)


if __name__ == '__main__':
    unittest.main()