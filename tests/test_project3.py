import unittest
from grin.token import GrinToken, GrinTokenKind, GrinLocation
from run_program import execute
import sys
from io import StringIO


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



if __name__ == '__main__':
    unittest.main()