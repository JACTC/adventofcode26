with open('day5/input.txt') as f:
    lines = f.read().split()


def make_button(line):
    line = line.strip("[]")

    if "->" in line:
        a, b = line.split("->")
        return lambda final: int(str(final).replace(a, b) or 0)

    st, rest = line[0], line[1:]

    match st:
        case "o":
            return lambda final: int(oct(final)[2:])
        case "b":
            return lambda final: int(str(final)[:-1] or 0)
        case "*":
            return lambda final: final * int(rest)
        case "/":
            return lambda final: final // int(rest)
        case _:
            if line.isdigit():
                return lambda final: int(str(final) + line)


buttons = [make_button(l) for l in lines]
start = 0
reach = {start}
new_num = {start}


new = set()
while new_num:                      
    new = set()                     
    for n in new_num:
        for press in buttons:
            m = press(n)
            if m not in reach:
                if len(str(abs(m))) <= 4:
                    new.add(m)
    reach |= new
    new_num = new

print(sum(reach))