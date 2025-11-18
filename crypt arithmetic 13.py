# Simple cryptarithmetic solver for SEND + MORE = MONEY

import itertools

letters = 'SENDMORY'  # unique letters in puzzle
digits = '0123456789'

for perm in itertools.permutations(digits, len(letters)):
    mapping = dict(zip(letters, perm))

    # Leading letters cannot be zero
    if mapping['S'] == '0' or mapping['M'] == '0':
        continue

    # Convert words to numbers
    SEND = int(mapping['S'] + mapping['E'] + mapping['N'] + mapping['D'])
    MORE = int(mapping['M'] + mapping['O'] + mapping['R'] + mapping['E'])
    MONEY = int(mapping['M'] + mapping['O'] + mapping['N'] + mapping['E'] + mapping['Y'])

    # Check equation
    if SEND + MORE == MONEY:
        print("Solution found!")
        print("SEND =", SEND)
        print("MORE =", MORE)
        print("MONEY =", MONEY)
        print("Mapping:", mapping)
        break
