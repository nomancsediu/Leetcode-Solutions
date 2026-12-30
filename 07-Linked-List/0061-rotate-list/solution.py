class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def rotateRight(self, head: ListNode, k: int) -> ListNode:
        if not head or not head.next or k == 0:
            return head
        # 1) compute length and get tail
        length = 1
        tail = head
        while tail.next:
            tail = tail.next
            length += 1
        # 2) effective rotations
        k %= length
        if k == 0:
            return head
        # 3) make it circular
        tail.next = head
        # 4) find new tail: (length - k - 1) steps from head
        steps_to_new_tail = length - k - 1
        new_tail = head
        for _ in range(steps_to_new_tail):
            new_tail = new_tail.next
        # 5) break the circle
        new_head = new_tail.next
        new_tail.next = None
        return new_head
