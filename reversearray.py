#reverse of array
arr=[int(x) for x in input("enter array input :").split()]
#method -1
i=0
mid=len(arr)//2
while i<mid :
  arr[i],arr[len(arr)-i-1]=arr[len(arr)-i-1],arr[i]
  i+=1
print(arr)
#method -2
print(arr[::-1])
