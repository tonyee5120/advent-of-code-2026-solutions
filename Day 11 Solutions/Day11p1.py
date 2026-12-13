
def solve(program, initial=2026):
    acc = initial

    for line in program.strip().splitlines():
        line = line.strip()
        if not line:
            continue

        # Evaluate optional condition
        if " if " in line:
            instruction, condition = line.split(" if ")
            operator, value = condition.replace("acc ", "").split()
            value = int(value)

            if operator == "<" and not acc < value:
                continue
            if operator == ">" and not acc > value:
                continue
        else:
            instruction = line

        # Execute 
        if instruction.startswith("acc = acc + "):
            value = int(instruction.split("+")[1].strip())
            acc += value
        else:
            value = int(instruction.split("=")[1].split("-")[0].strip())
            acc = value - acc

    return acc


if __name__ == "__main__":
    with open("input.txt", "r") as f:
        program = f.read()

    answer = solve(program)
    print("Location ID:", answer)
