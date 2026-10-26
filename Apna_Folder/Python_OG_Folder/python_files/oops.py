# class Node:
#     def __init__(self,value):
#         self.value = int(value)
#         self.next = None
        

# class SinglyLinkedList:
#     def __init__(self,value = None):
#         self.head = Node(value)
#         self.tail = Node(value)
#         self.size = 0
        

#     def __str__(self):
#         return f"SinglyLinkedList(size={self.size})"


# # my_ll = SinglyLinkedList()
# # print(my_ll.head)
# # print(my_ll.tail)
# # print(my_ll.head.value)
# # print(my_ll.head.next)
# # print(my_ll.tail.value)
# # print(my_ll.tail.next)
# my_ll2 = SinglyLinkedList(5)
# print(my_ll2)
# print(my_ll2.head)
# print(my_ll2.tail)
# print(my_ll2.head.value)
# print(my_ll2.head.next)
# print(my_ll2.tail.value)
# print(my_ll2.tail.next)

# ls = [3,3,5]
# print(ls)



class Node:
    def __init__(self,value):
        self.value = int(value)
        self.next = None
        

class SinglyLinkedList:
    def __init__(self,*value):
        if value:
            for ind,val in enumerate(value):
                if ind == 0:
                    new_node = Node(val)
                    self.head = new_node
                    self.tail = new_node
                    self.final_value = new_node.value
                else:
                    new_node = Node(val)
                    self.final_value = new_node.value
                    self.tail.next = new_node
                    self.tail = new_node
        else:
            self.head = None
            self.tail = None
            self.final_value = None
        self.size = len(value)

    def __len__(self):
        return self.size

    def insert(self,pos,value):
        if pos <= self.size:
            if pos == 0:
                new_node = Node(value)
                new_node.next = self.head
                self.head = new_node
            elif pos == self.size:
                new_node = Node(value)
                self.tail.next = new_node
                self.tail = new_node
            else:
                new_node = Node(value)
                node_obj = self.head
                for i in range(1,pos):
                    node_obj = node_obj.next
                new_node.next = node_obj.next
                node_obj.next = new_node
            my_ll.size = my_ll.size + 1
            return self
        else :
            raise IndexError
        
    def display(self):
        temp_node = self.head
        for i in range(self.size):
            print(temp_node.value)
            temp_node = temp_node.next

    def pop_left(self):
        if not self.size:
            raise Exception("It is empty LL.Cant pop left element")
        else:
            temp_node = self.head
            self.head = self.head.next
            temp_node.next = None
            if self.size == 1:
                self.tail = self.head
            self.size = self.size - 1
        return temp_node.value
    
    def reverse(self):
        if not self.size:
            raise Exception("It is empty LL.Cant reverse elements")
        prev_node = self.head
        current_node = self.head.next
        next_node = current_node.next
        while current_node.next != self.tail :
            current_node.next = prev_node
            prev_node = current_node
            current_node = next_node
            next_node = next_node.next
        current_node.next = prev_node
        self.tail.next = current_node
        self.tail = self.head
        self.head = next_node
        return self



my_ll = SinglyLinkedList(2,3,5,7,6,6,7,8)
try :
    print(my_ll.head.value)
    print(my_ll.tail.value)
except Exception:
    print("Empty List. No head or tail value")
print(my_ll.final_value)
print(my_ll.size)
print('Printing all LL elements')
my_ll.display()

try:   
    my_ll.insert(3,10)
except IndexError:
    print("Give Valid Index")

print('Printing all LL elements after insert')
my_ll.display()

try:   
    left_ele = my_ll.pop_left()
    print("Popped element :",left_ele)
    print(my_ll.head.value)
    print(my_ll.tail.value)
except Exception as e:
    print(e)

print('Printing all LL elements after Pop Left')
my_ll.display()
print('\n')
my_ll.reverse()
print(my_ll.head.value)
print(my_ll.tail.value)
print('Printing all LL elements after reverse')
my_ll.display()
print('\n')
print('Calling len func on LL')
print('\n')
print(len(my_ll))
