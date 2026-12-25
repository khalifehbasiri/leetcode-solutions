class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:

        lookUp = set(nums)
        max_length = 0

        for num in lookUp:
            if num - 1 not in lookUp:
                length = 0

                while num + length in lookUp:
                    length += 1
            
                max_length = max(max_length, length)
        
        return max_length

                











        