class Solution:
    def exclusiveTime(self, n: int, logs: List[str]) -> List[int]:
        result = [0] * n
        stack = []
        prev_time = 0

        for log in logs:
            function_id, status, time = log.split(":")
            function_id = int(function_id)
            time = int(time)

            if status == "start":
                # If another function is running, add its time until this function starts
                if stack:
                    result[stack[-1]] += time - prev_time

                # Push the new function and remember its start time
                stack.append(function_id)
                prev_time = time

            else:
                # Add the running time of this function, including the end timestamp
                result[stack.pop()] += time - prev_time + 1
                prev_time = time + 1

        return result

# Time Complexity: O(L) - We go through each log once.
# Space Complexity: O(n) - The stack stores active function calls.
# - Use a stack to keep track of currently running functions.
# - When a function starts, pause the previous function and push the new one.
# - When a function ends, calculate its running time and add it to the result.
# - Keep track of the last processed timestamp using prev_time.
# - Remember that the end timestamp is inclusive, so add 1.