def Multiply_All(self):
        if self.front == -1:
            print("Queue is empty")
            return None

        result = 1
        i = self.front
        while True:
            if self.list[i] is not None:
                result *= self.list[i]
            if i == self.rear:
                break
            i = (i + 1) % len(self.list)
        return result
print("\nMultiply all elements:")
print("Result =", q.Multiply_All())


def Sum_Invalid(self):
        if self.front == -1:
            total = 0
            for x in self.list:
                if x is not None:
                    total += x
            return total

        total = 0
        n = len(self.list)

        for i in range(n):
            if self.front <= self.rear:
                in_valid_range = (self.front <= i <= self.rear)
            else:
                in_valid_range = (i >= self.front or i <= self.rear)

            if not in_valid_range and self.list[i] is not None:
                total += self.list[i]

        return total

print("\nSum of invalid elements:")
print("Result =", q.Sum_Invalid())