// Valid Parenthesis 
// using to stack to remove the added element when it matches with closing parenthesis
// O(n) time complexity
// O(n) space complexity 


class Solution {
    public boolean isValid(String s) {
        Stack<Character> st = new Stack<>();

        int n = s.length();

        for(int i = 0; i< n; i++){
            if(s.charAt(i) =='('){
                st.push(')');
            } else if (s.charAt(i) == '{' ){
                st.push('}');

            } else if(s.charAt(i) == '['){
                st.push(']');
            }

            if(s.charAt(i)  == st.peek()){
                st.pop();
            }
        }

        return st.isEmpty();
      

        
    }
}
