class Solution:
    def canJump(self, nums: List[int]) -> bool:
        i = 0
        goal = len(nums)-1
        for i in range(len(nums)-1, -1, -1):
            if (i + nums[i]) >=goal:
                goal = i

            print(goal, i)
        if goal ==0:
            return True
        return False
            

            
        
        
        