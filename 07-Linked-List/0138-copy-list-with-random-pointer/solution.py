class Node:
    def __init__(self, val: int, next: 'Node'=None, random: 'Node'=None):
        self.val = val
        self.next = next
        self.random = random

class Solution:
    def copyRandomList(self, head: 'Node') -> 'Node':
        if not head:
            return None
        # First pass: copy each node and store mapping
        old_to_new = {}
        cur = head
        while cur:
            old_to_new[cur] = Node(cur.val)
            cur = cur.next
        # Second pass: assign next and random pointers
        cur = head
        while cur:
            copy_node = old_to_new[cur]
            copy_node.next = old_to_new.get(cur.next)
            copy_node.random = old_to_new.get(cur.random)
            cur = cur.next
        return old_to_new[head]
