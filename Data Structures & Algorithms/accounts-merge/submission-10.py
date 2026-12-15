class Solution:
    def accountsMerge(self, accounts: List[List[str]]) -> List[List[str]]:
        par = {} 
        tracker = {}
        result = {}
        for i in range(0,len(accounts)):
            par[i] = i
               ##i is the parent of this email
        def find(n):
            p = par[n]
            while p!= par[p]:
                par[p]= par[par[p]]
                p = par[p]
            return p
        def union(a1, a2):
            p1, p2 = find(a1), find(a2)
            par[p1] = p2



        for i, acc in enumerate(accounts):
            for email in acc[1:]:
                if email in tracker:
                    union(i, tracker[email])
                else:
                    tracker[email] = i
        print(par)
        res = {}
        for key in par:
            root = find(key)
            if root not in res:
                res[root] = set()
            res[root].update(accounts[key][1:])
        result = []
        for root, emails in res.items():
            result.append([accounts[root][0]]+ sorted(emails))
        
        return result

        