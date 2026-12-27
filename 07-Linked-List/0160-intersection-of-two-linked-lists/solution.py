class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def getIntersectionNode(self, headA: ListNode, headB: ListNode) -> ListNode:
        # Edge case: if either list is empty, no intersection
        if not headA or not headB:
            return None
        pA, pB = headA, headB
        # After at most 2 passes, pointers either meet at intersection or both become None
        while pA is not pB:
            pA = pA.next if pA else headB
            pB = pB.next if pB else headA
        return pA
