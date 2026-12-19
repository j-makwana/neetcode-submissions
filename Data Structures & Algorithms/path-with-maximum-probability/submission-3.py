class Solution:
    def maxProbability(self, n: int, edges: List[List[int]], succProb: List[float], start_node: int, end_node: int) -> float:
        adj_list = defaultdict(list)
        for i,edge in enumerate(edges):
            adj_list[edge[0]].append((edge[1],succProb[i]))
            adj_list[edge[1]].append((edge[0], succProb[i]))

        shortest = {}
        minHeap = [(-1.0, start_node)]
        while minHeap:
            w1, n1 = heapq.heappop(minHeap)
            ##print(w1,n1)
            if n1 in shortest:
                continue
            if n1 == end_node:
                return abs(w1)
            shortest[n1] = w1
            for n2, w2 in adj_list[n1]:
                if n2 not in shortest:
                    heapq.heappush(minHeap, (-(abs(w1)*w2), n2))

        return 0.0
        