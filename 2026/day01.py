'''
   ╒══════════════════╕ ╓─ ──── ─ ──══── ─ ────── ─ ────── ─ ──══── ─ ──── ─┐ 
 ┌─┤▌  SCRIPT INFO   ▐├─╜ ▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀ └┐
 █ ╘══════════════════╛                                                      █
 █   [ Filename ............................................... day01.py ]   █
 █   [ Type ................................. Advent of Code 2026 puzzle ]   █
 █                                                                           █
 █   Day 1: Dusty Shed                                                       █
 █   https://adventofcode.com/2026/day/1                                     █
 █                                                                           █
 █             [ Written by ........................... telsak ]             █
 █             [ Created date .................... Dec 1, 2026 ]             █
 █             [ Solved date .................... Dec 03, 2026 ]             █
 └┐ ▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄ ┌┘
  └ ──── ─ ──══── ─ ────── ─ ───── ─ ──══── ─ ──── ─ ────── ─ ──══── ─ ──── ┘
'''

from aoc_utils import get_data
import time
import sys

def part_one(indata):
  # do stuff
  num_array = [int(line) for line in indata]
  a = {num_array[0]: 1}
  for e in num_array:
    if e in a:
      a[e] += 1
    else:
      a |= {e: 1}

  commons = [k for k, _ in sorted(a.items(), key=lambda item: item[1])][-3:]
  return commons[0] * commons[1] * commons[2]

def part_two(indata):
  # do stuff again
  num_array = [int(line) for line in indata]
  a = {num_array[0]: 1}
  for e in num_array:
    if e in a:
      a[e] += 1
    else:
      a |= {e: 1}

  commons = [k for k, _ in sorted(a.items(), key=lambda item: item[1])][:3]
  return commons[0] * commons[1] * commons[2]

full_or_not = '--full' not in sys.argv
data = get_data(full_or_not)

# part one or two? part one is default
if '-p2' in sys.argv:
  print('== Running part two ==')
  start = time.time()
  output = part_two(data)
else:
  print('== Running part one (use -p2 for part two) ==')
  start = time.time()
  output = part_one(data)

stop = time.time()

print(f'Runtime was: {stop - start:.4f} seconds\n{output}')

