"""
=========================================
Task 7 - Functions
=========================================

Using the following data:

expenses = [
    {"category": "Food and Beverage", "amount": 50000},
    {"category": "Transportation", "amount": 20000},
    {"category": "Entertainment", "amount": 100000},
]

Refactor your code by creating the following functions.

Required functions:

- show_expenses(expenses)
- calculate_total(expenses)
- highest_expense(expenses)

Call all functions in your program and display their outputs.
"""

expenses = [
    {"category": "Food and Beverage", "amount": 50000},
    {"category": "Transportation", "amount": 20000},
    {"category": "Entertainment", "amount": 100000},
]

# Write your solution below


# 1. Fungsi untuk menampilkan seluruh daftar pengeluaran dalam format tabel (dari logika Task 3)
def show_expenses(expenses):
    # Mencetak header tabel dengan perataan kiri (<4 dan <26)
    print(f"{'No':<4}{'Category':<26}{'Amount'}\n")

    # Variabel penghitung nomor urut mulai dari 1
    no = 1

    # Melakukan perulangan untuk setiap dictionary pengeluaran di dalam list expenses
    for expense in expenses:
        print(f"{no:<4}{expense['category']:<26}{expense['amount']}")
        no += 1


# 2. Fungsi untuk menghitung dan mengembalikan (return) total nominal pengeluaran (dari logika Task 4)
def calculate_total(expenses):
    # Variabel penampung total dimulai dari 0
    total = 0

    # Menjumlahkan nilai "amount" dari setiap item di dalam list expenses
    for expense in expenses:
        total += expense["amount"]

    # Mengembalikan hasil akhir penjumlahan agar bisa disimpan atau dicetak di luar fungsi
    return total


# 3. Fungsi untuk mencari dan mengembalikan (return) dictionary pengeluaran terbesar (dari logika Task 5)
def highest_expense(expenses):
    # Menganggap item pertama (indeks 0) sebagai pengeluaran terbesar sementara
    highest = expenses[0]

    # Membandingkan nominal tiap item dengan nominal terbesar yang sedang tersimpan
    for expense in expenses:
        if expense["amount"] > highest["amount"]:
            highest = expense

    # Mengembalikan seluruh dictionary pengeluaran terbesar
    return highest


# --- Pemanggilan Ketiga Fungsi & Menampilkan Outputnya ---

# Memanggil fungsi pertama untuk mencetak tabel daftar pengeluaran
show_expenses(expenses)

# Memanggil fungsi kedua, menyimpan hasil kembaliannya ke variabel total, lalu mencetaknya
total = calculate_total(expenses)
print(f"\nTotal Expense: Rp{total}")

# Memanggil fungsi ketiga, menyimpan dictionary hasilnya ke variabel top_expense, lalu mencetaknya
top_expense = highest_expense(expenses)
print("\nHighest Expense\n")
print(f"Category : {top_expense['category']}")
print(f"Amount   : Rp{top_expense['amount']}")