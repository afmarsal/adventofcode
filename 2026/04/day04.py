import math
import statistics
import unittest
import operator
import re
import functools
import operator as op
from collections import defaultdict, Counter
from pprint import pprint

def get_lines(filename):
    with open(filename) as f:
        return [l.strip() for l in f.readlines()]

def log(param='', end='\n'):
    print(param, end=end)
    pass

def log_nolf(param):
    log(param, end='')


def process1(line):
    s = set(line)
    s.discard('?')
    if len(s) == 0 or len(s) == 1:
        return 1
    if len(s) == len(line):
        return len(s)
    log(f'\nline: {line}')
    for pattern_length in range(len(s), len(line) + 1):
        log(f'pattern_length={pattern_length}')
        pattern = [' '] * pattern_length
        for char in s:
            indexes = [i for i, c in enumerate(line) if c == char]
            valid = True
            for idx in indexes:
                idx2 = idx % pattern_length
                if pattern[idx2] == ' ' or pattern[idx2] == char:
                    pattern[idx2] = char
                else:
                    valid = False
                    break
            if not valid:
                break
        else:
            # pattern found
            break
    log(f'pattern: {"".join(pattern)}')
    return len(pattern)


def part1(filename):
    scan = get_lines(filename)
    res = 0
    for line in scan:
        res += process1(line)
    return res

def part2(filename):
    scan = get_lines(filename)
    least_common = Counter(scan).most_common()[:-4:-1]
    r = math.prod(list(zip(*least_common))[0])
    return r


class TestPart1(unittest.TestCase):
    def test_sample(self):
        self.assertEqual(16, part1('sample.txt'))

    def test_input(self):
        # 7694, 7835 too low
        self.assertEqual(-1, part1('input.txt'))

class TestPart2(unittest.TestCase):
    def test_sample(self):
        self.assertEqual(193050, part2('sample.txt'))

    def test_input(self):
        self.assertEqual(67156852, part2('input.txt'))
