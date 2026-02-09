# --- 1. پیمایش اول سطح (BFS) ---
def Bfs(start, graph):
    queue = [start]
    visited = {start}
    order = []
    while queue:
        vertex = queue.pop(0)
        order.append(vertex)
        for ne in graph[vertex]:
            if ne not in visited:
                visited.add(ne)
                queue.append(ne)
    return order


# --- 2. پیمایش اول عمق (DFS) ---
def Dfs(start, graph, visited=None):
    if visited is None:
        visited = []
    if start not in visited:
        visited.append(start)
        for ne in graph[start]:
            Dfs(ne, graph, visited)
    return visited


# --- 3. مرتب‌سازی انتخابی (Selection Sort - Modified) ---
def Sort1(a):
    temp_a = list(a)
    n = len(temp_a)
    b = [0] * n
    for i in range(n):
        min_val = temp_a[0]
        k = 0
        for j in range(1, len(temp_a)):
            if temp_a[j] < min_val:
                min_val = temp_a[j]
                k = j
        b[i] = min_val
        temp_a[k] = float('inf')
    return b


# --- 4. مرتب‌سازی حبابی (Bubble Sort) ---
def Bubble(a):
    arr = list(a)
    n = len(arr)
    for i in range(n - 1):
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr


# --- 5. مرتب‌سازی ادغامی (Merge Sort) ---
def merge_sort(a):
    if len(a) > 1:
        mid = len(a) // 2
        L = a[:mid]
        R = a[mid:]

        merge_sort(L)  # فراخوانی بازگشتی برای نیمه چپ
        merge_sort(R)  # فراخوانی بازگشتی برای نیمه راست

        i = j = k = 0
        # مقایسه و ترکیب دو نیمه
        while i < len(L) and j < len(R):
            if L[i] < R[j]:
                a[k] = L[i]
                i += 1
            else:
                a[k] = R[j]
                j += 1
            k += 1

        # اضافه کردن عناصر باقی‌مانده (بسیار مهم)
        while i < len(L):
            a[k] = L[i]
            i += 1
            k += 1
        while j < len(R):
            a[k] = R[j]
            j += 1
            k += 1


# --- 6. مرتب‌سازی سریع (Quick Sort) ---
def partition(a, low, high):
    pivot = a[high]
    i = low - 1
    for j in range(low, high):
        if a[j] < pivot:
            i += 1
            a[i], a[j] = a[j], a[i]
    a[i + 1], a[high] = a[high], a[i + 1]
    return i + 1


def Quick(a, low, high):
    if low < high:  # شرط توقف بازگشت
        Pi = partition(a, low, high)
        Quick(a, low, Pi - 1)
        Quick(a, Pi + 1, high)


# --- بخش اصلی برای تست (Main) ---
if __name__ == "__main__":
    # تعریف گراف
    my_graph = {
        'A': ['B', 'C'],
        'B': ['A', 'D', 'E'],
        'C': ['A', 'F'],
        'D': ['B'],
        'E': ['B', 'F'],
        'F': ['C', 'E']
    }

    print("=== تست الگوریتم‌های گراف ===")
    print(f"پیمایش BFS: {Bfs('A', my_graph)}")
    print(f"پیمایش DFS: {Dfs('A', my_graph)}")

    # لیست تست
    test_list = [64, 34, 25, 12, 22, 11, 90]
    print("\n=== تست الگوریتم‌های مرتب‌سازی ===")
    print(f"لیست اولیه: {test_list}")

    print(f"مرتب‌سازی Sort1: {Sort1(test_list)}")
    print(f"مرتب‌سازی حبابی: {Bubble(test_list)}")

    # تست Merge Sort (تغییر روی خود لیست)
    list_m = list(test_list)
    merge_sort(list_m)
    print(f"مرتب‌سازی ادغامی: {list_m}")

    # تست Quick Sort (تغییر روی خود لیست)
    list_q = list(test_list)
    Quick(list_q, 0, len(list_q) - 1)
    print(f"مرتب‌سازی سریع: {list_q}")