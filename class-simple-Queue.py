# fifo
class Queue :
    def __init__(self,max=100) :
        self.list = [None] * max
        self.front = -1
        self.rear = -1 
    # -1 نشانه خالی بودن
    
    # method insert
    def insert (self,x) :
        # پر بودن صف
        if self.rear >= len(self.list) -1:#?
            print('Queue is full')
            return
        # خالی بودن صف
        if self.front == -1 : #or self.rear==-1
            self.front = 0
            self.rear = 0
            self.list[0] = x
            return
        # normalحالت معمولی
        self.rear += 1
        self.list[self.rear] = x
    
    # method del
    def Del(self) :
        # empty
        if self.front == -1 :
            print('Queue is empty')
            return
        # one item تک عضوی
        if self.front == self.rear :
            k = self.list[self.front]
            self.front = -1
            self.rear = -1
            return k
        # normalحالت معمولی
        k = self.list[self.front]
        self.front += 1
        return k
    
    # نمایش صف
    def show(self):
        if self.front == -1 or self.front > self.rear:
            print('Queue is empty')
        else:
            print(self.list[self.front:self.rear + 1])

if __name__ == "__main__":
    q = Queue(5)
    q.insert(15)
    q.insert(22)
    q.insert(35)
    q.insert(40)
    q.show()

    print("Deleted:", q.Del())
    print("Deleted:", q.Del())
    q.show()

    q.insert(50)
    q.insert(60)
    q.show()

    # مشکل پر شدن مجازی دارد
