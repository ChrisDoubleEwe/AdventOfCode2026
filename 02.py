filename = '02_in.txt';

parta = 0

path = ''
way = 'roygbv'
pos = 'r'
with open(filename) as f:
  for l in f:
    path = l.strip()


for p in path:
  #print(pos + " -> " + p)
  now_index = way.index(pos)
  next_index = way.index(p)
  #print(now_index)
  #print(next_index)
  if next_index <= now_index:
    next_index += len(way)
  next_index -= now_index
  #print(next_index)
  parta += next_index
  #print("Dist: " + str(parta));
  pos = p

print("PART A: " + str(parta))



partb = 0

#path = 'rybryb';
#path = 'vrvbvg';
#path = 'groovyyoyo';
#path = 'roygbvroygbvroygbv';

opt_path = ''


for i in range(0, path.count("r")):
  opt_path += 'r'
for i in range(0, path.count("v")):
  opt_path += 'v'
for i in range(0, path.count("b")):
  opt_path += 'b'
for i in range(0, path.count("g")):
  opt_path += 'g'
for i in range(0, path.count("y")):
  opt_path += 'y'
for i in range(0, path.count("o")):
  opt_path += 'o'

#print(opt_path)

path = opt_path
pos = 'r'


for p in path:
  #print(pos + " -> " + p)
  now_index = way.index(pos)
  next_index = way.index(p)
  #print(now_index)
  #print(next_index)
  if next_index <= now_index:
    next_index += len(way)
  next_index -= now_index
  #print(next_index)
  partb += next_index
  #print("Dist: " + str(partb));
  pos = p

print("PART B: " + str(partb))
