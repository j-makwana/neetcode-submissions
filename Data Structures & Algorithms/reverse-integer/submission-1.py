class Solution:
    def reverse(self, x: int) -> int:
        sign = -1 if x <0 else 1 
        res = 0
        x = abs(x)
        while x!=0:
            digit = x%10
            x = x//10
            ##digit foes to res but like
            if res!=0:
                res = res*10
            res += digit
        
        ans = res*sign
        if ans < (-2**31) or  ans > ((2**31) -1):
            return 0
    
        return res*sign