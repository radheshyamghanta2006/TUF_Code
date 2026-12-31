class Solution:
    #Code with Radheshyam (.^.)
    def distinctNumbers(self, nums, k):
        N = len(nums)
        ans = []
        freq = {}

        for i in range(k):
            freq[nums[i]] = freq.get(nums[i], 0) + 1

        ans.append(len(freq))

        for i in range(k, N):
            rNum = nums[i]
            freq[rNum] = freq.get(rNum, 0) + 1

            lNum = nums[i - k]
            freq[lNum] -= 1
            if freq[lNum] == 0:
                del freq[lNum]
            
            ans.append(len(freq))

        return ans
