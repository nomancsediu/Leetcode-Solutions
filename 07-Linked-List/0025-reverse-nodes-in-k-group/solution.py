class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def reverseKGroup(self, head: ListNode, k: int) -> ListNode:
        # dummy simplifies edge cases
        dummy = ListNode(0)
        dummy.next = head
        group_prev = dummy
        while True:
            # find the kth node from group_prev
            kth = group_prev
            for _ in range(k):
                kth = kth.next
                if not kth:
                    return dummy.next
            group_next = kth.next
            # reverse the group
            prev, cur = kth.next, group_prev.next
            while cur != group_next:
                nxt = cur.next
                cur.next = prev
                prev = cur
                cur = nxt
            # reconnect reversed group
            tmp = group_prev.next  # new tail after reversal
            group_prev.next = kth
            group_prev = tmp
        # unreachable
