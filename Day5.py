# Part 1 of Day 5, ts lowk getting kinda hard
BUTTONS = ["[*7]", "[*5]", "[bksp]", "[1->9]", "[0->2]", "[9]", "[7]", "[oct]", "[/2]"]


def press_button(value, button):
    inner = button[1:-1]

    if inner == "oct":
        return int(oct(value)[2:])
    if inner == "bksp":
        return value // 10
    if "->" in inner:
        parts = inner.split("->")
        old = parts[0]
        new = parts[1]
        return int(str(value).replace(old, new))
    if inner.startswith("*"):
        f = int(inner[1:])
        return value * f
    if inner.startswith("/"):
        d = int(inner[1:])
        return value // d
    if value == 0:
        return int(inner)
    return int(str(value) + inner)


def weirdNumbers():
    reachable = {0}
    front = {0}

    for i in range(3):
        nextfront = set()
        for val in front:
            for button in BUTTONS:
                result = press_button(val, button)
                nextfront.add(result)
                reachable.add(result)
        front = nextfront

    print("Total reachable numbers:", len(reachable))
    print("Sum:", sum(reachable))


weirdNumbers()
