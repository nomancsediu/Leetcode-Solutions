class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def removeElements(self, head: ListNode, val: int) -> ListNode:
        # Dummy node to handle deletions at the head uniformly
        dummy = ListNode(0)
        dummy.next = head
        prev = dummy
        curr = head
        while curr:
            if curr.val == val:
                # Skip the current node
                prev.next = curr.next
            else:
                # Move prev only when we keep the node
                prev = curr
            curr = curr.next
        return dummy.next
