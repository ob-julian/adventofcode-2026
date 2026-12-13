import os


def file_reader(file_path):
    with open(os.path.join(os.path.dirname(__file__), file_path), 'r') as f:
        return f.read().splitlines()

class in_range:

    def __init__(self, low, high):
        self.low = low
        self.high = high

    def copy(self):
        return in_range(self.low, self.high)

    def shift_plus(self, value):
        self.high -= value
        self.low -= value

    def shift_minus(self, value):
        high = value - self.high
        low = value - self.low
        # that shit inverses
        self.high = low
        self.low = high

    def shift(self, instruction):
        instruction = instruction[6:]
        if " - " in instruction:
            p1, p2 = instruction.split(" - ")
            self.shift_minus(int(p1))
        else:
            p1, p2 = instruction.split(" + ")
            self.shift_plus(int(p2))

    def get_len(self):
        return self.high - self.low + 1

    def if_part(self, instruction):
        acc_part, if_part = instruction.split(" if ")
        bevor = self.copy()
        bevor.shift(acc_part)
        #print("possible ", self, bevor)
        bevor.cut_bevor(if_part)
        self.cut_after(if_part)
        #print("cutt ", self, bevor)
        if not self.is_valid() and not bevor.is_valid():
            return []
        if not self.is_valid():
            return [bevor]
        if not bevor.is_valid():
            return [self]
        if self.combine(bevor):
            return [self]
        return [self, bevor]

    def cut_bevor(self, if_part):
        if " > " in if_part:
            p1, p2 = if_part.split(" > ",)
            self.low = max(self.low, int(p2)+1)
        else:
            p1, p2 = if_part.split( " < ")
            self.high = min(self.high, int(p2)-1)

    def cut_after(self, if_part):
            if " < " in if_part:
                p1, p2 = if_part.split(" < ")
                self.low = max(self.low, int(p2))
            else:
                p1, p2 = if_part.split(" > ")
                self.high = min(self.high, int(p2))

    def is_valid(self):
        return self.high >= self.low

    def combine(self, other):
        if self.low <= other.high + 1 and other.low <= self.high + 1:
            self.low = min(self.low, other.low)
            self.high = max(self.high, other.high)
            return True
        return False

    def __str__(self):
        return "range from: " + str(self.low) + " - " + str(self.high)

class wahrehouse:
    def __init__(self, instructions):
        self.acc = 0
        self.instructions = instructions
        self.possilbe_accs = set()

    def solve1(self, start_acc):
        self.acc = start_acc
        for instrction in self.instructions:
            self.execute(instrction)
        return self.acc

    def execute(self, instruction):
        instr = instruction.replace("acc", "self.acc")
        if "if" in instr:
            instr += " else self.acc"
        exec(instr)

    def inv_execute(self, instruction):
        #print([str(x) for x in self.possilbe_accs])
        #print("applying:")
        #print(instruction)
        if " if " not in instruction:
            for acc in self.possilbe_accs:
                acc.shift(instruction)
        else:
            new_pos_accs = list()
            for pos_acc in self.possilbe_accs:
                result = pos_acc.if_part(instruction)
                #print("retuns: ", [str(x)for x in result])
                for res in result:
                    new_pos_accs.append(res)

            merged = []
            for r in sorted(new_pos_accs, key=lambda r: r.low):
                if merged and merged[-1].combine(r):
                    continue
                merged.append(r)

            self.possilbe_accs = merged

    def solve2(self, start):
        self.possilbe_accs = [in_range(start, start)]
        for i, instrction in enumerate(self.instructions[::-1]):
            print("instrction: ", i , "/", len(self.instructions), " with: ", len(self.possilbe_accs))
            self.inv_execute(instrction)
        #print([str(x) for x in self.possilbe_accs])
        return sum([i.get_len() for i in self.possilbe_accs if i.is_valid()])

def solver1(input_lines):
    return wahrehouse(input_lines).solve1(2026)

def solver2(input_lines): 
    return wahrehouse(input_lines).solve2(2026)

if __name__ == "__main__":
    FILE = "input.txt"
    #FILE = "test.txt"

    INPUT = file_reader(FILE)
    print("Advent of Code: Day 11")

    print("Solution for Part 1:", solver1(INPUT))
    print("Solution for Part 2:", solver2(INPUT))
