class Solution(object):
    def twoSum(self, nums, target):
       a= {}
       for i in range(len(nums)):
        n = target - nums[i]
        if n in a:
            return (a[n],i)
        a[nums[i]]=i        