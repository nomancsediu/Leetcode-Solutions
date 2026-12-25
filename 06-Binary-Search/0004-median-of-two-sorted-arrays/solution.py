class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        # Ensure nums1 is the shorter array
        if len(nums1) > len(nums2):
            nums1, nums2 = nums2, nums1
        m, n = len(nums1), len(nums2)
        low, high = 0, m
        half_len = (m + n + 1) // 2
        while low <= high:
            i = (low + high) // 2  # partition in nums1
            j = half_len - i       # partition in nums2
            # Edge values using sentinel infinities
            left_max1 = float('-inf') if i == 0 else nums1[i - 1]
            right_min1 = float('inf') if i == m else nums1[i]
            left_max2 = float('-inf') if j == 0 else nums2[j - 1]
            right_min2 = float('inf') if j == n else nums2[j]
            # Check if correct partition
            if left_max1 <= right_min2 and left_max2 <= right_min1:
                if (m + n) % 2 == 1:
                    return max(left_max1, left_max2)
                else:
                    return (max(left_max1, left_max2) + min(right_min1, right_min2)) / 2.0
            elif left_max1 > right_min2:
                high = i - 1  # move partition left
            else:
                low = i + 1   # move partition right
        # Should never reach here if input constraints are satisfied
        raise ValueError("Input arrays are not sorted or invalid.")
