class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        tracker = [0]*(len(nums))
        for i in range(len(nums)):
            ##need to store at i+1
            ##find a number less than current
            j = i-1
            maxLength = 0
            while j>=0:
                if(nums[j]<nums[i]):
                    maxLength = max(maxLength, tracker[j])
                j-=1;
            tracker[i]= maxLength+1
        return max(tracker)