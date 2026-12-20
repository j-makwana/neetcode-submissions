from sortedcontainers import SortedList
class Solution:
    def findItinerary(self, tickets: List[List[str]]) -> List[str]:
        adj_list = collections.defaultdict(list)
        tickets.sort(reverse=True)
        for src, dst in tickets:
            adj_list[src].append(dst)
        ##print(adj_list["JFK"])
        res = []

        def dfs():
            stack = ["JFK"]

            while stack:
                curr = stack[-1]
              
                if adj_list[curr]:
                    
                    dst = adj_list[curr].pop()
                    stack.append(dst)
                else:

                    curr_final = stack.pop()
                    res.append(curr)

        dfs()
        return res[::-1]
        



            
        



        