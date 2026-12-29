class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def oddEvenList(self, head: ListNode) -> ListNode:
        # Edge cases: empty list or single node
        if not head or not head.next:
            return head
        # Initialize pointers for odd and even sub‑lists
        odd = head
        even = head.next
        even_head = even  # remember start of even list
        # Rewire nodes until we reach the end of either sub‑list
        while even and even.next:
            odd.next = even.next   # next odd node
            odd = odd.next         # move odd pointer
            even.next = odd.next   # next even node
            even = even.next       # move even pointer
        # Append even list after odd list
        odd.next = even_head
        return head
