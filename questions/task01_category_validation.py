"""
=========================================
Task 1 - Expense Category Validation
=========================================

Create a program that asks the user to enter
an expense category.

Valid categories:

- Food and Beverage
- Transportation
- Payment and Installation
- Entertainment
- Others

If the category is valid, display:

Category accepted.

Otherwise display:

Invalid category!
"""

# Write your solution below
# Menyimpan daftar kategori yang valid ke dalam struktur data list (lebih rapi daripada memakai banyak 'or')
VALID_CATEGORIES = [
    "Food and Beverage",
    "Transportation",
    "Payment and Installation",
    "Entertainment",
    "Others",
]

# Meminta input kategori dari user (tipe str), lalu menghapus spasi berlebih di awal/akhir dengan .strip()
category = input("Enter expense category: ").strip()

# Mengecek apakah input user ada di dalam list VALID_CATEGORIES (bersifat case-sensitive: huruf besar/kecil harus persis)
if category in VALID_CATEGORIES:
    # Jika cocok (True), tampilkan pesan kategori diterima
    print("Category accepted.")
else:
    # Jika tidak ditemukan di list (False), tampilkan pesan kategori tidak valid
    print("Invalid category!")