import unittest
import sys
from io import StringIO
from grin.token import GrinToken, GrinTokenKind, GrinLocation
from run_program import Run
from handling_var import implement_print, implement_goto, implement_gosub, implement_return, \
    implement_innum, implement_instr, labels


class TestHandlingVar(unittest.TestCase):
    #Test the handling_var module function

    def setUp(self):
        """Set up test fixtures"""
        self.state = Run([])
        self.state.var["X"] = 42
        self.state.var["MESSAGE"] = "Hello World"
        self.state.var["FLOAT"] = 3.14
        self.state.var["EMPTY"] = ""
        self.held, sys.stdout = sys.stdout, StringIO()

    # PRINT Tests
    def test_implement_print_integer(self):
        tokens = [
            GrinToken(kind = GrinTokenKind.PRINT, text = "PRINT", location = GrinLocation(1, 1),
                      value = "PRINT"),
            GrinToken(kind = GrinTokenKind.IDENTIFIER, text = "X", location = GrinLocation(1, 7),
                      value = "X")
        ]
        implement_print(tokens, self.state)
        output = sys.stdout.getvalue().strip()
        self.assertEqual(output, "42")

    def test_implement_print_string(self):
        tokens = [
            GrinToken(kind = GrinTokenKind.PRINT, text = "PRINT", location = GrinLocation(2, 1),
                      value = "PRINT"),
            GrinToken(kind = GrinTokenKind.IDENTIFIER, text = "MESSAGE",
                      location = GrinLocation(2, 7), value = "MESSAGE")
        ]
        implement_print(tokens, self.state)
        output = sys.stdout.getvalue().strip()
        self.assertEqual(output, "Hello World")

    def test_implement_print_literal_string(self):
        tokens = [
            GrinToken(kind = GrinTokenKind.PRINT, text = "PRINT", location = GrinLocation(3, 1),
                      value = "PRINT"),
            GrinToken(kind = GrinTokenKind.LITERAL_STRING, text = '"Direct"',
                      location = GrinLocation(3, 7), value = "Direct")
        ]
        implement_print(tokens, self.state)
        output = sys.stdout.getvalue().strip()
        self.assertEqual(output, "Direct")

    def test_implement_print_literal_integer(self):
        tokens = [
            GrinToken(kind = GrinTokenKind.PRINT, text = "PRINT", location = GrinLocation(4, 1),
                      value = "PRINT"),
            GrinToken(kind = GrinTokenKind.LITERAL_INTEGER, text = "123",
                      location = GrinLocation(4, 7), value = 123)
        ]
        implement_print(tokens, self.state)
        output = sys.stdout.getvalue().strip()
        self.assertEqual(output, "123")

    def test_implement_print_literal_float(self):
        tokens = [
            GrinToken(kind = GrinTokenKind.PRINT, text = "PRINT", location = GrinLocation(5, 1),
                      value = "PRINT"),
            GrinToken(kind = GrinTokenKind.LITERAL_FLOAT, text = "2.718",
                      location = GrinLocation(5, 7), value = 2.718)
        ]
        implement_print(tokens, self.state)
        output = sys.stdout.getvalue().strip()
        self.assertEqual(output, "2.718")

    def test_implement_print_float_variable(self):
        tokens = [
            GrinToken(kind = GrinTokenKind.PRINT, text = "PRINT", location = GrinLocation(6, 1),
                      value = "PRINT"),
            GrinToken(kind = GrinTokenKind.IDENTIFIER, text = "FLOAT",
                      location = GrinLocation(6, 7), value = "FLOAT")
        ]
        implement_print(tokens, self.state)
        output = sys.stdout.getvalue().strip()
        self.assertEqual(output, "3.14")

    def test_implement_print_empty_string(self):
        tokens = [
            GrinToken(kind = GrinTokenKind.PRINT, text = "PRINT", location = GrinLocation(7, 1),
                      value = "PRINT"),
            GrinToken(kind = GrinTokenKind.IDENTIFIER, text = "EMPTY",
                      location = GrinLocation(7, 7), value = "EMPTY")
        ]
        implement_print(tokens, self.state)
        output = sys.stdout.getvalue().strip()
        self.assertEqual(output, "")

    def test_implement_print_undefined_variable(self):
        tokens = [
            GrinToken(kind = GrinTokenKind.PRINT, text = "PRINT", location = GrinLocation(8, 1),
                      value = "PRINT"),
            GrinToken(kind = GrinTokenKind.IDENTIFIER, text = "UNDEFINED",
                      location = GrinLocation(8, 7), value = "UNDEFINED")
        ]
        implement_print(tokens, self.state)
        output = sys.stdout.getvalue().strip()
        self.assertEqual(output, "0")
