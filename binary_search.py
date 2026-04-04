nums=list(map(int,input("enter sorted numbers:").split()))
target=int(input("enter target:"))
low=0
high=len(nums)-1
index=-1
while low<=high:
  mid=(low+high)
  if nums[mid]==target:
    index=mid
    break
  elif nums[mid]<target:
    low=mid+1
  else:
    high=mid-1
print("output:",index)
           
                
