import z3

with open("input.txt", "r") as file:
  raw_lines = file.readlines()
lines = []
for raw_line in raw_lines:
  cleaned = raw_line.strip()
  if cleaned != "":
    lines.append(cleaned)

# Keep one pair of Z3 variables (x, y) in every single location name because idk what else to do man
points = {}

def get_vars(name):
  if name not in points:
    x_var = z3.Real(name + "_x")
    y_var = z3.Real(name + "_y")
    points[name] = (x_var, y_var)
  return points[name]
  
solver = z3.Solver()
# Convert each instruction line into Z3 equations
for line in lines:
  parts = line.split()
  target_name = parts[0]

  if len(parts) > 3 and parts[2] == "at":
    coords_split = parts[3].split(",")
    x_num = int(coords_split[0])
    y_num = int(coords_split[1])

    tx, ty = get_vars(target_name)
    solver.add(tx == x_num)
    solver.add(ty == y_num)

  elif len(parts) > 4 and parts[3] == "from":
    other_name = parts[4]
    delta_split = parts[2].split(",")
    dx = int(delta_split[0])
    dy = int(delta_split[1])

    tx, ty = get_vars(target_name)
    ox, oy = get_vars(other_name)
    solver.add(tx == ox + dx)
    solver.add(ty == oy + dy)

  elif len(parts) > 5 and parts[2] == "between":
    a_name = parts[3]
    b_name = parts[5]

    tx, ty = get_vars(target_name)
    ax, ay = get_vars(a_name)
    bx, by = get_vars(b_name)
    solver.add(tx == (ax + bx) / 2)
    solver.add(ty == (ay + by) / 2)

def print_location(name):
  if name in points:
    x_var, y_var = points[name]
    x_val = model.eval(x_var, model_completion=True)
    y_val = model.eval(y_var, model_completion=True)
    print(name + " = (" + str(x_val) + "," + str(y_val) + ")")
  else:
    print(name + " was not found in input.txt")

if solver.check() == z3.sat:
  model = solver.model()
  print_location("SHOVEL")
  print_location("X")
else:
  print("Solver could not satisfy the equations.")
