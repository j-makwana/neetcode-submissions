class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        total = sum(nums)
        if 0 not in nums:
            return 0
            
        for i in range(1, len(nums)+1):
            total -=i
        
            
        return abs(total)