import math
import statistics
import unittest
import operator
import re
import functools
import operator as op
from collections import defaultdict, Counter
from pprint import pprint
from itertools import product

def get_lines(filename):
    with open(filename) as f:
        return [l.strip() for l in f.readlines()]

def log(param='', end='\n'):
    # print(param, end=end)
    pass

def log_nolf(param):
    log(param, end='')


def part1(instructions):
    inst = instructions.split(' ')
    # log(f'Instructions: {len(list(product(inst, repeat=3)))}')
    numbers = {0}
    for p in product(inst, repeat=3):
        num = 0
        log(f'Applying {p}')
        for op in p:
            if op == '[bksp]':
                num //= 10
            elif op == '[oct]':
                num = int(format(num, 'o'))
            elif op.startswith('[*'):
                num *= int(op[2])
            elif op.startswith('[/'):
                num //= int(op[2])
            elif op[2:4] == '->':
                num = int(str(num).replace(op[1], op[4]))
            else: # "pure number"
                num = num * 10 + int(op[1])
        numbers.add(num)
    return sum(numbers)


def process(all_ops, num):
    used = {num}
    pending = {0}
    while len(pending) > 0:
        num = pending.pop()
        for op in all_ops:
            num2 = 0
            if op == '[bksp]':
                num2 = num // 10
            elif op == '[oct]':
                num2 = int(format(num, 'o'))
            elif op.startswith('[*'):
                num2 = num * int(op[2])
            elif op.startswith('[/'):
                num2 = num // int(op[2])
            elif op[2:4] == '->':
                num2 = int(str(num).replace(op[1], op[4]))
            else: # "pure number"
                num2 = num * 10 + int(op[1])
            if num2 <= 9999 and num2 not in used:
                pending.add(num2)
                used.add(num2)

    return used


def part2(instructions):
    all_ops = instructions.split(' ')
    numbers = process(all_ops, 0)
    return sum(numbers)

class TestPart1(unittest.TestCase):
    def test_sample(self):
        self.assertEqual(4268, part1('[9] [*9] [/2] [1->9] [oct] [bksp]'))

    def test_input(self):
        self.assertEqual(19411, part1('[5] [*6] [1->9] [oct] [/3] [3] [*7] [bksp] [0->9]'))

class TestPart2(unittest.TestCase):
    def test_sample(self):
        self.assertEqual(35332647, part2('[9] [*9] [/2] [1->9] [oct] [bksp]'))

    def test_input(self):
        self.assertEqual(40602650, part2('[5] [*6] [1->9] [oct] [/3] [3] [*7] [bksp] [0->9]'))
