filename = '03_in.txt';

parta = 0
map = []
with open(filename) as f:
  for l in f:
    row = []
    for c in l.strip():
      if c == '#':
        row.append(1)
      else:
        row.append(0)
    map.append(row)

for m in map:
  print(m)    

squares = 0
width = len(map[0])
height = len(map)
size = 0
if width > height:
  size = width
else:
  size = height

for x in range(0, width):
  for y in range(0, height):
    if map[y][x] == 1:
      for s in range(1, size):
        if x + s >= width:
          break
        if y + s >= height:
          break
        if map[y+s][x] + map[y][x+s] + map[y+s][x+s] == 3:
          squares += 1


parta = squares
print("PART A: " + str(parta))
partb = 0

squares = 0
width = len(map[0])
height = len(map)
size = 0
if width > height:
  size = width
else:
  size = height
print("===============")
seen = []
for x in range(0, width):
  for y in range(0, height):
    if map[y][x] == 1:
      #print("Found # at x=" + str(x) + ", y=" + str(y))
      for rot in range(0, size):
        if y + rot >= height:
          break
        for s in range(1, size):
          key = '-'+str(x)+'-'+str(y)+'-'+str(s)+'-'
          if key in seen:
            continue
          if x + (s-rot) >= width:
            continue
          if x + (s-rot) <0:
            continue

          if y + s >= height:
            continue
          if x+s-(2*rot) >= width:
            continue
          if x+s-(2*rot) <0:
            continue
          if x+s-rot <0:
            continue
          if x+s-rot >= width:
            continue
          if x-rot < 0:
            continue
          if y+s-rot >=height:
            continue
          if y+s-rot <0:
            continue





          # Top right, clockwise
          #print("Looking at x=" + str(x+s-rot) + ", y=" + str(y+rot))
          if map[y+rot][x+s-rot] == 1:
            # Bottom right, clockwise
            if map[y+s][x+s-(2*rot)] == 1:
              # Bottom left, clockwise
              if map[y+s-rot][x-rot] == 1:
                new_key = []

                pair = []
                pair.append(y+rot)
                pair.append(x+s-rot)
                new_key.append(pair)

                pair = []
                pair.append(y)
                pair.append(x)
                new_key.append(pair)

                pair = []
                pair.append(y+s)
                pair.append(x+s-(2*rot))
                new_key.append(pair)

                pair = []
                pair.append(y+s-rot)
                pair.append(x-rot)
                new_key.append(pair)
                new_key.sort()
                if new_key in seen:
                  continue
                else:
                  seen.append(new_key)
                  squares += 1
                  print("Found square at x=" + str(x) + ", y=" + str(y) + ", s=" + str(s) + ", rot=" + str(rot));
                  print("TL " + str(y) + ', ' + str(x))
                  print("TR " + str(y+rot) + ', ' + str(x+s-rot))
                  print("BR " + str(y+s) + ', ' + str(x+s-(2*rot)))
                  print("BL " + str(y+s-rot) + ', ' + str(x-rot))

                  print(new_key)
                  print(' ')
    
partb = squares
print("PART B: " + str(partb))
