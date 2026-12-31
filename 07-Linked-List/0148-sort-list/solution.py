class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def sortList(self, head: ListNode) -> ListNode:
        # Base case: empty or single node
        if not head or not head.next:
            return head
        # Split the list into two halves
        mid = self.getMid(head)
        left = self.sortList(head)
        right = self.sortList(mid)
        # Merge sorted halves
        return self.merge(left, right)

    def getMid(self, head: ListNode) -> ListNode:
        # Fast‑slow pointer; prev tracks node before slow to cut list
        prev = None
        slow = fast = head
        while fast and fast.next:
            prev = slow
            slow = slow.next
            fast = fast.next.next
        # Cut the list
        prev.next = None
        return slow

    def merge(self, l1: ListNode, l2: ListNode) -> ListNode:
        dummy = tail = ListNode(0)
        while l1 and l2:
            if l1.val < l2.val:
                tail.next = l1
                l1 = l1.next
            else:
                tail.next = l2
                l2 = l2.next
            tail = tail.next
        tail.next = l1 if l1 else l2
        return dummy.next
