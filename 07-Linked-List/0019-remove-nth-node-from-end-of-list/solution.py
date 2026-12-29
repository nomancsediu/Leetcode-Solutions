class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def removeNthFromEnd(self, head: ListNode, n: int) -> ListNode:
        # Dummy node handles removal of the head uniformly
        dummy = ListNode(0, head)
        fast = dummy
        slow = dummy
        # Move fast n steps ahead
        for _ in range(n):
            fast = fast.next
        # Advance both until fast reaches the last node
        while fast.next:
            fast = fast.next
            slow = slow.next
        # Delete the nth node from end
        slow.next = slow.next.next
        return dummy.next
