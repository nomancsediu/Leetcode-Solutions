class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def deleteDuplicates(self, head: ListNode) -> ListNode:
        """Remove duplicates from a sorted singly linked list.
        Returns the head of the modified list.
        """
        curr = head
        while curr and curr.next:
            if curr.val == curr.next.val:
                # Skip the duplicate node
                curr.next = curr.next.next
            else:
                # Move to next distinct node
                curr = curr.next
        return head
