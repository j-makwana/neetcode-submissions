class Solution:
    def accountsMerge(self, accounts: List[List[str]]) -> List[List[str]]:
        par = {}
        rank = {}
        tracker = {}
        result = {}
        for i in range(0,len(accounts)):
            par[i] = i
            rank[i]= i
               ##i is the parent of this email
        def find(n):
            p = par[n]
            while p!= par[p]:
                par[p]= par[par[p]]
                p = par[p]
            return p
        def union(a1):
            ####you are chcking if for this account, there is an email that we have
            ## already found
            for email in accounts[a1][1:len(accounts[a1])]:
                if email in tracker:
                    ###then who is the parent?
                    parent = tracker[email]
                    ##Join them?
                    ##for this guy, the parent becomes
                    p2 = find(parent)
                    par[find(a1)]= p2
                else:
                    tracker[email] = a1 
        ##once you have a union, those who share parent share email ids
            return True

        for i in range(len(accounts)):
            union(i)
        ##now for key vales if values are same, merge
        for key in par:
            root = find(key)
            if root not in result:
                result[root]= set()
            result[root].update(accounts[key][1:len(accounts[key])])
        res = []
        print("Result",result)
        for r, emails in result.items():
            res.append([accounts[r][0]]+ sorted(emails))

        return res

        