class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        prices = [float("inf")] *n
        prices[src]= 0
        print(prices)
        for i in range(k+1):
            ### go throguh every single edge
            temp = prices.copy()
            for s,d,c in flights:

                if prices[s] != float('inf') and (c+prices[s])<temp[d]:
                    temp[d] = c + prices[s]
            ##print(prices, temp)
            prices = temp.copy()
        
        if prices[dst] == float('inf'):
            return -1
        return prices[dst]



        