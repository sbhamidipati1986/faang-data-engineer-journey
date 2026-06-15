class Solution(object):
    def twoSum(self, nums, target):
        d1={}
        for i in range(0,len(nums)):
            k=target-nums[i]
            if k in d1:
                return [d1[k],i]
            d1[nums[i]] = i 
class Solution:
    def containsDuplicate(self, nums: List[int]) -> bool:
        return len(nums) != len(set(nums))   

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        from collections import Counter
        return Counter(s)==Counter(t)
class Solution:
    def reverseString(self, s: List[str]) -> None:
        """
        Do not return anything, modify s in-place instead.
        """
        left=0
        right=len(s)-1
        while left<right:
            s[left],s[right]=s[right],s[left]
            left+=1
            right-=1
        return s

nums1 = [4,5,6,0,0,0]
m = 3
nums2 = [1,2,3]
n = 3
right=0
while len(nums2)>0 and right<m+n-1:
    if nums1[0]>nums2[0]:
                nums1.insert(0,nums2[0])
                nums2.pop(0)
                nums1.pop(-1)
                continue
    if nums1[right]<=nums2[0] and nums1[right+1]>nums2[0]:
        nums1.insert(right+1,nums2[0])
        nums2.pop(0)
        nums1.pop(-1)
    right+=1
for _ in range(len(nums2)):
    nums1.pop(-1)
nums1.extend(nums2)
print(nums1)
