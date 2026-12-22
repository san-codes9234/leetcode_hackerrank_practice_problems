class Solution:
    def subArrayRanges(self, nums: List[int]) -> int:
        n = len(nums)

        def sum_max(arr):
            # left: previous element strictly greater; right: next element >= 
            stack = []
            left = [0] * n
            for i in range(n):
                while stack and arr[stack[-1]] <= arr[i]:
                    stack.pop()
                left[i] = i - (stack[-1] if stack else -1)
                stack.append(i)

            stack = []
            right = [0] * n
            for i in range(n - 1, -1, -1):
                while stack and arr[stack[-1]] < arr[i]:
                    stack.pop()
                right[i] = (stack[-1] if stack else n) - i
                stack.append(i)

            return sum(arr[i] * left[i] * right[i] for i in range(n))

        # sum of mins = -(sum of maxes of negated array)
        return sum_max(nums) + sum_max([-x for x in nums])

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna