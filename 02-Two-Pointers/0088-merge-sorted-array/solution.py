class Solution:
    def merge(self, nums1: list[int], m: int, nums2: list[int], n: int) -> None:
        """Merge nums2 into nums1 in-place.
        Args:
            nums1: List with length m+n, first m elements are valid.
            m: Number of valid elements in nums1.
            nums2: List of length n.
            n: Number of elements in nums2.
        """
        i, j, k = m - 1, n - 1, m + n - 1
        # Fill nums1 from the back
        while i >= 0 and j >= 0:
            if nums1[i] > nums2[j]:
                nums1[k] = nums1[i]
                i -= 1
            else:
                nums1[k] = nums2[j]
                j -= 1
            k -= 1
        # If any elements remain in nums2, copy them
        while j >= 0:
            nums1[k] = nums2[j]
            j -= 1
            k -= 1
        # Remaining nums1 elements are already in place
