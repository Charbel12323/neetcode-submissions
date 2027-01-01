class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.

        We know that 0 and 2 need to be on the left and right side respectively
        So what we can do is have 3 pointers. One pointer pointing to where 0 should be placed
        One pointer pointing to where 2 should be placed
        And one pointer to iterate through the array

        Each time we encounter a 0
        We move that value to the left pointer and update the left pointer and increment the mid to keep going
        When we encounter a 2 we move it to where teh 2 should be 
        """

        left = 0
        right = len(nums) - 1
        current = 0



        while current <= right:
            if nums[current] == 0:
                nums[left], nums[current] = nums[current], nums[left]
                left += 1 # Left pointer points to boundary of 0 + 1
                current += 1
            
            elif nums[current] == 1:
                current += 1
            
            else:
                nums[current], nums[right] = nums[right], nums[current]
                right -= 1
                # We dont increment the current value 
        