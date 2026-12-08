class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        longest_len =len( max(wordDict, key = len))
        dp = [False]*(len(s)+1)
        dp[0]= True
        for i in range(len(s)):
            ##check s[i] and the longest_len number of values before
            j = i
            while j>=0 and j>(i-longest_len):
                if s[j:i+1] in wordDict:
                    if dp[j]:
                        dp[i+1]= True
                        break
                j-=1
            

        return dp[-1]