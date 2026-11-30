//Stack 
//pushing abnd updating the count of time in result
//O(n) time complexity and space complexity

class Solution {
    public int[] exclusiveTime(int n, List<String> logs) {

        Stack<Integer> st = new Stack<>();


        int[] result = new int[n];
        int prev = 0;

          for(String log : logs){
            String[] splitArr = log.split(":");
            int processId = Integer.parseInt(splitArr[0]);
            String processType = splitArr[1];
            int curr = Integer.parseInt(splitArr[2]);

            
            if(processType.equals("start")){
                if(!st.isEmpty()){
                 result[st.peek()] += curr  - prev;
                }
                st.push(processId);
                prev = curr;
            } else {
                if(!st.isEmpty()){
                int finishedId = st.pop();

                result[finishedId] += curr - prev + 1;
                 prev = curr + 1;
                }
               
            }

            
          }
          return result;
        
    }

 
}
