"""
=========================================
Task 4 - Calculate Total Expense
=========================================

Using the following data:

expenses = [
    {"category": "Food and Beverage", "amount": 50000},
    {"category": "Transportation", "amount": 20000},
    {"category": "Entertainment", "amount": 100000},
]

Calculate the total amount of all expenses.

Expected output:

Total Expense: Rp170000
"""

expenses = [
    {"category": "Food and Beverage", "amount": 50000},
    {"category": "Transportation", "amount": 20000},
    {"category": "Entertainment", "amount": 100000},
]

# Write your solution below

# Membuat variabel penampung untuk menyimpan hasil penjumlahan total, dimulai dari 0
total_expense = 0

# Melakukan perulangan untuk mengambil setiap dictionary di dalam list expenses satu per satu
for expense in expenses:
    # Mengambil nilai nominal ("amount") lalu menambahkannya ke total_expense menggunakan operator +=
    total_expense += expense["amount"]

# Menampilkan total pengeluaran sesuai format yang diminta soal menggunakan f-string
print(f"Total Expense: Rp{total_expense}")