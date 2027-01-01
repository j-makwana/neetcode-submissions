class Solution:
    def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool:
        a = False
        b = False
        c = False
        for lists in triplets:
            a_i = lists[0]
            b_i = lists[1]
            c_i = lists[2]
            if a_i > target[0] or b_i > target[1] or c_i > target[2]:
                continue
            if a_i == target[0]:
                a = True
            if b_i == target[1]:
                b = True
            if c_i == target[2]:
                c = True

        if a and b and c:
            return True 
        return False
        