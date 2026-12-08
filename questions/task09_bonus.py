"""
=========================================
Bonus Task - Expense Tracker Application
=========================================

Congratulations!

Now it's time to combine everything you've learned.

Create a complete Expense Tracker application using the
functions you implemented in the previous tasks.

Your application should display the following menu:

========== Expense Tracker ==========

1. Add Expense
2. View Expenses
3. Calculate Total Expense
4. Search Expense
5. Save Expenses
6. Exit

Choose:

-----------------------------------------

Requirements

1. Store all expenses in a list.
2. Implement the following functions:

- add_expense(expenses)
- show_expenses(expenses)
- calculate_total(expenses)
- search_expense(expenses)
- save_expenses(expenses)

3. Use a loop so the menu keeps appearing until the user
   chooses Exit.

4. Call the appropriate function based on the user's menu choice.

5. Validate the expense category using the following options:

- Food and Beverage
- Transportation
- Payment and Installation
- Entertainment
- Others

6. Save all expenses to:

data/expenses.txt

-----------------------------------------

Example

========== Expense Tracker ==========

1. Add Expense
2. View Expenses
3. Calculate Total Expense
4. Search Expense
5. Save Expenses
6. Exit

Choose: 1

Category: Food and Beverage
Amount: 50000

Expense added successfully!

-----------------------------------------

This task combines all concepts from Week 1:

✓ Variables
✓ Data Types
✓ Collections
✓ Conditional Statements
✓ Loops
✓ Functions
✓ File Handling
"""

# Daftar kategori valid dari Task 1 (disimpan sebagai konstanta list agar bisa dipakai oleh fungsi)
VALID_CATEGORIES = [
    "Food and Beverage",
    "Transportation",
    "Payment and Installation",
    "Entertainment",
    "Others",
]


# 1. Fungsi untuk menambah pengeluaran baru dengan validasi kategori (gabungan Task 1 & Task 2)
def add_expense(expenses):
    # Meminta input kategori dari user dan menghapus spasi berlebih di awal/akhir
    category = input("\nCategory: ").strip()

    # Mengecek apakah kategori termasuk dalam daftar VALID_CATEGORIES
    if category not in VALID_CATEGORIES:
        print("Invalid category!")
        return  # Keluar dari fungsi lebih awal jika kategori tidak valid

    # Meminta input nominal pengeluaran dan mengubahnya menjadi angka bulat (int)
    amount = int(input("Amount: "))

    # Membungkus data ke dalam dictionary lalu menambahkannya ke list expenses
    expenses.append({
        "category": category,
        "amount": amount,
    })

    # Menampilkan konfirmasi keberhasilan sesuai contoh soal
    print("\nExpense added successfully!")


# 2. Fungsi untuk menampilkan seluruh daftar pengeluaran dalam format tabel (dari Task 3 & Task 7)
def show_expenses(expenses):
    # Mengecek apakah list expenses masih kosong
    if not expenses:
        print("\nNo expenses recorded yet.")
        return

    # Mencetak header tabel dengan perataan kiri (<4 dan <26)
    print(f"\n{'No':<4}{'Category':<26}{'Amount'}\n")

    # Variabel penghitung nomor urut mulai dari 1
    no = 1

    # Melakukan perulangan untuk setiap dictionary di dalam list expenses
    for expense in expenses:
        print(f"{no:<4}{expense['category']:<26}{expense['amount']}")
        no += 1


# 3. Fungsi untuk menghitung dan menampilkan total pengeluaran (dari Task 4 & Task 7)
def calculate_total(expenses):
    # Variabel penampung hasil penjumlahan dimulai dari 0
    total = 0

    # Menjumlahkan nilai "amount" dari setiap item di dalam list expenses
    for expense in expenses:
        total += expense["amount"]

    # Menampilkan total pengeluaran sesuai format standar
    print(f"\nTotal Expense: Rp{total}")


# 4. Fungsi untuk mencari pengeluaran berdasarkan kategori (dari Task 6)
def search_expense(expenses):
    # Meminta input kategori yang dicari dan membersihkan spasi berlebih
    search_category = input("\nEnter category to search: ").strip()

    # Penanda apakah ada minimal satu data yang cocok
    found = False

    print()  # Baris kosong pemisah agar output rapi
    for expense in expenses:
        # Pencocokan tidak case-sensitive menggunakan .lower()
        if expense["category"].lower() == search_category.lower():
            print(f"{expense['category']} : Rp{expense['amount']}")
            found = True

    # Jika tidak ada satu pun yang cocok setelah loop selesai
    if not found:
        print("Expense not found.")


# 5. Fungsi untuk menyimpan seluruh daftar pengeluaran ke file data/expenses.txt (dari Task 8)
def save_expenses(expenses):
    # Membuka file data/expenses.txt dengan mode "w" (write) dan encoding utf-8
    with open("data/expenses.txt", "w", encoding="utf-8") as file:
        for expense in expenses:
            # Menulis setiap data dengan format "category,amount" diikuti baris baru (\n)
            file.write(f"{expense['category']},{expense['amount']}\n")

    # Menampilkan konfirmasi berhasil disimpan
    print("\nExpenses successfully saved.")


# --- Program Utama (Main Menu Loop) ---

# Membuat list kosong untuk menyimpan seluruh data pengeluaran selama aplikasi berjalan
expenses = []

# Perulangan tak terbatas (while True) agar menu terus muncul sampai user memilih opsi 6 (Exit)
while True:
    print("\n========== Expense Tracker ==========\n")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Calculate Total Expense")
    print("4. Search Expense")
    print("5. Save Expenses")
    print("6. Exit\n")

    # Meminta pilihan menu dari user
    choice = input("Choose: ").strip()

    # Percabangan if-elif-else untuk memanggil fungsi yang sesuai dengan pilihan menu
    if choice == "1":
        add_expense(expenses)
    elif choice == "2":
        show_expenses(expenses)
    elif choice == "3":
        calculate_total(expenses)
    elif choice == "4":
        search_expense(expenses)
    elif choice == "5":
        save_expenses(expenses)
    elif choice == "6":
        print("\nExiting Expense Tracker. Goodbye!")
        break  # Menghentikan perulangan while True dan keluar dari aplikasi
    else:
        print("\nInvalid choice! Please select 1-6.")