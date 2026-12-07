buttons = '[*6] [1->9] [9] [3] [0->4] [oct] [bksp] [/3] [*5]'
#buttons = '[9] [*9] [/2] [1->9] [oct] [bksp]'

butts = buttons.split()

def press(button, val):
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

  return(new_val)


seen = []
for a in range(0, len(butts)):
  for b in range(0, len(butts)):
    for c in range(0, len(butts)):
      val = 0
      val = press(a, val)
      val = press(b, val)
      val = press(c, val)
      if val not in seen:
        seen.append(val)


seen.sort()
print(seen)


parta = 0
for i in seen:
  parta += i

print("PART A: " + str(parta))


