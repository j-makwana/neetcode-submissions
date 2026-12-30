class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        if len(hand) % groupSize != 0:
            return False
        count = Counter(hand)
        print(count)
        minheap = list(count.keys())
        heapq.heapify(minheap)
        print("my_heap", minheap)
        while minheap:
            min_val = minheap[0]
            #group side 
            for i in range(min_val, min_val+groupSize):
                if i not in count or count[i] <= 0:
                    return False
                else:
                     count[i]-=1
            while minheap and count[minheap[0]] ==0:
                heapq.heappop(minheap)


        return True
        