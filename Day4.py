# 4 Days into AOC :D
# Part 1, input.txt is a local file on my machine
with open("input.txt") as file:
  barcodes = file.read().strip().splitlines()
total = 0
for barcode in barcodes:
  for size in range(1, len(barcode) + 1):
    stamp = ""
    for i in range(size):
      column = barcode[i::size]
      letters = column.replace("?", "")
      if len(letters) > 0:
        stamp += letters[0]
      else:
        stamp+="r"
    repeated=(stamp * len(barcode))[: len(barcode)]
    match = True
    for i in range(len(barcode)):
      if barcode[i] != "?" and barcode[i] != repeated[i]:
        match = False
        break
    if match:
      total += size
      break

print("Total:", total)


  
