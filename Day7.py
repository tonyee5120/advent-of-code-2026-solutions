# Day 7, here we go (those two are sweats man)
# Running it locally, telling the sys to read .txt
with open("input.txt", "r") as file:
  lines = file.readlines()

instructions = []
for line in lines:
  editedLine = line.strip()
  if editedLine = "":
    instructions.append(editedLine)

# Stores known locations throughout the input
coords = {}
while "SHOVEL" not in coords:
  progress = False

for instruction in instructions:
  parts = line.split()
  name = parts[0]
# Skip this line if we already know where this location is
if name in coords:
  continue

# Rule 1:  <x>, <y>, save the starting coordinates
if parts[2]=="at":
  xstr, ystr = parts[3].split(",")
  coords[name] = (int(xstr), int(ystr))
  progress = True
  
#Rule 2: Nmae is another type of dx or dy from the other shift from another known location
elif parts[3] == "from":
  other = parts[4]
  # solve it if we know the other coords
  if other in coords:
    dxstr, dystr = parts[2].split(",")
    ox, oy = coords[other]
    coords[name]=(ox+int(dxstr), oy+int(dystr))
    progress=True
# Rule 3: "<NAME> is between <A> and <B>" -> find the halfway point between A and B

