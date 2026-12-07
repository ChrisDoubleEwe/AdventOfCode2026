import sys
sys.setrecursionlimit(10000)

buttons = '[*6] [1->9] [9] [3] [0->4] [oct] [bksp] [/3] [*5]'
#buttons = '[9] [*9] [/2] [1->9] [oct] [bksp]'

butts = buttons.split()

def press(depth, button, val):
  depth = depth + 1
  print(depth)
  new_val = 0
  if len(butts[button]) == 3:
    new_val = int(str(val)+butts[button][1])
  if '*' in butts[button]:
    new_val = val * int(butts[button][2])
  if '/' in butts[button]:
    new_val = val // int(butts[button][2])
  if '->' in butts[button]:
    f = butts[button][1]
    t = butts[button][4]
    word = str(val)
    new_val = int(word.replace(f, t))
  if butts[button] == '[oct]':
    new_val = int(str(oct(val)))
  if butts[button] == '[bksp]':
    if val < 10:
      new_val = 0
    else:
      new_val = int(str(val)[:-1])

  if new_val > 9999:
    new_val = val

  if new_val in seen:
    return

  seen.append(new_val)

  for b in range(0, len(butts)):
    press(depth, b, new_val)
  


seen = []
for b in range(0, len(butts)):
  press(0, b, 0)


seen.sort()


partb = 0
for i in seen:
  partb += i

print("PART B: " + str(partb))


