# 4 Days into AOC :D
# Part 1, input.txt is a local file on my machine
with open("input.txt") as file:
  barcodes = file.read().strip().splitlines() # got rid of all the crap around it
total = 0 #shortest instruction length for each barcode
for barcode in barcodes:
  for size in range(1, len(barcode) + 1): #tests instruction lengths to fill up barcode by going small to big
    stamp = "" #empty letters
    for i in range(size): # picks each instruction slot
      column = barcode[i::size] #gravs every size mark's character at i, since all remainders have the same slot
      letters = column.replace("?", "") # removes ? 
      if len(letters) > 0: # if theres a known color use that as the first instruction
        stamp += letters[0]
      else:
        stamp+="r" #if all ?, picks any valid color "r"
    repeated=(stamp * len(barcode))[: len(barcode)] #repeats the stamp and slices with string rules to make the same length
    match = True # repeated works until there isn't a match
    for i in range(len(barcode)): #just a fail check loop
      if barcode[i] != "?" and barcode[i] != repeated[i]:
        match = False
        break
    if match: #runs only if every one matched
      total += size
      break

print("Total:", total) # sum of all barcodes

# part 2 
with open("input.txt") as file:
  barcodes = file.read().strip().splitlines()

giant_barcode = ""
for barcode in barcodes:
  giant_barcode+=barcode

for size in range(1, len(giant_barcode)+1):
  doesTSWork = True
  for i in range(size):
      column = giant_barcode[i::size]
      letters = column.replace("?", "")

      if len(letters)>0:
        firstLetter=letters[0]
        if letters!=firstLetter * len(letters):
          doesTSWork = False
          break

  if doesTSWork:
    print("Part 2: ", size)
    break
  



  
