class ListNode:
    def __init__(self, val):
        self.val = val
        self.next = None


def build_list(values):
    dummy = tail = ListNode(0)
    for v in values:
        tail.next = ListNode(v)
        tail = tail.next
    return dummy.next


def rotate(head, k):
    if not head or not head.next:
        return head
    n, tail = 1, head
    while tail.next:
        tail = tail.next
        n += 1
    k %= n
    if k == 0:
        return head
    pivot = head
    for _ in range(k - 1):
        pivot = pivot.next
    new_head = pivot.next
    pivot.next = None
    tail.next = head
    return new_head


head = build_list(input().split())
k = int(input())
head = rotate(head, k)

out = []
while head:
    out.append(str(head.val))
    head = head.next
print("->".join(out))
