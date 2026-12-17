class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        ##   
        res = []
        rank = {}
        par = {}
        for i in range(1,len(edges)+1):
            rank[i] = 0
            par[i] = i
        
        def find(n):
            print(n)
            p = par[n]
            while p!= par[p]:
                par[p] = par[par[p]]
                p = par[p]
            return p
        def union(a1, b1):
            p1, p2 = find(a1), find(b1) 
            if p1 == p2:
                return False
            
            if rank[p1] < rank[p2]:
                par[p1]= p2
            elif rank[p1]> rank[p2]:
                par[p2] = p1
            else:
                par[p1]= p2
                rank[p2]+=1
            return True
        for edge in edges:
            ai, bi = edge[0], edge[1]
            if not union(ai,bi):
                res.append([ai,bi])
        return res[-1]
        
