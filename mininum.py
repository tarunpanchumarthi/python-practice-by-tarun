arr=[int(x) for x in input("please enter array inputs :").split()]
#method -1
def minim(array):
  minimm=float('inf')
  for i in range(len(array)):
    if array[i]<minimm:
      minimm=array[i]
  return minimm
print(minim(arr))
#method-2
def minim(array):
  return min(array)
print(minim(arr))
