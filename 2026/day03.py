'''
   ╒══════════════════╕ ╓─ ──── ─ ──══── ─ ────── ─ ────── ─ ──══── ─ ──── ─┐ 
 ┌─┤▌  SCRIPT INFO   ▐├─╜ ▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀ └┐
 █ ╘══════════════════╛                                                      █
 █   [ Filename ............................................... day03.py ]   █
 █   [ Type ................................. Advent of Code 2026 puzzle ]   █
 █                                                                           █
 █   Day 3: Foggy Forest                                                     █
 █   https://adventofcode.com/2026/day/3                                     █
 █                                                                           █
 █             [ Written by ........................... telsak ]             █
 █             [ Created date .................... Dec 3, 2026 ]             █
 █             [ Solved date ..................... Dec 8, 2026 ]             █
 └┐ ▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄ ┌┘
  └ ──── ─ ──══── ─ ────── ─ ───── ─ ──══── ─ ──── ─ ────── ─ ──══── ─ ──── ┘
'''

from aoc_utils import get_data
import time
import sys

def part_one(indata):
  size = len(indata)
  # assume any tree found is topleft of square unknown size
  # square is at least 2 x 2 and at most size-1 x size-1
  # for any valid possible nw corner tree, expand search with
  # +1 larger square size until hit edge(s)
  num_squares = 0
  for y, row in enumerate(indata):
    for x, col in enumerate(indata[y]):
      if x < size - 1 and y < size - 1 and indata[y][x] == '#':
        s = 1
        stop = min(size-y, size-x)
        for i in range(s, stop):
          square = indata[y][x]+indata[y][x+s]+indata[y+s][x]+indata[y+s][x+s]
          if square == '####':
            num_squares += 1
          s += 1
  return num_squares

def part_two(indata):
  # can reuse most of p1 solve, just add in a step inside the (s, stop) range
  # to also do a size steps offsets on y,x.
  size = len(indata)
  #print(f'{size}, {len(indata[0])}')
  num_squares = 0
  for y, row in enumerate(indata):
    for x, col in enumerate(indata[y]):
      if x < size - 1 and y < size - 1:
        s = 1
        stop = min(size-y, size-x)
        for i in range(s, stop):
          for c in range(0, s):
            if indata[y][x+c] == '#' and \
              indata[y+c][x+s] == '#' and \
              indata[y+s][x+s-c] == '#' and \
              indata[y+s-c][x] == '#':
                num_squares += 1
                #print((y, x+c), (y+c, x+s), (y+s, x+s-c), (y+s-c, x))
          s += 1
  return num_squares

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
