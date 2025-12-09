data = [12, 45, 5, 67, 32, 66, 78, 10, 17, 9]

print("Data sebelum diurutkan:", data)

# Bubble Sort dari besar ke kecil
for i in range(len(data)):
    for j in range(0, len(data) - i - 1):
        if data[j] < data[j + 1]:  # Jika elemen kiri lebih kecil, tukar
            data[j], data[j + 1] = data[j + 1], data[j]

print("Data setelah diurutkan (besar ke kecil):", data)
