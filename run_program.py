from project3 import read
class Run:
    def __init__(self):
        self.var = {}
        self.labels = {}
        self.line = 0
        self.points = []
def execute(overall):
    state = Run()
    while state.line < len(overall):
        lines = overall[state.line]
        state.line += 1

