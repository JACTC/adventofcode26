with open('day5/input.txt') as f:
    lines = [f.readlines()]

new_num=[]
i=0
final=0

for button, num in enumerate(lines, 1):
    while i<len(button):
        match button(i):
            case "-": rep(button(0), button(len-1))
            case "o": octal()
            case "b": bksp()
            case "*": mul()
            case "/": div()

def rep(num, numrep):
    final = final.replace(button(0),button(len-1))
def bksp():

def div():

def mul():

def octal():

