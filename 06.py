import copy
filename = '06_in.txt';
parta = 0
pairs = []

def rotate(matrix):
    n = len(matrix)

    # Step 1: Transpose the matrix
    for i in range(n):
        for j in range(i + 1, n):
            matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]

    # Step 2: Reverse each row
    for row in matrix:
        row.reverse()

    return matrix

with open(filename) as f:
  for l in f:
    line = l.strip().split('-')
    for i in line[1].split(','):
      pair = []
      if int(i) < int(line[0]):
        pair.append(int(i))
        pair.append(int(line[0]))  
      else:
        pair.append(int(line[0]))
        pair.append(int(i))
      pairs.append(pair)

all = []
for p in pairs:
  if p[0] not in all:
    all.append(p[0])
  if p[1] not in all:
    all.append(p[1])

count = {}
for a in all:
   count[a] = 0

for p in pairs:
  count[p[0]] += 1
  count[p[1]] += 1

corners = []
sides = []
for key, value in count.items():
  if value == 2:
    corners.append(key)
  if value == 3:
    sides.append(key)


  
side = len(sides) / 4 + 2

grid = []
for r in range(0, side):
  row = []
  for i in range(0, side):
    row.append(-1)
  grid.append(row)

# Start with a corner
grid [0][0] = corners[0]

# Next do a side
curr = corners[0]
curr_x = 1

finished = 0
seen = []
seen.append(curr)
while finished == 0:
  finished = 1

  for p in pairs:
    if p[0] == curr and p[1] in sides and p[1] not in seen:
      grid[0][curr_x] = p[1]
      seen.append(p[1])
      finished = 0
      curr = p[1]
      curr_x += 1
      break
    if p[1] == curr and p[0] in sides and p[0] not in seen:
      grid[0][curr_x] = p[0]
      seen.append(p[0])
      finished = 0
      curr = p[0]
      curr_x += 1
      break

# Do second corner
for p in pairs:
  if p[0] == curr and p[1] in corners and p[1] not in seen:
    grid[0][curr_x] = p[1]
    seen.append(p[1])
    finished = 0
    curr = p[1]
    curr_x += 1
    break
  if p[1] == curr and p[0] in corners and p[0] not in seen:
    grid[0][curr_x] = p[0]
    seen.append(p[0])
    finished = 0
    curr = p[0]
    curr_x += 1
    break
       
# Do second side
finished = 0
curr_x -= 1
curr_y=1
while finished == 0:
  finished = 1

  for p in pairs:
    if p[0] == curr and p[1] in sides and p[1] not in seen:
      grid[curr_y][curr_x] = p[1]
      seen.append(p[1])
      finished = 0
      curr = p[1]
      curr_y += 1
      break
    if p[1] == curr and p[0] in sides and p[0] not in seen:
      grid[curr_y][curr_x] = p[0]
      seen.append(p[0])
      finished = 0
      curr = p[0]
      curr_y += 1
      break

# Do third corner
for p in pairs:
  if p[0] == curr and p[1] in corners and p[1] not in seen:
    grid[curr_y][curr_x] = p[1]
    seen.append(p[1])
    finished = 0
    curr = p[1]
    curr_y += 1
    break
  if p[1] == curr and p[0] in corners and p[0] not in seen:
    grid[curr_y][curr_x] = p[0]
    seen.append(p[0])
    finished = 0
    curr = p[0]
    curr_y += 1
    break 

# Do third side
finished = 0
curr_x -= 1
curr_y -= 1
while finished == 0:
  finished = 1
      
  for p in pairs:
    if p[0] == curr and p[1] in sides and p[1] not in seen:
      grid[curr_y][curr_x] = p[1]
      seen.append(p[1])
      finished = 0
      curr = p[1]
      curr_x -= 1
      break
    if p[1] == curr and p[0] in sides and p[0] not in seen:
      grid[curr_y][curr_x] = p[0]
      seen.append(p[0])
      finished = 0
      curr = p[0]
      curr_x -= 1
      break 

# Do fourth corner
for p in pairs:
  if p[0] == curr and p[1] in corners and p[1] not in seen:
    grid[curr_y][curr_x] = p[1]
    seen.append(p[1])
    finished = 0
    curr = p[1]
    curr_y += 1
    break
  if p[1] == curr and p[0] in corners and p[0] not in seen:
    grid[curr_y][curr_x] = p[0]
    seen.append(p[0])
    finished = 0
    curr = p[0]
    curr_y += 1
    break 


# Do final side
finished = 0
curr_y -= 2


while finished == 0:
  finished = 1
        
  for p in pairs:
    if p[0] == curr and p[1] in sides and p[1] not in seen:
      grid[curr_y][curr_x] = p[1]
      seen.append(p[1])
      finished = 0
      curr = p[1]
      curr_y -= 1
      break
    if p[1] == curr and p[0] in sides and p[0] not in seen:
      grid[curr_y][curr_x] = p[0]
      seen.append(p[0])
      finished = 0
      curr = p[0]
      curr_y -= 1
      break 

# Do the middle
for y in range(1, side-1):
  for x in range(1, side-1):
    left = grid[y][x-1]
    up = grid[y-1][x]

    lefts = []
    ups = []
    for p in pairs:
      if p[0] == left:
        lefts.append(p[1])
      if p[1] == left:
        lefts.append(p[0])
      if p[0] == up:
        ups.append(p[1])
      if p[1] == up:
        ups.append(p[0])
    for l in lefts:
      if l in ups:
        if l not in corners:
          if l not in seen:
            grid[y][x] = l
            seen.append(l)
     

        



mid = (side-1)/2
parta = grid[mid][mid]
print("PARTA: " + str(parta))

# 1: 47,30 ; 2: 29,59 ; 3: 56,35
x1 = 0
x2 = 0
x3 = 0
y1 = 0
y2 = 0
y3 = 0

for y in range(0, side):
  for x in range(0, side):
    if grid[y][x] == 1:
      x1 = x
      y1 = y

for y in range(0, side):
  for x in range(0, side):
    if grid[y][x] == 2:
      x2 = x
      y2 = y

for y in range(0, side):
  for x in range(0, side):
    if grid[y][x] == 3:
      x3 = x
      y3 = y


x_step = (56-47)/ (x3-x1)
y_step = (30-35)/ (y3-y1)




x_2026 = 0
y_2026 = 0

for rot in range(0,4):
  new_grid = rotate(grid)
  grid = copy.deepcopy(new_grid);


  for y in range(0, side):
    for x in range(0, side):
      if grid[y][x] == 1:
        x1 = x 
        y1 = y 

  for y in range(0, side):
    for x in range(0, side):
      if grid[y][x] == 2:
        x2 = x 
        y2 = y

  for y in range(0, side):
    for x in range(0, side):
      if grid[y][x] == 3:
        x3 = x
        y3 = y

  for y in range(0, side):
    for x in range(0, side):
      if grid[y][x] == 2026:
        x_2026 = x
        y_2026 = y

  if x1+9 == x3 and y1+5 == y3:
    break

x_offset = 47-x1
y_offset = 30-y1
print("PARTB: " + str(x_offset+x_2026) + "," + str(y_offset+y_2026))





