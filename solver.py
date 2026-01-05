#!/usr/bin/env python3

# pylint: disable=line-too-long,missing-class-docstring,missing-module-docstring,missing-function-docstring


import anytree
import bitarray


pieces = [
  # piece 0
  [
    "1111",

    # these are 12 bits wide to match the board width
    "100000000000" +
    "100000000000" +
    "100000000000" +
    "1",
  ],
  # piece 1
  [
    "110000000000" +
    "11",
  ],
  # piece 2
  [
    "110000000000" +
    "100000000000" +
    "1",

    "100000000000" +
    "111",

    "010000000000" +
    "010000000000" +
    "11",

    "111000000000" +
    "001",

    "100000000000" +
    "100000000000" +
    "11",

    "001000000000" +
    "111",

    "110000000000" +
    "010000000000" +
    "01",

    "111000000000" +
    "1",
  ],
  # piece 3
  [
    "100000000000" +
    "110000000000" +
    "1",

    "010000000000" +
    "111",

    "010000000000" +
    "110000000000" +
    "01",

    "111000000000" +
    "01",
  ],
  # piece 4
  [
    "100000000000" +
    "110000000000" +
    "01",

    "011000000000" +
    "11",

    "010000000000" +
    "110000000000" +
    "1",

    "110000000000" +
    "011",
  ],
  # piece 5
  [
    "111",

    "100000000000" +
    "100000000000" +
    "1",
  ],
  # piece 6
  [
    "100000000000" +
    "11",

    "010000000000" +
    "11",

    "110000000000" +
    "01",

    "110000000000" +
    "1",
  ],
  # piece 7
  [
    "11",

    "100000000000" +
    "1",
  ],
  # piece 8
  [
    "1",
  ],
]

assert len(pieces) == 9, "There must be exactly 9 pieces."
for orientation in pieces[0]:
    assert orientation.count('1') == 4, "Piece 0 must have 4 cells."
for orientation in pieces[1]:
    assert orientation.count('1') == 4, "Piece 1 must have 4 cells."
for orientation in pieces[2]:
    assert orientation.count('1') == 4, "Piece 2 must have 4 cells."
for orientation in pieces[3]:
    assert orientation.count('1') == 4, "Piece 3 must have 4 cells."
for orientation in pieces[4]:
    assert orientation.count('1') == 4, "Piece 4 must have 4 cells."
for orientation in pieces[5]:
    assert orientation.count('1') == 3, "Piece 5 must have 3 cells."
for orientation in pieces[6]:
    assert orientation.count('1') == 3, "Piece 6 must have 3 cells."
for orientation in pieces[7]:
    assert orientation.count('1') == 2, "Piece 7 must have 2 cells."
for orientation in pieces[8]:
    assert orientation.count('1') == 1, "Piece 8 must have 1 cell."

num_solutions = 0


def print_board(state, circles):
    for y in range(3, 9):  # playable area starts at row 3 and ends at row 8
        print(' ', end='')
        for x in range(3, 9):  # playable area starts at col 3 and ends at col 8
            index = y * 12 + x
            cell = state[index]
            print('O' if (y - 3, x - 3) in circles else
                  '█' if cell == 1 else
                  '.', end='')
        print()


# empty board
class GeniusSquareBase(object):
    # board has 12x12 cells, with 3-cell border around 6x6 playable area.
    # border size of 3 was chosen since the largest piece is 4 cells wide.
    state = bitarray.bitarray("111111111111" +
                              "111111111111" +
                              "111111111111" +
                              "111000000111" +
                              "111000000111" +
                              "111000000111" +
                              "111000000111" +
                              "111000000111" +
                              "111000000111" +
                              "111111111111" +
                              "111111111111" +
                              "111111111111")

    def is_goal_state(self):
        return self.state.count(0) == 0


# generic state node
class GeniusSquareState(GeniusSquareBase, anytree.NodeMixin):
    def __init__(self, circles=None, state=None, parent=None):
        super(GeniusSquareBase, self).__init__()
        if state:
            self.state = state
        elif circles:
            assert len(set(circles)) == 7, "There must be exactly 7 unique dice values."
            self.circles = []
            for circle in circles:
                row = ord(circle[0]) - ord('A')  # 0-based
                col = int(circle[1]) - 1  # 0-based
                index = (row + 3) * 12 + (col + 3)  # adding offset for the 3-cell border
                self.state[index] = 1
                self.circles.append((row, col))

            print("Initial board:")
            print_board(self.state, self.circles)

        if parent:
            self.parent = parent
            self.circles = parent.circles

        if self.is_goal_state():
            global num_solutions

            num_solutions += 1
            print(f"\nSolution #{num_solutions}:")

            # unravel and print the solution path
            iterator = self
            while iterator and iterator.parent:
                delta = iterator.state ^ iterator.parent.state
                print_board(delta, self.circles)
                print("—" * 8)
                iterator = iterator.parent
        else:
            piece_to_place = self.depth
            #print(f"Attempting to place piece {piece_to_place}...")
            for orientation in pieces[piece_to_place]:
                for y in range(3, 9):  # playable area starts at row 3 and ends at row 8
                    for x in range(3, 9):  # playable area starts at col 3 and ends at col 8
                        proposed_piece = bitarray.bitarray("0" * (y * 12 + x) + orientation + "0" * (144 - (y * 12 + x) - len(orientation)))

                        if (self.state & proposed_piece).count(1) == 0:
                            #print(f"Placing piece {piece_to_place} ({orientation}) at {chr(y - 3 + ord('A'))}{x - 2}")
                            GeniusSquareState(state=(self.state | proposed_piece), parent=self)


# test vector:  A4,A5,A6,C2,C3,F3,F5
GeniusSquareState(circles=list(input("Enter the 7 dice values, separated by commas: ").strip().upper().split(",")))
