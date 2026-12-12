class Solution:
    def compareVersion(self, version1: str, version2: str) -> int:
        # Split both version strings into revision tokens
        revs1 = version1.split('.')
        revs2 = version2.split('.')
        i, j = 0, 0
        n1, n2 = len(revs1), len(revs2)
        while i < n1 or j < n2:
            # Get integer value of current revision, default 0 if out of range
            v1 = int(revs1[i]) if i < n1 else 0
            v2 = int(revs2[j]) if j < n2 else 0
            if v1 < v2:
                return -1
            if v1 > v2:
                return 1
            i += 1
            j += 1
        return 0
