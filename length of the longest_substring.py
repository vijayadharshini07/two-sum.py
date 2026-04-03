s=input("enter string:")
max_length=0
for i in range(len(s)):
  seen=set()
  length=0
  for j in range(i,len(s)):
    if s[j] in seen:
      break
    seen.add(s[j])
    length+=1
    if length > max_length:
       max_length=length
print("output:",max_length)
