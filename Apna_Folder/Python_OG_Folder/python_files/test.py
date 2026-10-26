class Node:
    def __init__(self,value):
        self.value = value
        self.next = None


class LinkedList:
    def __init__(self,value):
        new_node = Node(value)
        self.head  = new_node
        self.tail = new_node
        self.length = 1

    def append(self,value):
        new_node = Node(value)
        self.tail.next = new_node
        self.tail = new_node

    def get_value(self,index):
        i= 0
        temp = self.head
        while  i < index:
            temp = temp.next 
            i += 1
        print(temp.value)

    def set_value(self,index,value):
        if index >= 0:
            temp = self.head
            for i in range(index):
                temp = temp.next
            temp.value = value
        else : 
            return None




        

    def pop(self):
        temp = self.head
        pre = temp
        temp = temp.next
        while temp.next is not None:
            pre = temp
            temp = temp.next
        pre.next = None
        self.tail = pre
        return temp.value
    
    def prepend(self,value):
        new_node = Node(value)
        new_node.next = self.head
        self.head = new_node

    def printList(self):
        temp = self.head
        while temp is not None:
            print (temp.value)
            temp = temp.next

    def reverse(self):
        temp = self.head
        self.head = self.tail
        self.tail = temp
        after = temp.next
        before = None
        while after is not None:
            after = temp.next
            temp.next = before
            before = temp
            temp = after



my_linked_list = LinkedList(4)
#print(my_linked_list.tail.value)
my_linked_list.append(5)
my_linked_list.append(6)
my_linked_list.append(7)
my_linked_list.set_value(2,9)
my_linked_list.reverse()
my_linked_list.printList()
'''
my_linked_list.get_value(2)


pop_item = my_linked_list.pop()
print (pop_item)
pop_item = my_linked_list.pop()
print (pop_item,"\n")
my_linked_list.prepend(10)
my_linked_list.printList()
'''