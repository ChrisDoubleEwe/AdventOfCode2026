import copy
filename = '07_in.txt';

locs = {}
all = []
done = []
with open(filename) as f:
  for l in f:
    line = l.strip()
    loc = line.split()[0]
    if loc not in all:
      all.append(loc)
    if "from" in line:
      a = line.split()[4]
      if a not in all:
        all.append(a)
    if "between" in line:
      a = line.split()[3]
      b = line.split()[5]
      if a not in all:
        all.append(a)
      if b not in all:
        all.append(b)





count = 0
last_count = -1

while count != last_count:

  last_count = count
  with open(filename) as f:
    for l in f:
      line = l.strip()
      if "is at" in line:
        loc = line.split()[0]
        if loc not in done:
          x = line.split()[3].split(',')[0]
          y = line.split()[3].split(',')[1]
          pair = []
          pair.append(int(x))
          pair.append(int(y))
          locs[loc] = pair
          done.append(loc)


  with open(filename) as f:
    for l in f:
      line = l.strip()
      if "from" in line:
        loc = line.split()[0]
        f = line.split()[4]
        if loc not in done:
          if f in done:
            x = locs[f][0] + int(line.split()[2].split(',')[0])
            y = locs[f][1] + int(line.split()[2].split(',')[1])
            pair = []
            pair.append(x)
            pair.append(y)
            locs[loc] = pair
            done.append(loc)

  with open(filename) as f:
    for l in f:
      line = l.strip()
      if "from" in line:
        loc = line.split()[0]
        f = line.split()[4]
        if f not in done:
          if loc in done:
            x = locs[loc][0] - int(line.split()[2].split(',')[0])
            y = locs[loc][1] - int(line.split()[2].split(',')[1])
            pair = []
            pair.append(x)
            pair.append(y)
            locs[f] = pair
            done.append(f)



  with open(filename) as f:
    for l in f:
      line = l.strip()
      if "between" in line:
        loc = line.split()[0]
        a = line.split()[3]
        b = line.split()[5]
        if b not in done:
          if (a in done) and (loc in done):
            x = (locs[loc][0] + (locs[loc][0] - locs[a][0]))
            y = (locs[loc][1] + (locs[loc][1] - locs[a][1]))
            pair = []
            pair.append(x)
            pair.append(y)
            locs[b] = pair
            done.append(b)

  with open(filename) as f:
    for l in f:
      line = l.strip()
      if "between" in line:
        loc = line.split()[0]
        a = line.split()[3]
        b = line.split()[5]
        if a not in done:
          if (b in done) and (loc in done):
            x = (locs[loc][0] - (locs[b][0] - locs[loc][0]))
            y = (locs[loc][1] - (locs[b][1] - locs[loc][1]))
            pair = []
            pair.append(x)
            pair.append(y)
            locs[a] = pair
            done.append(a)


  with open(filename) as f:
    for l in f:
      line = l.strip()
      if "between" in line:
        loc = line.split()[0]
        a = line.split()[3]
        b = line.split()[5]
        if loc not in done:
          if (a in done) and (b in done):
            x = (locs[a][0] + locs[b][0]) / 2
            y = (locs[a][1] + locs[b][1]) / 2
            pair = []
            pair.append(x)
            pair.append(y)
            locs[loc] = pair
            done.append(loc)
  
  froms = []
  with open(filename) as f:
    for l in f:
      line = l.strip()
      if "from" in line:
        froms.append(line)

  for f1 in froms:
    for f2 in froms:
      if f1.split(" ",1)[1] == f2.split(" ",1)[1]:
        f1_id = f1.split(" ",1)[0]
        f2_id = f2.split(" ",1)[0]
        if f1_id in locs and f2_id not in locs:
          locs[f2_id] = locs[f1_id]
          done.append(f2_id)
        if f1_id not in locs and f2_id in locs:
          locs[f1_id] = locs[f2_id]
          done.append(f1_id)
      if f1.rsplit(" ",1)[0] == f2.rsplit(" ",1)[0]:
        f1_id = f1.rsplit(" ",1)[1]
        f2_id = f2.rsplit(" ",1)[1]
        if f1_id in locs and f2_id not in locs:
          locs[f2_id] = locs[f1_id]
          done.append(f2_id)
        if f1_id not in locs and f2_id in locs:
          locs[f1_id] = locs[f2_id]
          done.append(f1_id) 




  betweens = [] 
  with open(filename) as f:
    for l in f: 
      line = l.strip()
      if "between" in line:
        loc = line.split()[0]
        a = line.split()[3]
        b = line.split()[5]
        trip = []
        trip.append(loc)
        trip.append(a)
        trip.append(b)
        betweens.append(trip)
      
  for a in betweens: 
    for b in betweens:
      if a[0] == b[0] and a[1] == b[1] and a[2] != b[2]:
        if a[2] in locs and b[2] not in locs:
          print("Got a match")
          print(a)
          print(b)
          locs[b[2]]=locs[a[2]]
          done.append(b[2])
        if b[2] in locs and a[2] not in locs:
          print("Got a match")
          print(a)
          print(b)
          locs[a[2]]=locs[b[2]]
          done.append(a[2])
      if a[0] == b[0] and a[1] != b[1] and a[2] == b[2]:
        if a[1] in locs and b[1] not in locs:
          locs[b[1]]=locs[a[1]]
          print("Got a match")
          print(a)
          print(b)
          done.append(b[1])
        if b[1] in locs and a[1] not in locs:
          locs[a[1]]=locs[b[1]]
          print("Got a match")
          print(a)
          print(b)
          done.append(a[1])
      if a[0] != b[0] and a[1] == b[1] and a[2] == b[2]:
        if a[0] in locs and b[0] not in locs:
          locs[b[0]]=locs[a[0]]
          print("Got a match")
          print(a)
          print(b)
          done.append(b[0])
        if b[0] in locs and a[0] not in locs:
          locs[a[0]]=locs[b[0]]
          print("Got a match")
          print(a)
          print(b)
          done.append(a[0])

  for a in betweens:
    for b in betweens:
      if a[0] == b[0] and a[1] == b[2] and a[2] != b[1]:
        if a[2] in locs and b[1] not in locs:
          print("Got a match")
          print(a)
          print(b)
          locs[b[1]]=locs[a[2]]
          done.append(b[1])
        if b[1] in locs and a[2] not in locs:
          print("Got a match")
          print(a)
          print(b)
          locs[a[2]]=locs[b[1]]
          done.append(a[2])
      if a[0] == b[0] and a[1] != b[2] and a[2] == b[1]:
        if a[1] in locs and b[2] not in locs:
          locs[b[2]]=locs[a[1]]
          print("Got a match")
          print(a)
          print(b)
          done.append(b[2])
        if b[2] in locs and a[1] not in locs:
          locs[a[1]]=locs[b[2]]
          print("Got a match")
          print(a)
          print(b)
          done.append(a[1])
      if a[0] != b[0] and a[1] == b[2] and a[2] == b[1]:
        if a[0] in locs and b[0] not in locs:
          locs[b[0]]=locs[a[0]]
          print("Got a match")
          print(a)
          print(b)
          done.append(b[0])
        if b[0] in locs and a[0] not in locs:
          locs[a[0]]=locs[b[0]]
          print("Got a match")
          print(a)
          print(b)
          done.append(a[0])



  count = len(done)


print("PART A: " + str(locs['SHOVEL'][0]) + "," + str(locs['SHOVEL'][1]))

for a in all:
  if a in locs:
    print(str(a) + " : " + str(locs[a]))
  else:
    print(str(a) + " : UNKNOWN")


