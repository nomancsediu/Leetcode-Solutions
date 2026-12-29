class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def swapPairs(self, head: ListNode) -> ListNode:
        dummy = ListNode(0)
        dummy.next = head
        prev = dummy
        while prev.next and prev.next.next:
            first = prev.next
            second = first.next
            # rewire the pair
            prev.next = second
            first.next = second.next
            second.next = first
            # move prev to the end of the swapped pair
            prev = first
        return dummy.next
