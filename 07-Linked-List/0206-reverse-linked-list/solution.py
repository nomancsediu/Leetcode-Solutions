class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def reverseList(self, head: ListNode) -> ListNode:
        """Iterative in‑place reversal of a singly linked list."""
        prev = None
        curr = head
        while curr:
            nxt = curr.next      # store next node
            curr.next = prev     # reverse link
            prev = curr          # move prev forward
            curr = nxt           # move curr forward
        return prev

    def reverseListRecursive(self, head: ListNode) -> ListNode:
        """Recursive reversal returning new head."""
        if not head or not head.next:
            return head
        new_head = self.reverseListRecursive(head.next)
        head.next.next = head  # make next node point back to current
        head.next = None       # break original link
        return new_head
