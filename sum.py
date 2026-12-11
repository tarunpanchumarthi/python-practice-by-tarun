arr=[int(x) for x in input("enter array input :").split()]
i=0
sumi=0
while i<len(arr):
  sumi+=arr[i]
  i+=1
print(sumi)
