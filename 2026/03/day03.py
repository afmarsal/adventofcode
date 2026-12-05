import unittest
import operator
import re
import functools
import operator as op
from collections import defaultdict
from pprint import pprint

def get_lines(filename):
    with open(filename) as f:
        return [l.strip() for l in f.readlines()]

def log(param='', end='\n'):
    print(param, end=end)
    pass

def log_nolf(param):
    log(param, end='')

def part1(filename):
    board = get_lines(filename)
    l = len(board)
    res = 0
    for i in range(l - 1):
        for j in range(l - 1):
            if board[i][j] == '#':
                # log(f'Checking {i}, {j}')
                for k in range(i + 1, l):
                    delta = k - i
                    if j + delta < l and board[i+delta][j] == '#' and board[i][j+delta] == '#' and board[i+delta][j+delta] == '#':
                        # log(f'Found square at {i}, {j} -> {k}')
                        res += 1
    return res

def part2(filename):
    board = get_lines(filename)
    l = len(board)
    res = 0
    for i in range(l - 1):
        for j in range(l - 1):
            if board[i][j] == '#':
                # log(f'Checking {i}, {j}')
                for ki in range(i, l):
                    for kj in range(j + 1, l):
                        di, dj = ki - i, kj - j
                        sq1i, sq1j = ki, kj
                        sq2i, sq2j = sq1i + dj, sq1j - di
                        sq3i, sq3j = sq2i - di, sq2j - dj
                        # log(f'Checking ({sq1i}, {sq1j}), ({sq2i}, {sq2j}), ({sq3i}, {sq3j})')
                        if 0 <= sq1i < l and 0 <= sq1j < l and 0 <= sq2i < l and 0 <= sq2j < l and 0 <= sq3i < l and 0 <= sq3j < l:
                            if board[sq1i][sq1j] == '#' and board[sq2i][sq2j] == '#' and board[sq3i][sq3j] == '#':
                                log(f'Found square at {i, j}, {sq1i, sq1j}, {sq2i, sq2j}, {sq3i, sq3j}')
                                res += 1
    return res


class TestPart1(unittest.TestCase):
    def test_sample(self):
        self.assertEqual(1, part1('sample1.txt'))

    def test_input(self):
        self.assertEqual(402, part1('input.txt'))

class TestPart2(unittest.TestCase):
    def test_sample(self):
        self.assertEqual(196, part2('sample2.txt'))

    def test_input(self):
        self.assertEqual(1929, part2('input.txt'))
