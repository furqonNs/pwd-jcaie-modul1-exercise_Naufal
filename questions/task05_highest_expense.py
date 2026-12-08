"""
=========================================
Task 5 - Highest Expense
=========================================

Using the following data:

expenses = [
    {"category": "Food and Beverage", "amount": 50000},
    {"category": "Transportation", "amount": 20000},
    {"category": "Entertainment", "amount": 100000},
]

Find the expense with the highest amount.

Expected output:

Highest Expense

Category : Entertainment
Amount   : Rp100000
"""

expenses = [
    {"category": "Food and Beverage", "amount": 50000},
    {"category": "Transportation", "amount": 20000},
    {"category": "Entertainment", "amount": 100000},
]

# Write your solution below

# Menganggap item pertama (indeks 0) di dalam list expenses sebagai pengeluaran tertinggi sementara
highest_expense = expenses[0]

# Melakukan perulangan untuk mengecek setiap dictionary pengeluaran di dalam list expenses
for expense in expenses:
    # Membandingkan nominal item saat ini dengan nominal tertinggi yang sedang tersimpan
    if expense["amount"] > highest_expense["amount"]:
        # Jika nominal saat ini lebih besar, perbarui highest_expense dengan dictionary item ini
        highest_expense = expense

# Menampilkan hasil pengeluaran tertinggi sesuai format yang diminta soal
print("Highest Expense\n")
print(f"Category : {highest_expense['category']}")
print(f"Amount   : Rp{highest_expense['amount']}")