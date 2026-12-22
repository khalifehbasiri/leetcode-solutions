class Solution(object):
    def twoSum(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """

        seen = {}

        for i, num in enumerate(nums):
            remainder = target - num
            if remainder in seen:
                return [seen[remainder], i]
            seen[num] = i

        return None
