'''
   ╒══════════════════╕ ╓─ ──── ─ ──══── ─ ────── ─ ────── ─ ──══── ─ ──── ─┐ 
 ┌─┤▌  SCRIPT INFO   ▐├─╜ ▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀ └┐
 █ ╘══════════════════╛                                                      █
 █   [ Filename ............................................... dayDD.py ]   █
 █   [ Type ................................. Advent of Code YYYY puzzle ]   █
 █                                                                           █
 █   Day DD: Puzzle title                                                    █
 █   https://adventofcode.com/YYYY/day/DD                                    █
 █                                                                           █
 █             [ Written by ........................... telsak ]             █
 █             [ Created date ................... Dec DD, YYYY ]             █
 █             [ Solved date .................... Dec ##, YYYY ]             █
 └┐ ▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄ ┌┘
  └ ──── ─ ──══── ─ ────── ─ ───── ─ ──══── ─ ──── ─ ────── ─ ──══── ─ ──── ┘
'''

from aoc_utils import get_data
import time
import sys

def part_one(indata):
  # do stuff
  return

def part_two(indata):
  # do stuff again
  return

full_or_not = '--full' not in sys.argv
data = get_data(full_or_not)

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
