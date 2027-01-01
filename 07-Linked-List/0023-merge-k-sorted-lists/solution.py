class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

import heapq

class Solution:
    def mergeKLists(self, lists):
        """Merge k sorted linked lists and return the head of the merged list."""
        # Min‑heap will store tuples of (node value, list index, node reference)
        heap = []
        for i, node in enumerate(lists):
            if node:  # only non‑empty lists
                heapq.heappush(heap, (node.val, i, node))
        dummy = ListNode(0)
        cur = dummy
        while heap:
            val, idx, node = heapq.heappop(heap)
            cur.next = node
            cur = cur.next
            if node.next:
                heapq.heappush(heap, (node.next.val, idx, node.next))
        return dummy.next
