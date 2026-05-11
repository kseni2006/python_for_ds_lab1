import numpy as np

# 1. Створюємо двовимірний масив 3x3 з випадкових цілих чисел від 1 до 100
matrix = np.random.randint(1, 101, size=(3, 3))
print("1. Початковий масив 3x3:\n", matrix)

# 2. Обчислюємо суму всіх елементів масиву
total_sum = np.sum(matrix)
print("\n2. Сума всіх елементів:", total_sum)

# 3. Знаходимо максимальне та мінімальне значення, а також їхні індекси
max_val = np.max(matrix)
min_val = np.min(matrix)

max_idx = np.unravel_index(np.argmax(matrix), matrix.shape)
min_idx = np.unravel_index(np.argmin(matrix), matrix.shape)

print(f"\n3. Максимальне значення: {max_val}, індекс (рядок, стовпець): {max_idx}")
print(f"   Мінімальне значення: {min_val}, індекс (рядок, стовпець): {min_idx}")

# 4. Відсортовуємо масив по кожному рядку (зліва направо за зростанням)
sorted_matrix = np.sort(matrix, axis=1)
print("\n4. Відсортований по рядках масив:\n", sorted_matrix)