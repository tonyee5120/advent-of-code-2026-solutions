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
