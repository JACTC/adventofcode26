

with open('day4/input.txt') as f:
    lines = f.readlines()


def check_guess(line: str, guess: str) -> bool:
    guess = guess*8
    guess = guess[:len(line)]

    for i, char in enumerate(line):
        if char == "?":
            continue
        if char != guess[i]:
            return False
    return True


def get_different_letters(line: str) -> list:
    return list({char for char in line if char != "?"})


def change_base(n: int, base: int) -> str:

    # for all 2 < base < 10
    n = abs(n)
    result = ""
    while n:
        n, reminder = divmod(n, base)
        result = str(reminder) + result
    return result


total = 0

for i, line in enumerate(lines):
    if i % 100 == 0:
        print(f"Current: {i}/{len(lines)} = {i/len(lines):<.2f}%")
    line = line.strip()

    diff_letters = get_different_letters(line)

    if len(diff_letters) <= 1:
        total += 1
        continue

    for i in range(1, len(diff_letters)**10):
        guess = ""
        i = change_base(i, len(diff_letters)+1)
        zeroes_on_right = False
        if len(i) < len(diff_letters):
            continue
        for h in range(0, len(i)):

            j = i[h]
            j = int(j)
            if j == 0:
                zeroes_on_right = True
                continue
            guess += diff_letters[j-1]

        if guess == "" or zeroes_on_right:
            continue
        if check_guess(line, guess):
            total += len(guess)
            break
print(total)
