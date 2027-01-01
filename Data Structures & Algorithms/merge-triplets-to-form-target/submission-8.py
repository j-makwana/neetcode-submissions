class Solution:
    def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool:
        lookup = []
        for lists in triplets:
            a_i = lists[0]
            b_i = lists[1]
            c_i = lists[2]
            if a_i > target[0] or b_i > target[1] or c_i > target[2]:
                continue
            lookup.append([a_i, b_i, c_i])
        print(lookup)
        result = defaultdict(int) 
        a = False
        b = False
        c = False
        for val in lookup:
            a_i = val[0]
            b_i = val[1]
            c_i = val[2]
            if a_i == target[0]:
                a = True
            if b_i == target[1]:
                b = True
            if c_i == target[2]:
                c = True
        if a and b and c:
            return True 
        return False
        