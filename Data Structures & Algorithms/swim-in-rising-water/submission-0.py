class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:
        m = len(grid)
        n = len(grid[0])
        
        def check(r,c):
            if r < 0 or r >=m or c<0 or c >=n:
                return False
            return True 
        minHeap= [(grid[0][0], 0,0)]
        ans = grid[0][0]
        visited = set()
        while minHeap:
            val, r, c = heapq.heappop(minHeap)
            if r == m-1 and c == n-1:
                ans = max(ans, val)
                return ans
            ans = max(ans, val)
            for dr, dc in ((0,1), (1,0), (-1,0), (0,-1)):
                if check(r+dr,c+dc) and (r+dr,c+dc) not in visited:
                    visited.add((r+dr,c+dc))
                    # if dr == m-1 and dc == n-1:
                    #     ans = max(grid[dr][dc], ans)

                    #     return ans
                    heapq.heappush(minHeap,(grid[r+dr][c+dc],r+ dr,c+ dc))
        print(ans)
        return 0
            