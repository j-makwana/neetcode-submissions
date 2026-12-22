class Solution:
    def countBits(self, n: int) -> List[int]:

        def count(num):
            count = 0
            while num>0:
                num = (num) & (num-1)
                count +=1
            return count
        res = []
        for i in range(n+1):
            res.append(count(i))

        return res