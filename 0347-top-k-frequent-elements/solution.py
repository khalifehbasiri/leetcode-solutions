class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        count = {}
        
        for num in nums:
            count[num] = count.get(num, 0) + 1
        
        return sorted(count, key=count.get, reverse=True)[:k]