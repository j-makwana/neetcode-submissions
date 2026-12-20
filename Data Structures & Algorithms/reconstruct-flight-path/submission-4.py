from sortedcontainers import SortedList
class Solution:
    def findItinerary(self, tickets: List[List[str]]) -> List[str]:
        adj_list = collections.defaultdict(list)
        tickets.sort()
        for src, dst in tickets:
            adj_list[src].append(dst)
        print(adj_list["JFK"])
        res = ["JFK"]
        def dfs(src):
            while adj_list[src]:
                dst = adj_list[src].pop(0)
                print(src, dst)
                print(adj_list)
                dfs(dst)
                
            
            res.append(src)

        dfs("JFK")
        print(res.pop(0))
        return res[::-1]
        



            
        



        