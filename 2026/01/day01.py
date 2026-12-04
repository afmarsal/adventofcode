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
        return map(int, [l.strip() for l in f.readlines()])

def log(param='', end='\n'):
    print(param, end=end)
    pass

def log_nolf(param):
    log(param, end='')

def part1(filename):
    scan = get_lines(filename)
    most_common = Counter(scan).most_common(3)
    r = math.prod(list(zip(*most_common))[0])
    return r

def part2(filename):
    scan = get_lines(filename)
    c = Counter(scan)
    for k, v in c.items():
        c[k] = 100000 - v
    r = math.prod(list(zip(*c.most_common(3)))[0])
    return r


class TestPart1(unittest.TestCase):
    def test_sample(self):
        self.assertEqual(186276, part1('sample.txt'))

    def test_input(self):
        self.assertEqual(289762200, part1('input.txt'))

class TestPart2(unittest.TestCase):
    def test_sample(self):
        self.assertEqual(193050, part2('sample.txt'))

    def test_input(self):
        self.assertEqual(67156852, part2('input.txt'))
