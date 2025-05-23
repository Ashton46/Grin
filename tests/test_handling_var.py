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

    # LABELS Tests
    def test_labels_basic(self):
        program = [
            [GrinToken(kind = GrinTokenKind.PRINT, text = "PRINT", location = GrinLocation(19, 1),
                       value = "PRINT"),
             GrinToken(kind = GrinTokenKind.LITERAL_STRING, text = '"Hello"',
                       location = GrinLocation(19, 7), value = "Hello")],
            [GrinToken(kind = GrinTokenKind.IDENTIFIER, text = "LOOP",
                       location = GrinLocation(20, 1), value = "LOOP"),
             GrinToken(kind = GrinTokenKind.COLON, text = ":", location = GrinLocation(20, 5),
                       value = ":")],
            [GrinToken(kind = GrinTokenKind.PRINT, text = "PRINT", location = GrinLocation(21, 1),
                       value = "PRINT"),
             GrinToken(kind = GrinTokenKind.LITERAL_STRING, text = '"World"',
                       location = GrinLocation(21, 7), value = "World")]
        ]
        label_dict = labels(program)
        self.assertEqual(label_dict["LOOP"], 1)
    def test_labels_multiple_labels(self):
        program = [
            [GrinToken(kind = GrinTokenKind.IDENTIFIER, text = "START",
                       location = GrinLocation(22, 1), value = "START"),
             GrinToken(kind = GrinTokenKind.COLON, text = ":", location = GrinLocation(22, 6),
                       value = ":")],
            [GrinToken(kind = GrinTokenKind.PRINT, text = "PRINT", location = GrinLocation(23, 1),
                       value = "PRINT"),
             GrinToken(kind = GrinTokenKind.LITERAL_STRING, text = '"Hello"',
                       location = GrinLocation(23, 7), value = "Hello")],
            [GrinToken(kind = GrinTokenKind.IDENTIFIER, text = "END",
                       location = GrinLocation(24, 1), value = "END"),
             GrinToken(kind = GrinTokenKind.COLON, text = ":", location = GrinLocation(24, 4),
                       value = ":")],
            [GrinToken(kind = GrinTokenKind.PRINT, text = "PRINT", location = GrinLocation(25, 1),
                       value = "PRINT"),
             GrinToken(kind = GrinTokenKind.LITERAL_STRING, text = '"Goodbye"',
                       location = GrinLocation(25, 7), value = "Goodbye")]
        ]
        label_dict = labels(program)
        self.assertEqual(label_dict["START"], 0)
        self.assertEqual(label_dict["END"], 2)

    def test_labels_no_labels(self):
        program = [
            [GrinToken(kind = GrinTokenKind.PRINT, text = "PRINT", location = GrinLocation(26, 1),
                       value = "PRINT"),
             GrinToken(kind = GrinTokenKind.LITERAL_STRING, text = '"Hello"',
                       location = GrinLocation(26, 7), value = "Hello")],
            [GrinToken(kind = GrinTokenKind.PRINT, text = "PRINT", location = GrinLocation(27, 1),
                       value = "PRINT"),
             GrinToken(kind = GrinTokenKind.LITERAL_STRING, text = '"World"',
                       location = GrinLocation(27, 7), value = "World")]
        ]
        label_dict = labels(program)
        self.assertEqual(len(label_dict), 0)

    def test_labels_empty_program(self):
        program = []
        label_dict = labels(program)
        self.assertEqual(len(label_dict), 0)

    # GOTO Tests
    def test_implement_goto_relative_positive(self):
        self.state.program = [[], [], [], []]
        self.state.line = 1

        tokens = [
            GrinToken(kind = GrinTokenKind.GOTO, text = "GOTO", location = GrinLocation(31, 1),
                      value = "GOTO"),
            GrinToken(kind = GrinTokenKind.LITERAL_INTEGER, text = "2",
                      location = GrinLocation(31, 6), value = 2)
        ]
        implement_goto(tokens, self.state)
        self.assertEqual(self.state.line, 3)

    def test_implement_goto_relative_negative(self):
        self.state.program = [[], [], [], []]
        self.state.line = 3

        tokens = [
            GrinToken(kind = GrinTokenKind.GOTO, text = "GOTO", location = GrinLocation(32, 1),
                      value = "GOTO"),
            GrinToken(kind = GrinTokenKind.LITERAL_INTEGER, text = "-2",
                      location = GrinLocation(32, 6), value = -2)
        ]
        implement_goto(tokens, self.state)
        self.assertEqual(self.state.line, 1)

    def test_implement_goto_relative_zero(self):
        self.state.program = [[], [], [], []]
        self.state.line = 2

        tokens = [
            GrinToken(kind = GrinTokenKind.GOTO, text = "GOTO", location = GrinLocation(33, 1),
                      value = "GOTO"),
            GrinToken(kind = GrinTokenKind.LITERAL_INTEGER, text = "0",
                      location = GrinLocation(33, 6), value = 0)
        ]
        implement_goto(tokens, self.state)
        self.assertEqual(self.state.line, 2)

    def test_implement_goto_label(self):
        self.state.labels["LOOP"] = 5
        self.state.program = [[] for i in range(10)]

        tokens = [
            GrinToken(kind = GrinTokenKind.GOTO, text = "GOTO", location = GrinLocation(34, 1),
                      value = "GOTO"),
            GrinToken(kind = GrinTokenKind.LITERAL_STRING, text = '"LOOP"',
                      location = GrinLocation(34, 6), value = "LOOP")
        ]
        implement_goto(tokens, self.state)
        self.assertEqual(self.state.line, 5)

    def test_implement_goto_identifier_label(self):
        self.state.labels["LOOP"] = 5
        self.state.program = [[] for i in range(10)]

        tokens = [
            GrinToken(kind = GrinTokenKind.GOTO, text = "GOTO", location = GrinLocation(35, 1),
                      value = "GOTO"),
            GrinToken(kind = GrinTokenKind.IDENTIFIER, text = "LOOP",
                      location = GrinLocation(35, 6), value = "LOOP")
        ]
        implement_goto(tokens, self.state)
        self.assertEqual(self.state.line, 5)

    def test_implement_goto_invalid_label(self):
        tokens = [
            GrinToken(kind = GrinTokenKind.GOTO, text = "GOTO", location = GrinLocation(36, 1),
                      value = "GOTO"),
            GrinToken(kind = GrinTokenKind.LITERAL_STRING, text = '"NONEXISTENT"',
                      location = GrinLocation(36, 6), value = "NONEXISTENT")
        ]
        with self.assertRaises(ValueError):
            implement_goto(tokens, self.state)

    def test_implement_goto_out_of_bounds(self):
        self.state.program = [[], [], []]
        self.state.line = 1

        tokens = [
            GrinToken(kind = GrinTokenKind.GOTO, text = "GOTO", location = GrinLocation(37, 1),
                      value = "GOTO"),
            GrinToken(kind = GrinTokenKind.LITERAL_INTEGER, text = "5",
                      location = GrinLocation(37, 6), value = 5)
        ]
        with self.assertRaises(ValueError):
            implement_goto(tokens, self.state)

    def test_implement_goto_negative_out_of_bounds(self):
        self.state.program = [[], [], []]
        self.state.line = 1

        tokens = [
            GrinToken(kind = GrinTokenKind.GOTO, text = "GOTO", location = GrinLocation(38, 1),
                      value = "GOTO"),
            GrinToken(kind = GrinTokenKind.LITERAL_INTEGER, text = "-5",
                      location = GrinLocation(38, 6), value = -5)
        ]
        with self.assertRaises(ValueError):
            implement_goto(tokens, self.state)

    def test_implement_goto_invalid_target_type(self):
        tokens = [
            GrinToken(kind = GrinTokenKind.GOTO, text = "GOTO", location = GrinLocation(39, 1),
                      value = "GOTO"),
            GrinToken(kind = GrinTokenKind.LITERAL_FLOAT, text = "3.5",
                      location = GrinLocation(39, 6), value = 3.5)
        ]
        with self.assertRaises(ValueError):
            implement_goto(tokens, self.state)

    # GOSUB Tests
    def test_implement_gosub_basic(self):
        self.state.program = [[], [], [], []]
        self.state.line = 1

        tokens = [
            GrinToken(kind = GrinTokenKind.GOSUB, text = "GOSUB", location = GrinLocation(40, 1),
                      value = "GOSUB"),
            GrinToken(kind = GrinTokenKind.LITERAL_INTEGER, text = "2",
                      location = GrinLocation(40, 7), value = 2)
        ]
        implement_gosub(tokens, self.state)
        self.assertEqual(self.state.line, 3)
        self.assertEqual(len(self.state.points), 1)
        self.assertEqual(self.state.points[0], 2)

    def test_implement_gosub_label(self):
        self.state.labels["SUBROUTINE"] = 5
        self.state.program = [[] for _ in range(10)]

        tokens = [
            GrinToken(kind = GrinTokenKind.GOSUB, text = "GOSUB", location = GrinLocation(41, 1),
                      value = "GOSUB"),
            GrinToken(kind = GrinTokenKind.LITERAL_STRING, text = '"SUBROUTINE"',
                      location = GrinLocation(41, 7), value = "SUBROUTINE")
        ]
        implement_gosub(tokens, self.state)
        self.assertEqual(self.state.line, 5)
        self.assertEqual(len(self.state.points), 1)
        self.assertEqual(self.state.points[0], 1)

    def test_implement_gosub_out_of_bounds(self):
        self.state.program = [[], [], []]
        self.state.line = 1

        tokens = [
            GrinToken(kind = GrinTokenKind.GOSUB, text = "GOSUB", location = GrinLocation(42, 1),
                      value = "GOSUB"),
            GrinToken(kind = GrinTokenKind.LITERAL_INTEGER, text = "10",
                      location = GrinLocation(42, 7), value = 10)
        ]
        with self.assertRaises(ValueError):
            implement_gosub(tokens, self.state)

    # RETURN Tests
    def test_implement_return_basic(self):
        self.state.points = [2]
        implement_return(self.state)
        self.assertEqual(self.state.line, 2)
        self.assertEqual(len(self.state.points), 0)

    def test_implement_return_nested(self):
        self.state.points = [1, 3, 5]
        implement_return(self.state)
        self.assertEqual(self.state.line, 5)
        self.assertEqual(len(self.state.points), 2)

    def test_implement_return_without_gosub(self):
        with self.assertRaises(ValueError):
            implement_return(self.state)

if __name__ == '__main__':
    unittest.main()