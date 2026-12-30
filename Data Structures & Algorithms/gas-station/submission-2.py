class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        if sum(gas) < sum(cost):
            return -1

        diff = [x-y for x,y in zip(gas,cost)]
        print(diff)
        total = 0
        ans = 0
        for i in range(len(gas)):
            total += diff[i]
            if total<0:
                total = 0
                ans = i+1
        return ans
            
        
        