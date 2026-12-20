class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        adj_list = {c:set() for w in words for c in w}
        for i in range(len(words)-1):
            w1, w2 = words[i], words[i+1]
            minLen = min(len(w1), len(w2))
            if len(w1) > len(w2) and w1[:minLen] == w2[:minLen]:
                return ""
            for j in range(minLen):
                if w1[j]!= w2[j]:
                    adj_list[w2[j]].add(w1[j])
                    break
        visit = {} ## false means visited/processed Not wrong, true meaning cycle
        topSort = []
        def dfs(c):
            if c in visit:
                return visit[c]
            visit[c] = True
            for nei in adj_list[c]:
                if dfs(nei):
                    return True
            topSort.append(c)
            visit[c] = False
            return False
        for c in adj_list:
            if dfs(c):
                return ""
            

        return "".join(topSort)