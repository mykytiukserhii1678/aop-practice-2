def bubble_sort(arr):
    n = len(arr)
    for i in range(n - 1):
        for j in range(n - 1 - i):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr


def binary_search(arr, target):
    low, high = 0, len(arr) - 1
    while low <= high:
        mid = low + (high - low) // 2
        if arr[mid] == target:
            return mid
        if arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1


def bfs(graph, start):
    visited = {start}
    queue = [start]
    order = []
    while queue:
        node = queue.pop(0)
        order.append(node)
        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)
    return order


def task1():
    numbers = [34, 10, 98, 20, 76]
    sorted_numbers = bubble_sort(numbers)
    print(f"Завдання 1: {sorted_numbers}")
    return sorted_numbers


def task2(sorted_numbers):
    index_76 = binary_search(sorted_numbers, 76)
    index_50 = binary_search(sorted_numbers, 50)
    print(f"Завдання 2: індекс 76 => {index_76}; індекс 50 => {index_50}")


def task3():
    graph = {
        'A': ['B', 'C'],
        'B': ['D', 'E'],
        'C': ['F'],
        'D': [],
        'E': ['F'],
        'F': []
    }
    print(f"Завдання 3: {bfs(graph, 'A')}")


if __name__ == "__main__":
    result = task1()
    task2(result)
    task3()