nums=list(map(int,input ("enter elements:").split()))
target=int(input("enter target:"))
for i in range(len(nums)):
  for j in range(i+1,len(nums)):
    if nums[i]+nums[j]==target:
      print("output",[i,j])
      break
