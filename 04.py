filename = '04_in.txt';

parta = 0
barcodes = []

with open(filename) as f:
  for l in f:
    barcodes.append(l.strip())

for b in barcodes:
  done = 0
  for i in range(1, len(b)):
    success = 1
    for x in range(0,i):
      p = x
      chars = []
      while p < len(b):
        if b[p] != "?":
          chars.append(b[p])
        p += i
      unique_chars = sorted(set(chars))
      if len(unique_chars) > 1:
        success = 0
    if success == 1:
      parta += i
      done = 1
      break
  if done == 0:
    parta += len(b)
        
partb = 0
barcodes = []
s = ''
with open(filename) as f:
  for l in f:
    for c in l.strip():
      s += c

barcodes.append(s)

for b in barcodes:
  done = 0
  for i in range(1, len(b)):
    print("Trying length " + str(i))
    success = 1
    for x in range(0,i):
      p = x
      chars = []
      while p < len(b):
        if b[p] != "?":
          chars.append(b[p])
        p += i
      unique_chars = sorted(set(chars))
      if len(unique_chars) > 1:
        success = 0
    if success == 1:
      partb += i
      done = 1
      break
  if done == 0:
    partb += len(b)

print("PART A: " + str(parta))
print("PART B: " + str(partb))

