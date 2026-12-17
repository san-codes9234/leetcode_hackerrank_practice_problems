class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        n = len(nums)

        # left[i] = length of non-decreasing run ending at i
        left = [1] * n
        for i in range(1, n):
            if nums[i-1] <= nums[i]:
                left[i] = left[i-1] + 1

        # right[i] = length of non-decreasing run starting at i
        right = [1] * n
        for i in range(n-2, -1, -1):
            if nums[i] <= nums[i+1]:
                right[i] = right[i+1] + 1

        # replacing one element alone gives at least +1 (extend a run)
        ans = 1
        for i in range(n):
            if i > 0:
                ans = max(ans, left[i-1] + 1)   # replace i, extend left run
            if i < n - 1:
                ans = max(ans, right[i+1] + 1)  # replace i, extend right run
            if 0 < i < n - 1 and nums[i-1] <= nums[i+1]:
                ans = max(ans, left[i-1] + 1 + right[i+1])  # bridge both runs

        return min(ans, n)

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna