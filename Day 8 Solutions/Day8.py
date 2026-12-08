# Day 8, 2/3 of the way through yo
# Part 1: done at 6:15 AM
  seed = "rhkgtncq"
  password_start = 1320
  password_length = 16

currentOne = seed
neededLen=password_start+password_length-1
step=1
while len(currentOne)<needed_length:
  firstIndex=step-1
  lastIndex=firstIndex+step
  chunk=currentOne[firstIndex:lastIndex]
  current+=chunk[::-1]
  step+=1

passwordFirstIndex = password_start-1
passwordLastIndex = passwordFirstIndex+password_length
passw=currentOne[passwordFirstIndex:passwordLastIndex]
print("Pass: " + passw)


