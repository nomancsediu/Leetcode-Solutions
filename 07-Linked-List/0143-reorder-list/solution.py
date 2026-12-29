class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def reorderList(self, head: ListNode) -> None:
        if not head or not head.next:
            return
        # 1. Find middle (slow will point to middle for odd, first of second half for even)
        slow, fast = head, head
        while fast.next and fast.next.next:
            slow = slow.next
            fast = fast.next.next
        # 2. Split and reverse second half
        second = slow.next
        slow.next = None  # break the list
        prev = None
        while second:
            nxt = second.next
            second.next = prev
            prev = second
            second = nxt
        second = prev  # head of reversed second half
        # 3. Merge first and reversed second alternately
        first = head
        while second:
            # store next pointers
            tmp1, tmp2 = first.next, second.next
            first.next = second
            second.next = tmp1
            # move forward
            first, second = tmp1, tmp2
