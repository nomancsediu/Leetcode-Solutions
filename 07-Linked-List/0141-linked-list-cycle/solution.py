class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def hasCycle(self, head: ListNode) -> bool:
        # Edge case: empty list or single node without a loop
        if not head or not head.next:
            return False
        slow = head
        fast = head
        while fast and fast.next:
            slow = slow.next          # move one step
            fast = fast.next.next     # move two steps
            if slow is fast:
                return True          # pointers met -> cycle
        return False                  # fast reached the end -> no cycle
