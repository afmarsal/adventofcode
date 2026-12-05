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

WAYPOINT = 'roygbv'

def distance(i1, c1, i2, c2):
    if i1 == i2:
        return len(WAYPOINT)
    elif i1 < i2:
        return i2 - i1
    else:
        return len(WAYPOINT) - (i1 - i2)

def dist_table1():
    t = dict()
    for i1, c1 in enumerate(WAYPOINT):
        for i2, c2 in enumerate(WAYPOINT):
            t[(c1, c2)] = distance(i1, c1, i2, c2)
    return t

def part1(program):
    r = 0
    curr = 'r'
    dist = dist_table1()
    for p in program:
        r +=  dist[(curr, p )]
        curr = p
    return r


def dist_table2():
    t = dict()
    for i1, c1 in enumerate(WAYPOINT):
        for i2, c2 in enumerate(WAYPOINT):
            t[(c1, distance(i1, c1, i2, c2))] = c2
    return t


def part2(program):
    r = 0
    curr = 'r'
    # from curr point, get point with max distance
    program_counter = Counter(program)
    dist_table = dist_table2()
    while len(program_counter) > 0:
        for curr_dist in range(len(WAYPOINT), 0, -1):
            target_pos = dist_table[(curr, curr_dist)]
            if target_pos in program_counter:
                r += curr_dist
                program_counter[target_pos] -= 1
                if program_counter[target_pos] > 0:
                    r += len(WAYPOINT) * program_counter[target_pos]
                del program_counter[target_pos]
                # log(f"Target position: {target_pos}, Current distance: {curr_dist}, Current res: {r}")
                curr = target_pos
                break
    return r


class TestPart1(unittest.TestCase):
    def test_sample(self):
        self.assertEqual(16, part1('obbvb'))
        self.assertEqual(11, part1('roygbv'))
        self.assertEqual(30, part1('vbgyor'))
        self.assertEqual(35, part1('vvvvvv'))

    def test_input(self):
        self.assertEqual(3645, part1(input))

class TestPart2(unittest.TestCase):
    def test_sample(self):
        self.assertEqual(32, part2('rybryb'))
        self.assertEqual(33, part2('vrvbvg'))
        self.assertEqual(55, part2('groovyyoyo'))
        self.assertEqual(103, part2('roygbvroygbvroygbv'))
    def test_input(self):
        self.assertEqual(-1, part2(input))

input = """gogggvgoygogooooygggvyvrovogrovgyooyyrgggovogvogroryvorrgorrovvogvgogvroygoygvvovvgvroygoyrgvovvgoovyyrrroyvovvogrgvoorgggoovoyvvoogggrvroogyryygyyrogroorgogrgvyrvooyvvoggvgoygroogrovrgygggoygovgvvyrvvvovovorgggooorgvvgrrgyvgyoyogvgoyyovgoyrvvogvyvovoovoogrvggoggoooyoorgorrgrrvyrvyyggorggoogyrgyoovrgrgogorgyoovvrrovooorrovvorrryrvvorryrvgggvogrorrvoroggovvggoovovgoygvgrvgooorvvooooyyoogvroyrgorggrggogyygogggggyrogygrvgrooovoooorvoyrovvgygororvvvvrovroygyogryoogyyogogvygyororrgvgrggorgggvvvogrygrroyvoorovrovvgorgvygrvvovoyvovggyovoygggovrooygggovggogvrgvgrooogooooyoovrrgggggoogvyorvorvgggggyroryogrrgryoyvrgvgorgogoogovyvvyggvgrgroyrvgggogovvvovgrvvgooogggyvrggyrovvggrvvgggrrrvgvgoorvgogvryrvorvrvgoyoogoovgvgyygggyvgvyggoogrvoogovoyryvvvvgvrogovyovorrorgggyvvvvvgyvgvrgyvggvyggrogogrogoyrogoogoyoyovygoggvrgogovoggyyrgogggrggvoorvyooogyorooggrvyyogryggogrovvgvyvgyooovggrgyrrgovvgyroovyovggvyygggrgvrrggvvyggvvoovvvrovyvvgvovogrgvgvogoyrvovvogovgyvroorvgyovoyvgoooorgogrooyg"""