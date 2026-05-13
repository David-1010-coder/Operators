amount = int(input('enter amount'))
notes100 = amount//100
r = amount%100
notes50 = r//50
r = r%50
notes10 = r//10
r = r%10
print(notes100)
print(notes50)
print(notes10)