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

    # INNUM Tests
    def test_implement_innum_integer(self):
        old_stdin = sys.stdin
        sys.stdin = StringIO("42\n")

        tokens = [
            GrinToken(kind = GrinTokenKind.INNUM, text = "INNUM", location = GrinLocation(9, 1),
                      value = "INNUM"),
            GrinToken(kind = GrinTokenKind.IDENTIFIER, text = "NUM", location = GrinLocation(9, 7),
                      value = "NUM")
        ]
        implement_innum(tokens, self.state)
        sys.stdin = old_stdin
        self.assertEqual(self.state.var["NUM"], 42)

    def test_implement_innum_float(self):
        old_stdin = sys.stdin
        sys.stdin = StringIO("3.14\n")

        tokens = [
            GrinToken(kind = GrinTokenKind.INNUM, text = "INNUM", location = GrinLocation(10, 1),
                      value = "INNUM"),
            GrinToken(kind = GrinTokenKind.IDENTIFIER, text = "PI", location = GrinLocation(10, 7),
                      value = "PI")
        ]
        implement_innum(tokens, self.state)
        sys.stdin = old_stdin
        self.assertEqual(self.state.var["PI"], 3.14)

    def test_implement_innum_negative(self):
        old_stdin = sys.stdin
        sys.stdin = StringIO("-7\n")

        tokens = [
            GrinToken(kind = GrinTokenKind.INNUM, text = "INNUM", location = GrinLocation(11, 1),
                      value = "INNUM"),
            GrinToken(kind = GrinTokenKind.IDENTIFIER, text = "NEG", location = GrinLocation(11, 7),
                      value = "NEG")
        ]
        implement_innum(tokens, self.state)
        sys.stdin = old_stdin
        self.assertEqual(self.state.var["NEG"], -7)

    def test_implement_innum_zero(self):
        old_stdin = sys.stdin
        sys.stdin = StringIO("0\n")

        tokens = [
            GrinToken(kind = GrinTokenKind.INNUM, text = "INNUM", location = GrinLocation(12, 1),
                      value = "INNUM"),
            GrinToken(kind = GrinTokenKind.IDENTIFIER, text = "ZERO",
                      location = GrinLocation(12, 7), value = "ZERO")
        ]
        implement_innum(tokens, self.state)
        sys.stdin = old_stdin
        self.assertEqual(self.state.var["ZERO"], 0)

    def test_implement_innum_whitespace(self):
        old_stdin = sys.stdin
        sys.stdin = StringIO("  123  \n")
        tokens = [
            GrinToken(kind = GrinTokenKind.INNUM, text = "INNUM", location = GrinLocation(14, 1),
                      value = "INNUM"),
            GrinToken(kind = GrinTokenKind.IDENTIFIER, text = "TRIMMED",
                      location = GrinLocation(14, 7), value = "TRIMMED")
        ]
        implement_innum(tokens, self.state)
        sys.stdin = old_stdin
        self.assertEqual(self.state.var["TRIMMED"], 123)

    # INSTR Tests
    def test_implement_instr_basic(self):
        old_stdin = sys.stdin
        sys.stdin = StringIO("Hello World\n")
        tokens = [
            GrinToken(kind = GrinTokenKind.INSTR, text = "INSTR", location = GrinLocation(15, 1),
                      value = "INSTR"),
            GrinToken(kind = GrinTokenKind.IDENTIFIER, text = "TEXT",
                      location = GrinLocation(15, 7), value = "TEXT")
        ]
        implement_instr(tokens, self.state)
        sys.stdin = old_stdin
        self.assertEqual(self.state.var["TEXT"], "Hello World")

    def test_implement_instr_empty_string(self):
        old_stdin = sys.stdin
        sys.stdin = StringIO("\n")

        tokens = [
            GrinToken(kind = GrinTokenKind.INSTR, text = "INSTR", location = GrinLocation(16, 1),
                      value = "INSTR"),
            GrinToken(kind = GrinTokenKind.IDENTIFIER, text = "EMPTY_INPUT",
                      location = GrinLocation(16, 7), value = "EMPTY_INPUT")
        ]
        implement_instr(tokens, self.state)
        sys.stdin = old_stdin
        self.assertEqual(self.state.var["EMPTY_INPUT"], "")

    def test_implement_instr_with_spaces(self):
        old_stdin = sys.stdin
        sys.stdin = StringIO("  spaces  \n")
        tokens = [
            GrinToken(kind = GrinTokenKind.INSTR, text = "INSTR", location = GrinLocation(17, 1),
                      value = "INSTR"),
            GrinToken(kind = GrinTokenKind.IDENTIFIER, text = "SPACED",
                      location = GrinLocation(17, 7), value = "SPACED")
        ]
        implement_instr(tokens, self.state)
        sys.stdin = old_stdin
        self.assertEqual(self.state.var["SPACED"], "spaces")

    def test_implement_instr_numeric_as_string(self):
        old_stdin = sys.stdin
        sys.stdin = StringIO("123\n")
        tokens = [
            GrinToken(kind = GrinTokenKind.INSTR, text = "INSTR", location = GrinLocation(18, 1),
                      value = "INSTR"),
            GrinToken(kind = GrinTokenKind.IDENTIFIER, text = "NUM_STR",
                      location = GrinLocation(18, 7), value = "NUM_STR")
        ]
        implement_instr(tokens, self.state)
        sys.stdin = old_stdin
        self.assertEqual(self.state.var["NUM_STR"], "123")


if __name__ == '__main__':
    unittest.main()