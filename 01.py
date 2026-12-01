filename = '01_in.txt';

ids = {}

with open(filename) as f:
  for l in f:
    line = l.strip()
    id = int(line)
    if id in ids:
      ids[id] += 1
    else:
      ids[id] = 1
  


partb = 1
partb_count = 0

while (len(ids) > 3):
  min = 9999
  min_id = 9999
  for index, item in ids.items():
      if item < min:
        min = item
        min_id = index

  if (len(ids) > 3):
    ids.pop(min_id)
  if partb_count < 3:
    partb = partb * min_id
    partb_count += 1



parta = 1
for index, item in ids.items():
  parta = parta * index

print("PART A: " + str(parta))
print("PART B: " + str(partb))

