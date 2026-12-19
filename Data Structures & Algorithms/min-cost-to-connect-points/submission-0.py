class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        ##spanning tree, minimum cost to connect all?
        ##adjacency list with s,d,w
        adj_list = defaultdict(list)
        for i in range(len(points)):
            s = points[i]
            for j in range(i+1,len(points)):
                if s==j:
                    continue
                d = points[j]
                x_i = s[0]
                y_i = s[1]
                x_j = d[0]
                y_j = d[1]
                c = abs(x_i - x_j) + abs(y_i - y_j)
                adj_list[i].append((j,c))
                adj_list[j].append((i,c))
        ##Now i have an adjacency lsit ready, fill the minHeap?
        ## minheap should have the (s,d,c)?
        minheap = []
        for neighbor, weight in adj_list[0]:
            ##the neighbors, current, weight?
            heapq.heappush(minheap, (weight,0,neighbor))
        
        mst = []
        visited = set()
        visited.add(0)
        total = 0
        while minheap:
            w, curr, node = heapq.heappop(minheap)
            if node in visited:
                continue
            total += w
            visited.add(node)
            for neighbor, w2 in adj_list[node]:
                heapq.heappush(minheap, (w2, node, neighbor))
        


        return total

