class Solution:
    def reverseBits(self, n: int) -> int:
        ans = 0
        for i in range(32):
            left_shift = 32 - i -1
            right_bit = n & 0x01
            ans |= (right_bit << left_shift)
            n = n >> 1
        print(bin(ans))
        return ans