class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        prefix_count = {0: 1}
        curr_sum = 0
        numOfWays = 0

        for num in nums:
            curr_sum += num

            numOfWays += prefix_count.get(curr_sum - k, 0)

            prefix_count[curr_sum] = prefix_count.get(curr_sum, 0) + 1

        return numOfWays