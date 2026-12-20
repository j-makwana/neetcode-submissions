from sortedcontainers import SortedList
class Solution:
    def findItinerary(self, tickets: List[List[str]]) -> List[str]:
        adj_list = collections.defaultdict(list)
        tickets.sort(reverse=True)
        for src, dst in tickets:
            adj_list[src].append(dst)
        ##print(adj_list["JFK"])
        res = []
        def dfs(src):
            while adj_list[src]:
                dst = adj_list[src].pop()
                ##print(src, dst)
                #print(adj_list)
                dfs(dst)
                
            
            res.append(src)

        dfs("JFK")
        return res[::-1]
        



            
        



        