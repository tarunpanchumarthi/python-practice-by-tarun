arr = [int(x) for x in input('Enter a value: ').split()]
target=int(input())
cot=0
for i in range(len(arr)):
  if arr[i] == target:
    cot += 1

print(cot)
