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
 █             [ Solved date .................... Dec 08, 2026 ]             █
 └┐ ▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄ ┌┘
  └ ──── ─ ──══── ─ ────── ─ ───── ─ ──══── ─ ──── ─ ────── ─ ──══── ─ ──── ┘
'''

from aoc_utils import get_data, colors
import time
import sys

BLUE = colors[4]
RST = colors[-1]

def part_one(indata):
  # do stuff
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
          #print(f'testing square side: {i+1}x{i+1}')
          square = indata[y][x]+indata[y][x+s]+indata[y+s][x]+indata[y+s][x+s]
          if square == '####':
            num_squares += 1
            #print(f'square at: x:{x}, y:{y}')
          s += 1
        #print(f'{BLUE}{indata[y][x]}{RST}', end='')
      #else:
        #print(indata[y][x], end='')
        #continue
  return num_squares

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
