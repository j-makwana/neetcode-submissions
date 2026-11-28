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
            //cout << "value in pic: " << i << endl;
            for(int val: coins){
                ///int difference

                //cout << "val " << val << endl;
                if(val <= i){
                    int diff = i - val;
                    // cout << "diff " << diff << endl;
                    // cout << "diff in array: " << min_coins_needed[diff] << endl;
                    
                    int temp = 1+ min_coins_needed[diff];
                    if(min_coins_needed[diff]==-1){
                        continue;
                    }
                    //cout << "temp: "  << temp << endl;
                    min_coins = min(min_coins, temp);
                    //cout << "min_coins " << min_coins << endl;  
                } 

               
            }
            //cout << "final min_coins: " << min_coins << endl;
            if(min_coins == INT_MAX){
                min_coins_needed[i] = -1;
            }else{
            min_coins_needed[i] = min_coins;
            }
            //cout << "what went in: " << min_coins_needed[i] << endl;

        }
        // for(int v: min_coins_needed){
        //     cout << "values: " << v << endl;
        // }
      
        return min_coins_needed[amount];
    }
};
