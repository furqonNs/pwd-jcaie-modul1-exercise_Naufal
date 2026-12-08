"""
=========================================
Task 8 - Save Expenses to File
=========================================

Using the following data:

expenses = [
    {"category": "Food and Beverage", "amount": 50000},
    {"category": "Transportation", "amount": 20000},
    {"category": "Entertainment", "amount": 100000},
]

Save all expenses into the following file:

data/expenses.txt

One expense per line.

Example file content:

Food and Beverage,50000
Transportation,20000
Entertainment,100000

After saving the data, display:

Expenses successfully saved.
"""

expenses = [
    {"category": "Food and Beverage", "amount": 50000},
    {"category": "Transportation", "amount": 20000},
    {"category": "Entertainment", "amount": 100000},
]

# Write your solution below

# Membuka file "data/expenses.txt" dengan mode "w" (write / tulis baru) dan encoding utf-8
# Menggunakan 'with' agar file otomatis ditutup dengan aman setelah selesai ditulis
with open("data/expenses.txt", "w", encoding="utf-8") as file:
    # Melakukan perulangan untuk mengambil setiap dictionary pengeluaran di dalam list expenses
    for expense in expenses:
        # Menulis satu baris berformat "category,amount" diikuti "\n" (enter) agar tiap data berada di baris baru
        file.write(f"{expense['category']},{expense['amount']}\n")

# Menampilkan pesan konfirmasi setelah proses penyimpanan ke file selesai
print("Expenses successfully saved.")