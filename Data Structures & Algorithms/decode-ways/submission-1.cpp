class Solution {
public:
    int numDecodings(string s) {
       int one = 1;
       int two = 0;
         if(s[0]=='0'){
                return 0;
       }
       if(s.size()==1){
          
            return one;
       }
      if(s[1]!='0'){
        two = 1;
      } 
      /////i have my base cases
      ///loop through the string from index 1
      for(int i =1; i< s.size();i++){
        int single = s[i]-'0';
        int doub = stoi(s.substr(i-1, 2));
        bool valid1 = false;
        bool valid2 = false;
        if(single>0){
            ///valid1 is true
            valid1 = true;
        }
        if(doub<=26 && doub>0 && s[i-1]!= '0'){
            valid2 = true;
        }
        cout << "one: " << one << " " << "two " << two << endl;
        cout << valid1 << "" << valid2 <<endl;
        int total = 0;
        if(valid1){
            total += two;
        }
        if(valid2){
            total+=one;
        }
        cout << "total: " << total << endl;
        one = two;
        two = total;
      }
      return two;
    }
};
