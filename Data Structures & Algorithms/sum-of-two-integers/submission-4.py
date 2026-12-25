class Solution:
    def getSum(self, a: int, b: int) -> int:
        
        def addition(a: int, b: int)->int:
            result = 0
            c_in = 0
            b_in = 0
            c_next = 0
            for i in range(32):
                c_in = c_next
                a_i = a&1
                b_i = b&1
                c_next = ((a_i&b_i))| (a_i & c_in) | (b_i & c_in) | (a_i & b_i & c_in)
                bit_sum = c_in ^ a_i ^ b_i
                result =  (bit_sum << i) | result
                a = (a>>1)
                b = (b>>1)
            return result
        result = addition(a,b)
        if result & (1 <<31):
            result = ~(result ^ 0xFFFFFFFF)

        return result


        