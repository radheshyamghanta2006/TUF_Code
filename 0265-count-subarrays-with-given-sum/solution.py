class Solution:
   # Code with Radheshyam(.^.)
    def subarraySum(self, nums, k):
        preCount = {0: 1}
        currSum = 0
        count = 0

        for num in nums:
            currSum += num

            diff = currSum - k

            if diff in preCount:
                count += preCount[diff]

            if currSum in preCount:
                preCount[currSum] += 1
            else:
                preCount[currSum] = 1


        return count
