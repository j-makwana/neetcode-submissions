class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        if len(nums)<2:
            return False
        if sum(nums)%2 != 0:
            return False

        half = sum(nums)//2
        dp = set()
        dp.add(0)
        for i in range(len(nums)):
            next_dp = set(dp)
            for val in dp:
                if val + nums[i]==half:
                    return True
                next_dp.add((val+nums[i]))
            dp= next_dp
        return False



