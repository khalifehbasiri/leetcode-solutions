class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:

        answer = [1] * len(nums)

        prefix = 1
        suffix = 1

        i = 0
        for num in nums:
            answer[i] = prefix
            prefix *= num
            i += 1

        i = len(nums) - 1
        while i >= 0:
            answer[i] *= suffix
            suffix *= nums[i]
            i -= 1
        
        return answer
        