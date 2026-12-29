class ListNode:
    def __init__(self, x):
        self.val = x
        self.next = None

class Solution:
    def detectCycle(self, head: ListNode) -> ListNode:
        # Phase 1: detect if a cycle exists
        slow = fast = head
        while fast and fast.next:
            slow = slow.next          # move 1 step
            fast = fast.next.next     # move 2 steps
            if slow is fast:
                # Cycle detected; break to find entry
                break
        else:
            # No cycle
            return None
        # Phase 2: find the entry point of the cycle
        slow = head
        while slow is not fast:
            slow = slow.next
            fast = fast.next
        return slow
