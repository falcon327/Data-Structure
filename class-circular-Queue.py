class C_Queue:
    def __init__(self, max=100):
        self.list = [] * max
        self.rear = -1
        self.front = -1

    # method insert
    def insert(self, x):
        # check ful
        if (self.rear + 1) % len(self.list) == self.front:
            print("Queue is full")
            return
        # check empty
        if self.front == -1:
            self.front = 0
            self.rear = 0
            self.list[0] = x
            return
        # normal
        self.rear = (self.rear + 1) % len(self.list)
        self.list[self.rear] = x

    #  method delete
    def Del(self):
        # check empty
        if self.front == -1:
            print("Queue is empty")
            return
        # one item
        if self.front == self.rear:
            k = self.list[self.front]
            self.front = -1
            self.rear = -1
            return k
        # normal
        k = self.list[self.front]
        self.front = (self.front + 1) % len(self.list)

        # is-full

    def is_full(self):
        return (self.rear + 1) % len(self.list) == self.front

    # is-empty
    def is_empty(self):
        return self.front == -1

    #  show-valid در جهت عقربه های ساعت
    # def Show_Valid (self) :
    #     if self.rear >= self.front :
    #         for i  in range (self.front , self.rear + 1) :
    #             print(self.list[i])
    #     else :
    #         for i in range (self.front , len(self.list)) :
    #             print(self.list[i])
    #         for i in range (self.rear + 1) :
    #             print(self.list[i])

    # تک حلقه ای
    def Show_Val(self):
        i = self.front
        print(self.list[i])
        while i != self.rear:
            i = (i + 1) % len(self.list)
            print(self.list[i])

    # show-invalid خلاف جهت عقربه های ساعت
    def Show_invalid(self):
        i = (self.rear + 1) % len(self.list)
        while i != self.front:
            print(self.list[i])
            i = (i + 1) % len(self.list)

    # find
    def Find(self, x):
        i = self.front
        if self.list[i] == x:
            return i
        while i != self.rear:
            i = (i + 1) % len(self.list)
            if self.list[i] == x:
                return i



    # replace
    def Replace(self, x, y):
        i = self.front
        if self.list[i] == x:
            self.list[i] = y
        while i != self.rear:
            i = (i + 1) % len(self.list)
            if self.list[i] == x:
                self.list[i] = y
if __name__ == "__main__":
    q = C_Queue(5)

    q.insert(10)
    q.insert(20)
    q.insert(30)
    q.insert(40)
    q.Show_Val()

    print("Deleted:", q.Del())
    print("Deleted:", q.Del())
    q.Show_Val()

    q.insert(50)
    q.insert(60)
    q.Show_Val()

    print("\nFind 30:")
    q.Find(30)

    print("\nReplace 30 with 99:")
    q.Replace(30, 99)
    q.Show_Val()

    print()

    print("\nShow reverse (invalid direction):")
    q.Show_invalid()
