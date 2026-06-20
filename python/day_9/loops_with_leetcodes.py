print("Find second largest unique number.")
nums = [10, 20, 20, 15]
max_val1=float('-inf')
max_val2=float('-inf')
for i in nums:
	if i>max_val1:
		max_val2=max_val1
		max_val1=max(max_val1,i)
	if i<max_val1:
		max_val2=max(max_val2,i)
print(max_val2)
print("Count frequency")
from collections import Counter
nums = [1, 2, 2, 3, 1, 4, 2]
d1={}
for i in nums:
	d1[i]=d1.get(i,0)+1
print(d1)
print("Move zeros to end")
nums = [0, 1, 0, 3, 12]
left=0
right=0
while right<len(nums):
	if nums[right]!=0:
		nums[left],nums[right]=nums[right],nums[left]
		left+=1
	right+=1
print(nums)
print("Remove duplicates manually")
l1=set()
nums = [1, 2, 2, 3, 4, 4, 5]
for i in nums:
	if i in l1:
		continue
	l1.add(i)
print(list(l1)) 
print("Reverse string manually")
s="Surya"
s=list(s)
left=0
right=len(s)-1

while left<right:
	s[left],s[right]=s[right],s[left]
	right-=1
	left+=1
print("".join(s))
print("Longest consecutive 1s")
max_c=0
nums = [1, 1, 0, 1, 1, 1, 0, 1]
count=0
for i in nums:
	if i==0:
		max_c=max(max_c,count)
		count=0
		continue
	count+=1
print(max_c)

print("First non-repeating character")
s = "aabbcddex"
d1=dict(Counter(s))
for i in s:
	if d1[i]==1:
		print(i)
		break
print("Subarray sum equals target")
nums = [1, 2, 3, 4, 5]
target = 9
l1=[]
left=0
right=0
suml=0
while left<=right and right<len(nums):
	suml+=nums[right]
	while suml>=target:
		if suml==target:
			l1.append((left,right))
			break
		suml-=nums[left]
		left+=1
	right+=1
print(l1)

print("Majority Element")
nums = [2,2,1,1,1,2,2]
d1=(Counter(nums))
print(d1.most_common(1)[0][0])

print("Best Time to Buy and Sell Stock")
prices = [7,1,5,3,6,4]
buy_val=prices[0]
max_profit=0
for i in prices[1:]:
	if buy_val>i:
		buy_val=i	
	max_profit=max(max_profit,i-buy_val)

print(max_profit)
print("Maximum Subarray Sum")
nums = [-2,1,-3,4,-1,2,1,-5,4]
current_sum=max_sum=float('-inf')
for i in nums:
	if i>current_sum+i:
		current_sum=i
	else:
		current_sum+=i
	max_sum=max(max_sum,current_sum)
print(max_sum)
