def Bfs(start, graph):
    queue = [start]
    visited = {start}
    order = [] # برای ذخیره ترتیب پیمایش
    while queue:
        vertex = queue.pop(0)
        order.append(vertex)
        for ne in graph[vertex]:
            if ne not in visited:
                visited.add(ne)
                queue.append(ne)
    return order

# --- تابع جستجوی اول عمق ---
def Dfs(start, graph, visited=None):
    if visited is None:
        visited = []
    visited.append(start)
    for ne in graph[start]:
        if ne not in visited:
            Dfs(ne, graph, visited)
    return visited

# --- تابع مرتب‌سازی انتخابی (اصلاح شده) ---
def Sort1(a):
    temp_a = list(a) # کپی برای اینکه لیست اصلی خراب نشه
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

# --- تابع مرتب‌سازی حبابی ---
def Bubble(a):
    arr = list(a)
    n = len(arr)
    for i in range(n - 1):
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr

# --- بخش اصلی (Main) ---
if __name__ == "__main__":
    # تعریف یک گراف نمونه (مجاورت)
    my_graph = {
        'A': ['B', 'C'],
        'B': ['A', 'D', 'E'],
        'C': ['A', 'F'],
        'D': ['B'],
        'E': ['B', 'F'],
        'F': ['C', 'E']
    }

    # تست گراف
    print("--- تست الگوریتم‌های گراف ---")
    print(f"BFS (شروع از A): {Bfs('A', my_graph)}")
    print(f"DFS (شروع از A): {Dfs('A', my_graph)}")

    # تست مرتب‌سازی
    my_list = [64, 34, 25, 12, 22, 11, 90]
    print("\n--- تست الگوریتم‌های مرتب‌سازی ---")
    print(f"لیست اصلی: {my_list}")
    print(f"Sort1 (انتخابی): {Sort1(my_list)}")
    print(f"Bubble Sort: {Bubble(my_list)}")