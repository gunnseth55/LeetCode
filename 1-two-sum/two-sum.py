class Solution(object):
    def twoSum(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """

        seen={}
        for i, val in enumerate(nums):
            comp=target-val
            if comp in seen :
                return [seen[comp], i]
            seen[val]=i
        return []

        