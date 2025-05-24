import unittest
from grin.token import GrinToken, GrinTokenKind, GrinLocation
from run_program import execute, Run
import sys
from io import StringIO
import project3

class TestIntegration(unittest.TestCase):
    #run_program tests combining multiple functions

    def setUp(self):
        self.location = GrinLocation(1, 1)
        self.held, sys.stdout = sys.stdout, StringIO()

    def tearDown(self):
        sys.stdout = self.held

    def create_token(self, kind, text, value = None):
        return GrinToken(kind = kind, text = text, location = self.location, value = value)

    def test_variable_assignment_and_print(self):
        program = [
            [self.create_token(GrinTokenKind.LET, "LET"),
             self.create_token(GrinTokenKind.IDENTIFIER, "X"),
             self.create_token(GrinTokenKind.LITERAL_INTEGER, "42", 42)],
            [self.create_token(GrinTokenKind.PRINT, "PRINT"),
             self.create_token(GrinTokenKind.IDENTIFIER, "X")],
            [self.create_token(GrinTokenKind.END, "END")]
        ]
        execute(program)
        output = sys.stdout.getvalue().strip()
        self.assertEqual(output, "42")
    def test_arithmetic_chain(self):
        program = [
            [self.create_token(GrinTokenKind.LET, "LET"),
             self.create_token(GrinTokenKind.IDENTIFIER, "X"),
             self.create_token(GrinTokenKind.LITERAL_INTEGER, "10", 10)],
            [self.create_token(GrinTokenKind.ADD, "ADD"),
             self.create_token(GrinTokenKind.IDENTIFIER, "X"),
             self.create_token(GrinTokenKind.LITERAL_INTEGER, "5", 5)],
            [self.create_token(GrinTokenKind.MULT, "MULT"),
             self.create_token(GrinTokenKind.IDENTIFIER, "X"),
             self.create_token(GrinTokenKind.LITERAL_INTEGER, "2", 2)],
            [self.create_token(GrinTokenKind.PRINT, "PRINT"),
             self.create_token(GrinTokenKind.IDENTIFIER, "X")],
            [self.create_token(GrinTokenKind.END, "END")]
        ]


    def test_gosub_return(self):
        program = [
            [self.create_token(GrinTokenKind.LET, "LET"),
             self.create_token(GrinTokenKind.IDENTIFIER, "X"),
             self.create_token(GrinTokenKind.LITERAL_INTEGER, "1", 1)],
            [self.create_token(GrinTokenKind.GOSUB, "GOSUB"),
             self.create_token(GrinTokenKind.LITERAL_INTEGER, "3", 3)],
            [self.create_token(GrinTokenKind.PRINT, "PRINT"),
             self.create_token(GrinTokenKind.IDENTIFIER, "X")],  # Should print 2
            [self.create_token(GrinTokenKind.END, "END")],
            [self.create_token(GrinTokenKind.LET, "LET"),
             self.create_token(GrinTokenKind.IDENTIFIER, "X"),
             self.create_token(GrinTokenKind.LITERAL_INTEGER, "2", 2)],
            [self.create_token(GrinTokenKind.RETURN, "RETURN")]
        ]
        execute(program)
        output = sys.stdout.getvalue().strip()
        self.assertEqual(output, "2")

    def test_return_without_gosub(self):
        program = [
            [self.create_token(GrinTokenKind.RETURN, "RETURN")],
            [self.create_token(GrinTokenKind.END, "END")]
        ]
        execute(program)
        output = sys.stdout.getvalue().strip()
        self.assertIn("RETURN without GOSUB", output)

    def test_unknown_command(self):
        program = [
            [self.create_token(GrinTokenKind.IDENTIFIER, "UNKNOWN")],
            [self.create_token(GrinTokenKind.END, "END")]
        ]
        execute(program)
        output = sys.stdout.getvalue().strip()
        self.assertIn("Unknown", output)

    def test_empty_program(self):
        program = []
        execute(program)
        output = sys.stdout.getvalue().strip()
        self.assertEqual(output, "")

    def test_program_with_only_end(self):
        program = [
            [self.create_token(GrinTokenKind.END, "END")]
        ]
        execute(program)
        output = sys.stdout.getvalue().strip()
        self.assertEqual(output, "")

    def test_division_by_zero(self):
        program = [
            [self.create_token(GrinTokenKind.LET, "LET"),
             self.create_token(GrinTokenKind.IDENTIFIER, "X"),
             self.create_token(GrinTokenKind.LITERAL_INTEGER, "1", 1)],
            [self.create_token(GrinTokenKind.DIV, "DIV"),
             self.create_token(GrinTokenKind.IDENTIFIER, "X"),
             self.create_token(GrinTokenKind.LITERAL_INTEGER, "0", 0)],
            [self.create_token(GrinTokenKind.END, "END")]
        ]
        execute(program)
        output = sys.stdout.getvalue().strip()
        self.assertIn("Cannot divide by 0", output)

    def test_goto_unconditional(self):
        program = [
            [self.create_token(GrinTokenKind.GOTO, "GOTO"),
             self.create_token(GrinTokenKind.LITERAL_INTEGER, "2", 2)],
            [self.create_token(GrinTokenKind.PRINT, "PRINT"),
             self.create_token(GrinTokenKind.LITERAL_STRING, "FAIL", "FAIL")],
            [self.create_token(GrinTokenKind.PRINT, "PRINT"),
             self.create_token(GrinTokenKind.LITERAL_STRING, "OK", "OK")],
            [self.create_token(GrinTokenKind.END, "END")]
        ]
        execute(program)
        output = sys.stdout.getvalue().strip()
        self.assertEqual(output, "OK")

    def test_goto_conditional_false(self):
        program = [
            [self.create_token(GrinTokenKind.LET, "LET"),
             self.create_token(GrinTokenKind.IDENTIFIER, "X"),
             self.create_token(GrinTokenKind.LITERAL_INTEGER, "5", 5)],
            [self.create_token(GrinTokenKind.GOTO, "GOTO"),
             self.create_token(GrinTokenKind.LITERAL_INTEGER, "3", 3),
             self.create_token(GrinTokenKind.IF, "IF"),
             self.create_token(GrinTokenKind.IDENTIFIER, "X"),
             self.create_token(GrinTokenKind.EQUAL, "=", None),
             self.create_token(GrinTokenKind.LITERAL_INTEGER, "10", 10)],
            [self.create_token(GrinTokenKind.PRINT, "PRINT"),
             self.create_token(GrinTokenKind.LITERAL_STRING, "OK", "OK")],
            [self.create_token(GrinTokenKind.END, "END")]
        ]
        execute(program)
        output = sys.stdout.getvalue().strip()
        self.assertEqual(output, "OK")

    def test_innum_instruction(self):
        original_stdin = sys.stdin
        sys.stdin = StringIO('7\n')
        program = [
            [self.create_token(GrinTokenKind.INNUM, "INNUM"),
             self.create_token(GrinTokenKind.IDENTIFIER, "A")],
            [self.create_token(GrinTokenKind.PRINT, "PRINT"),
             self.create_token(GrinTokenKind.IDENTIFIER, "A")],
            [self.create_token(GrinTokenKind.END, "END")]
        ]
        try:
            execute(program)
            output = sys.stdout.getvalue().strip()
            self.assertEqual(output, "7")
        finally:
            sys.stdin = original_stdin

    def test_instr_instruction(self):
        original_stdin = sys.stdin
        sys.stdin = StringIO('Hello World\n')
        program = [
            [self.create_token(GrinTokenKind.INSTR, "INSTR"),
             self.create_token(GrinTokenKind.IDENTIFIER, "S")],
            [self.create_token(GrinTokenKind.PRINT, "PRINT"),
             self.create_token(GrinTokenKind.IDENTIFIER, "S")],
            [self.create_token(GrinTokenKind.END, "END")]
        ]
        try:
            execute(program)
            output = sys.stdout.getvalue().strip()
            self.assertEqual(output, "Hello World")
        finally:
            sys.stdin = original_stdin

    def test_labels_in_program(self):
        program = [
            [self.create_token(GrinTokenKind.IDENTIFIER, "Start"),
             self.create_token(GrinTokenKind.COLON, ":")],
            [self.create_token(GrinTokenKind.END, "END")]
        ]
        state = Run(program)
        self.assertIn("START", state.labels)
        self.assertEqual(state.labels["START"], 0)

    def test_invalid_goto_operator(self):
        program = [
            [self.create_token(GrinTokenKind.LET, "LET"),
             self.create_token(GrinTokenKind.IDENTIFIER, "X"),
             self.create_token(GrinTokenKind.LITERAL_INTEGER, "5", 5)],
            [self.create_token(GrinTokenKind.GOTO, "GOTO"),
             self.create_token(GrinTokenKind.LITERAL_INTEGER, "3", 3),
             self.create_token(GrinTokenKind.IF, "IF"),
             self.create_token(GrinTokenKind.IDENTIFIER, "X"),
             self.create_token(GrinTokenKind.IDENTIFIER, "UNKNOWN"),
             self.create_token(GrinTokenKind.LITERAL_INTEGER, "5", 5)]
        ]
        execute(program)
        output = sys.stdout.getvalue().strip()
        self.assertIn("Error", output)

    def test_math_with_undefined_variable_defaults_to_zero(self):
        program = [
            [self.create_token(GrinTokenKind.ADD, "ADD"),
             self.create_token(GrinTokenKind.IDENTIFIER, "Y"),
             self.create_token(GrinTokenKind.LITERAL_INTEGER, "5", 5)],
            [self.create_token(GrinTokenKind.PRINT, "PRINT"),
             self.create_token(GrinTokenKind.IDENTIFIER, "Y")],
            [self.create_token(GrinTokenKind.END, "END")]
        ]
        execute(program)
        output = sys.stdout.getvalue().strip()
        self.assertEqual(output, "5")

    def test_program_with_blank_lines(self):
        program = [
            [],
            [self.create_token(GrinTokenKind.PRINT, "PRINT"),
             self.create_token(GrinTokenKind.LITERAL_INTEGER, "1", 1)],
            [],
            [self.create_token(GrinTokenKind.END, "END")],
            []
        ]
        execute(program)
        output = sys.stdout.getvalue().strip()
        self.assertEqual(output, "1")


class TestReadFunction(unittest.TestCase):

    def test_read_single_line(self):
        original_stdin = sys.stdin
        sys.stdin = StringIO('PRINT "Hello"\n.\n')

        try:
            result = project3.read()
            self.assertEqual(result, ['PRINT "Hello"'])
        finally:
            sys.stdin = original_stdin

    def test_read_multiple_lines(self):
        original_stdin = sys.stdin
        sys.stdin = StringIO('LET X 5\nPRINT X\nADD X 10\n.\n')

        try:
            result = project3.read()
            self.assertEqual(result, ['LET X 5', 'PRINT X', 'ADD X 10'])
        finally:
            sys.stdin = original_stdin

    def test_read_empty_program(self):
        original_stdin = sys.stdin
        sys.stdin = StringIO('.\n')

        try:
            result = project3.read()
            self.assertEqual(result, [])
        finally:
            sys.stdin = original_stdin

    def test_read_with_empty_lines(self):
        original_stdin = sys.stdin
        sys.stdin = StringIO('PRINT "Hello"\n\n   \nPRINT "World"\n.\n')

        try:
            result = project3.read()
            self.assertEqual(result, ['PRINT "Hello"', 'PRINT "World"'])
        finally:
            sys.stdin = original_stdin

    def test_read_with_whitespace_stripping(self):
        original_stdin = sys.stdin
        sys.stdin = StringIO('  PRINT "Hello"  \n\tLET X 5\t\n.\n')

        try:
            result = project3.read()
            self.assertEqual(result, ['PRINT "Hello"', 'LET X 5'])
        finally:
            sys.stdin = original_stdin

    def test_read_only_whitespace_lines(self):
        original_stdin = sys.stdin
        sys.stdin = StringIO('   \n\t\t\n    \n.\n')

        try:
            result = project3.read()
            self.assertEqual(result, [])
        finally:
            sys.stdin = original_stdin

    def test_read_mixed_content(self):
        original_stdin = sys.stdin
        sys.stdin = StringIO('PRINT "Start"\n\n  \nLET A 1\n   \nPRINT A\n\t\n.\n')

        try:
            result = project3.read()
            self.assertEqual(result, ['PRINT "Start"', 'LET A 1', 'PRINT A'])
        finally:
            sys.stdin = original_stdin
    def test_read_with_tabs_and_spaces(self):
        original_stdin = sys.stdin
        sys.stdin = StringIO('\tPRINT "Tab"\n    PRINT "Spaces"    \n.\n')
        try:
            result = project3.read()
            self.assertEqual(result, ['PRINT "Tab"', 'PRINT "Spaces"'])
        finally:
            sys.stdin = original_stdin

if __name__ == '__main__':
    unittest.main()