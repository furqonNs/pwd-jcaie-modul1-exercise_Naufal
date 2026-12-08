"""
=========================================
Task 2 - Record Expenses
=========================================

Create a program that asks the user to enter
5 expenses.

Each expense consists of:

- Category
- Amount

Store all expenses inside a list of dictionaries.

Example:

expenses = [
    {
        "category": "Food and Beverage",
        "amount": 50000
    }
]
"""

# Write your solution below

# Membuat list kosong untuk menampung seluruh data pengeluaran (berisi kumpulan dictionary)
expenses = []

# Menggunakan perulangan for dengan range(5) untuk meminta input tepat sebanyak 5 kali (indeks 0 sampai 4)
for i in range(5):
    # Menampilkan nomor urut pengeluaran yang sedang diisi (i + 1 agar mulai dari 1, bukan 0)
    print(f"\n--- Expense {i + 1} ---")

    # Meminta input kategori pengeluaran dan menghapus spasi berlebih di awal/akhir
    category = input("Enter category: ").strip()

    # Meminta input nominal pengeluaran lalu mengubahnya dari string (str) menjadi angka bulat (int)
    amount = int(input("Enter amount: "))

    # Membungkus data kategori dan nominal ke dalam satu dictionary dengan key "category" dan "amount"
    expense_item = {
        "category": category,
        "amount": amount,
    }

    # Menambahkan dictionary pengeluaran tersebut ke dalam list expenses menggunakan .append()
    expenses.append(expense_item)

# Setelah ke-5 data selesai dimasukkan, tampilkan seluruh isi list expenses
print("\nRecorded Expenses:")
print(expenses)