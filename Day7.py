# Day 7, here we go (those two are sweats man)
# Running it locally, telling the sys to read .txt
with open("input.txt", "r") as file:
  lines = file.readlines()

instructions = []
for line in lines:
  editedLine = line.strip()
  if editedLine != "":
    instructions.append(editedLine)

# Stores known locations throughout the input
coords = {}
while "SHOVEL" not in coords:
  progress = False

  for instruction in instructions:
    parts = instruction.split()
    name = parts[0]

    # Skip this line if we already know where this location is
    if name in coords:
      continue

    # Rule 1: <x>,<y>, save the starting coordinates
    if parts[2] == "at":
      xstr, ystr = parts[3].split(",")
      coords[name] = (int(xstr), int(ystr))
      progress = True

    # Rule 2: Name is dx,dy from another known location
    elif parts[3] == "from":
      other = parts[4]
      # solve it if we know the other coords
      if other in coords:
        dxstr, dystr = parts[2].split(",")
        ox, oy = coords[other]
        coords[name] = (ox + int(dxstr), oy + int(dystr))
        progress = True

    # Rule 3: "<NAME> is between <A> and <B>" -> find the halfway point between A and B
    elif parts[2] == "between":
      a = parts[3]
      b = parts[5]
      # Only solve if we already know both a and b
      if a in coords and b in coords:
        ax, ay = coords[a]
        bx, by = coords[b]
        # //2 gives a clean whole number for the midpoint
        middleOFX = (ax + bx) // 2
        middleOFY = (ay + by) // 2
        coords[name] = (middleOFX, middleOFY)
        progress = True

  # Stops it if we can't figure ts out icl bc day 7 be buggin
  if not progress:
    print("Screw ts 67")
    break

# Print the final answer once we find out what shovel is
if "SHOVEL" in coords:
  shovelXplace, shovelYplace = coords["SHOVEL"]
  print("Shovel x and y: " + str(shovelXplace) + ", " + str(shovelYplace))


# Day 7, Part 2
with open("input.txt", "r") as file:
  lines = file.readlines()

instructions = []
for line in lines:
  editedLine = line.strip()
  if editedLine != "":
    instructions.append(editedLine)

# Stores known locations throughout the input
coords = {}
while "X" not in coords:
  progress = False

  for instruction in instructions:
    parts = instruction.split()
    name = parts[0]

    # Skip this line if we already know where this location is
    if name in coords:
      continue

    # Rule 1: <x>,<y>, save the starting coordinates
    if parts[2] == "at":
      xstr, ystr = parts[3].split(",")
      coords[name] = (int(xstr), int(ystr))
      progress = True

    # Rule 2: Name is dx,dy from another known location
    elif parts[3] == "from":
      other = parts[4]
      if other in coords:
        dxstr, dystr = parts[2].split(",")
        ox, oy = coords[other]
        coords[name] = (ox + int(dxstr), oy + int(dystr))
        progress = True

    # Rule 3: "<NAME> is between <A> and <B>" -> find the halfway point between A and B
    elif parts[2] == "between":
      a = parts[3]
      b = parts[5]
      if a in coords and b in coords:
        ax, ay = coords[a]
        bx, by = coords[b]
        middleOFX = (ax + bx) // 2
        middleOFY = (ay + by) // 2
        coords[name] = (middleOFX, middleOFY)
        progress = True

  if not progress:
    print("Screw ts 67")
    break

# Print the final answer once we find out where X is
if "X" in coords:
  xPlace, yPlace = coords["X"]
  print("X x and y: " + str(xPlace) + "," + str(yPlace))
