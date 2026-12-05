class Solution {
public:
    int maxProduct(vector<int>& nums) {
        int length = nums.size() ;
        if(nums.size()==1){
            return nums[0];
        }
        int left = 1;
        int right = 1;
        int ans = 0;
        for(int i = 0; i<length;i++){
            left = left * nums[i];
            right = right * nums[length-1-i];
            ans = max({left,right,ans});
            if(left == 0){
                left = 1;
            }
            if(right ==0){
                right = 1;
            }
        }
         
        return ans;
    }
};
