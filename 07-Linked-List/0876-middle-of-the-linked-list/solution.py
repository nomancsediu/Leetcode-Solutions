class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def middleNode(self, head: ListNode) -> ListNode:
        # Initialize two pointers at the head
        slow = fast = head
        # Move fast two steps and slow one step each iteration
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        # When fast reaches the end, slow is at the middle (second middle if even)
        return slow
