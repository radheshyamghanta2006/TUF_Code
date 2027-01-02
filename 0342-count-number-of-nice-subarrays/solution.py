class Solution:
    def numberOfOddSubarrays(self, nums, k):
        #your code goes here
        def helper(x):
            if x < 0: return 0

            res = 0
            l = 0
            cur = 0
            for r in range(len(nums)):
                cur += (nums[r] % 2)
                while cur > x:
                    cur -= (nums[l] % 2) 
                    l += 1
                res += (r - l + 1)
            return res
            
        return helper(k) - helper(k - 1)
