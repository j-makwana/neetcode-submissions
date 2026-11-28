class Solution {
public:
    int coinChange(vector<int>& coins, int amount) {
        ///here is the trick:
        //go from 0 to the amount and then use 
        //// the value sassociated witht hte previous remained
        ///vector to store min coins needed
        vector<int> min_coins_needed(amount+1, 0);
      
        for(int i =1; i<=amount;i++){
            int min_coins= INT_MAX;
            for(int val: coins){
                ///int difference
                if(val <= i){
                    int diff = i - val;
                    int temp = 1+ min_coins_needed[diff];
                    if(min_coins_needed[diff]==-1){
                        continue;
                    }
                    min_coins = min(min_coins, temp);
                } 

               
            }
            if(min_coins == INT_MAX){
                min_coins_needed[i] = -1;
            }else{
            min_coins_needed[i] = min_coins;
            }

        }
  
      
        return min_coins_needed[amount];
    }
};
