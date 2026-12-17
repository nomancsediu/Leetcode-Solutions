class Solution:
    def nextGreaterElement(self, nums1: List[int], nums2: List[int]) -> List[int]:
        # Compute next greater for every value in nums2
        next_greater = {}
        stack = []  # monotonic decreasing stack of values
        for x in nums2:
            while stack and x > stack[-1]:
                prev = stack.pop()
                next_greater[prev] = x
            stack.append(x)
        # Remaining elements have no greater element
        while stack:
            next_greater[stack.pop()] = -1
        # Build answer for nums1 using the precomputed map
        return [next_greater.get(v, -1) for v in nums1]
