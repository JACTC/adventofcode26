import sys
sys.setrecursionlimit(10000)

with open('day4/input.txt') as f:
    lines = "".join(line.strip('\n') for line in f)


def check_guess(line: str, guess: str) -> bool:
    for i, char in enumerate(line):
        if char == "?":
            continue
        if char != guess[i % len(guess)]:
            return False
    return True


def get_different_letters(line: str) -> list:
    return sorted({char for char in line if char != "?"})


def change_base(n: int, base: int) -> str:
    n = abs(n)
    result = ""
    while n:
        n, reminder = divmod(n, base)
        result = str(reminder) + result
    return result


def find_pattern(line: str, diff_letters: list, length: int, current: str = "") -> str | None:
    if len(current) == length:
        return current if check_guess(line, current) else None

    pos = len(current)
    fixed = {line[j] for j in range(pos, len(line), length) if line[j] != "?"}
    if len(fixed) > 1:
        return None
    poss = list(fixed) if len(fixed) == 1 else diff_letters
    for ch in poss:
        found = find_pattern(line, diff_letters, length, current + ch)
        if found is not None:
            return found
    return None


total = 0

diff_letters = get_different_letters(lines)

if len(diff_letters) <= 1:
    total += 1 if lines else 0
else:
    for length in range(1, len(lines) + 1):
        guess = find_pattern(lines, diff_letters, length)
        if guess is not None:
            total += len(guess)
            break

print(total)