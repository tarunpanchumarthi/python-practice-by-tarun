arr=[int(x) for x in input("enter array input :").split()]
#method-1
def maxim(array):
  maximm=float('-inf')
  for i in range(len(arr)):
    if arr[i]>maximm:
      maximm=arr[i]
  return maximm
  #method-2
def maxim(array):
  return max(arr)
print(maxim(arr))
