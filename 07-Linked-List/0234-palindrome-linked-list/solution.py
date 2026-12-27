class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def isPalindrome(self, head: ListNode) -> bool:
        if not head or not head.next:
            return True
        # Find middle (slow will point to start of second half)
        slow, fast = head, head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        # Reverse second half
        prev = None
        curr = slow
        while curr:
            nxt = curr.next
            curr.next = prev
            prev = curr
            curr = nxt
        # prev is head of reversed second half
        first, second = head, prev
        result = True
        while second:
            if first.val != second.val:
                result = False
                break
            first = first.next
            second = second.next
        # Restore the list (reverse again)
        curr = prev
        prev = None
        while curr:
            nxt = curr.next
            curr.next = prev
            prev = curr
            curr = nxt
        # No need to reconnect because we reversed exactly the segment we altered
        return result
