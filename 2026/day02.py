'''
   ╒══════════════════╕ ╓─ ──── ─ ──══── ─ ────── ─ ────── ─ ──══── ─ ──── ─┐ 
 ┌─┤▌  SCRIPT INFO   ▐├─╜ ▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀ └┐
 █ ╘══════════════════╛                                                      █
 █   [ Filename ............................................... day02.py ]   █
 █   [ Type ................................. Advent of Code 2026 puzzle ]   █
 █                                                                           █
 █   Day 2: Fulminating Farmland                                             █
 █   https://adventofcode.com/2026/day/2                                     █
 █                                                                           █
 █             [ Written by ........................... telsak ]             █
 █             [ Created date .................... Dec 2, 2026 ]             █
 █             [ Solved date .................... Dec 0#, 2026 ]             █
 └┐ ▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄ ┌┘
  └ ──── ─ ──══── ─ ────── ─ ───── ─ ──══── ─ ──── ─ ────── ─ ──══── ─ ──── ┘
'''

from aoc_utils import get_data
import time
import sys

def part_one(indata):
  # do stuff
  pattern = 'roygbv'
  steps = 0

  for c in indata:
    if c == pattern[steps % 6]:
      steps += 6
      continue
    while c != pattern[steps % 6]:
      steps += 1

  return steps

def part_two(indata):
  # do stuff again
  pattern = 'roygbv'

  moves = {'r': 0, 'o': 0, 'y': 0, 'g': 0, 'b': 0, 'v': 0}
  for c in indata:
    moves[c] += 1
  longest = ''
  for i in range(6, 0, -1):
    while moves[pattern[i % 6]] > 0:
      longest += pattern[i % 6]
      moves[pattern[i % 6]] -= 1

  return part_one(longest)

full_or_not = '--full' not in sys.argv
data = get_data(full_or_not)[0]

# part one or two? part one is default
if '-p2' in sys.argv:
  print('== Running part two ==')
  start = time.perf_counter()
  output = part_two(data)
else:
  print('== Running part one (use -p2 for part two) ==')
  start = time.perf_counter()
  output = part_one(data)

stop = time.perf_counter()

print(f'{output}\n')
print(f'Runtime was: {stop - start:.4f} seconds')
print(f'Runtime was: {(stop - start) * 1000:.3f} ms')
print(f'Runtime was: {(stop - start) * 1e6:.0f} µs')

