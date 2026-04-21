def sliding_window_statistics(arr, window_size):
    if window_size > len(arr):
        return "Window size cannot be larger than array size"

    prefix_sum = [0] * (len(arr) + 1)
    for i in range(len(arr)):
        prefix_sum[i + 1] = prefix_sum[i] + arr[i]

    window_sum = [0] * len(arr)
    for i in range(len(arr)):
        start = max(0, i - window_size + 1)
        window_sum[i] = prefix_sum[i + 1] - prefix_sum[start]

    min_val = [0] * len(arr)
    max_val = [0] * len(arr)
    for i in range(len(arr)):
        start = max(0, i - window_size + 1)
        min_val[i] = min(arr[start:i + 1])
        max_val[i] = max(arr[start:i + 1])

    return window_sum, min_val, max_val

# Test the function
arr = [1, 2, 3, 4, 5, 6, 7, 8, 9]
window_size = 3
result = sliding_window_statistics(arr, window_size)
print(result)
```

Kodda quyidagilar amalga oshirildi:

1. `prefix_sum` ro'yxati yaratildi, unda har bir elementni oldingi elementning qiymatiga qo'shildi.
2. `window_sum` ro'yxati yaratildi, unda har bir elementni oldingi elementning qiymatidan keyingi elementning qiymatini ayirildi.
3. `min_val` va `max_val` ro'yxatlari yaratildi, unda har bir elementni oldingi elementning qiymatidan keyingi elementning qiymatini topildi.
4. Natijalar qaytarildi.
