class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        total = sum(nums)
        length = len(nums)
        expected_total = (length*(length+1))//2
        return (expected_total-total)
            
        