import math
seed = "rhkgtncq"
password_start = 1320 + 100000000000000
password_length = 16

def fetch_CHAR(index, seedString):
  seedLength = len(seedString)
  while index>=seedLength:
    added = idx - seed_len
      step = int((1 + math.isqrt(1+8 *added)) // 2)
      len_before = seed_len + (step - 1) *step // 2
      newPos = index-len_before
      index=(step-1)+(step-1-newPos)
    return seedString[index]

# Example testing
testPass = ""
for i in range(100000000000060-1, 100000000000060-1+8):
  testPass+=fetch_CHAR(i, "abcde")
print("Example ans: " + testPass)

password=""
startIndex=password_start-1
for i in range(startIndex, startIndex+password_length):
  password+=fetch_CHAR(i, seed)
print("My ans: " + password)
  





