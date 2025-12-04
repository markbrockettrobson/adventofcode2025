import sys
sys.path.append('/workspaces/adventofcode2025/Day 1')
from main_day_1 import input_row, move


def test_input_row_right():
    row = input_row("R25")
    assert row.direction == True
    assert row.magnitude == 25


def test_input_row_left():
    row = input_row("L10")
    assert row.direction == False
    assert row.magnitude == 10


def test_move_right_no_zero():
    dial_position, zeros = move(30, input_row("R20"))
    assert dial_position == 50
    assert zeros == 0


def test_move_right_crosses_zero():
    dial_position, zeros = move(90, input_row("R20"))
    assert dial_position == 10
    assert zeros == 1


def test_move_left_no_zero():
    dial_position, zeros = move(50, input_row("L20"))
    assert dial_position == 30
    assert zeros == 0


def test_move_left_crosses_zero():
    dial_position, zeros = move(10, input_row("L20"))
    assert dial_position == 90
    assert zeros == 1


def test_move_multiple_cycles():
    dial_position, zeros = move(50, input_row("R250"))
    assert dial_position == 0
    assert zeros == 3


def test_move_from_zero():
    dial_position, zeros = move(0, input_row("R50"))
    assert dial_position == 50
    assert zeros == 0

def test_wrap_around_left():
    dial_position, zeros = move(5, input_row("L10"))
    assert dial_position == 95
    assert zeros == 1

def test_wrap_around_right():
    dial_position, zeros = move(95, input_row("R10"))
    assert dial_position == 5
    assert zeros == 1

def test_no_movement():
    dial_position, zeros = move(0, input_row("R0"))
    assert dial_position == 0
    assert zeros == 0

def test_no_movement_2():
    dial_position, zeros = move(0, input_row("L0"))
    assert dial_position == 0
    assert zeros == 0

def test_large_movement_left_2():
    dial_position, zeros = move(80, input_row("L350"))
    assert dial_position == 30
    assert zeros == 3