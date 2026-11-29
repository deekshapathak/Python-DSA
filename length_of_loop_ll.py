# lemngth of cycle in ll

class ListNode:
    def __init__(self,val=0):
        self.val=val
        self.next=None


class Soluation:
    def countcycleLength(self,head):
        slow = head
        fast =head

        while fast is not None and fast.next is not None:
            slow = slow.next
            fast = fast.next.next

            if slow == fast :

                slow=slow.next
                count = 1

                while slow !=fast:
                    slow=slow.next
                    count+=1
                return count

        return 0



# linked list

head = ListNode(5)
head.next = ListNode(9)
head.next.next = ListNode(1)
head.next.next.next = ListNode(7)
head.next.next.next.next = ListNode(6)
head.next.next.next.next.next = ListNode(1)
head.next.next.next.next.next.next = ListNode(9)
head.next.next.next.next.next.next.next = ListNode(2)
head.next.next.next.next.next.next.next.next = ListNode(8)


head.next.next.next.next.next.next.next.next.next = head.next.next


obj = Soluation()
result = obj.countcycleLength(head)

# print the output

print("cycle lenght",result)
