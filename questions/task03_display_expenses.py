"""
=========================================
Task 3 - Display Expenses
=========================================

Using the following data:

expenses = [
    {"category": "Food and Beverage", "amount": 50000},
    {"category": "Transportation", "amount": 20000},
    {"category": "Entertainment", "amount": 100000},
]

Display all expenses in a readable format.

Expected output:

No  Category                  Amount

1   Food and Beverage         50000
2   Transportation            20000
3   Entertainment            100000
"""

expenses = [
    {"category": "Food and Beverage", "amount": 50000},
    {"category": "Transportation", "amount": 20000},
    {"category": "Entertainment", "amount": 100000},
]

# Write your solution below

# Mencetak header tabel dengan perataan lebar kolom (<4 = rata kiri lebar 4, <26 = rata kiri lebar 26)
print(f"{'No':<4}{'Category':<26}{'Amount'}\n")

# Melakukan perulangan dengan enumerate(..., start=1) agar mendapatkan nomor urut mulai dari 1 sekaligus isi tiap dictionary
for index, expense in enumerate(expenses, start=1):
    # Mengambil nilai kategori dan nominal dari dictionary saat ini berdasarkan key-nya
    category = expense["category"]
    amount = expense["amount"]

    # Mencetak satu baris data dengan lebar kolom yang sama persis dengan header agar lurus ke bawah
    print(f"{index:<4}{category:<26}{amount}")