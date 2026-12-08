"""
=========================================
Task 6 - Search Expense
=========================================

Using the following data:

expenses = [
    {"category": "Food and Beverage", "amount": 50000},
    {"category": "Transportation", "amount": 20000},
    {"category": "Entertainment", "amount": 100000},
    {"category": "Food and Beverage", "amount": 30000},
]

Ask the user to enter a category.

Display all matching expenses.

Example:

Input:
Food and Beverage

Output:

Food and Beverage : Rp50000
Food and Beverage : Rp30000

If no expense is found, display:

Expense not found.
"""

expenses = [
    {"category": "Food and Beverage", "amount": 50000},
    {"category": "Transportation", "amount": 20000},
    {"category": "Entertainment", "amount": 100000},
    {"category": "Food and Beverage", "amount": 30000},
]

# Write your solution below

# Meminta input nama kategori yang ingin dicari dan menghapus spasi berlebih di awal/akhir
search_category = input("Enter category to search: ").strip()

# Variabel penanda (boolean flag) untuk mencatat apakah minimal ada satu data yang cocok (awalnya False)
found = False

# Melakukan perulangan untuk memeriksa setiap dictionary pengeluaran di dalam list expenses
for expense in expenses:
    # Membandingkan kategori item saat ini dengan kategori yang dicari user (case-insensitive dengan .lower())
    if expense["category"].lower() == search_category.lower():
        # Jika cocok, tampilkan kategori dan nominalnya sesuai format yang diminta soal
        print(f"{expense['category']} : Rp{expense['amount']}")
        # Ubah penanda found menjadi True karena minimal sudah ditemukan 1 data yang cocok
        found = True

# Setelah seluruh isi list selesai diperiksa, cek apakah found masih bernilai False (tidak ada yang cocok sama sekali)
if not found:
    # Tampilkan pesan tidak ditemukan sesuai instruksi soal
    print("Expense not found.")