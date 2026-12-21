class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        number = 0x00
        for val in nums:
            number ^= val
        return number



        