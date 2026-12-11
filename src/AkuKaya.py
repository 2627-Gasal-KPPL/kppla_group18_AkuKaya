import sys
from datetime import date

# ---------------------------------------------------------------------------
# Konstanta
# ---------------------------------------------------------------------------

# Batas atas jumlah supaya input yang tidak masuk akal ditolak (edge case).
MAX_AMOUNT = 1_000_000_000

HELP_TEXT = """Available commands:
  add <amount> <category> [note]   Add an expense (add 15000 food lunch)
  list                             Show all expenses
  total                            Show the total of all expenses
  search <category>                Show expenses in one category (search food)
  help                             Show this help
  exit                             Close AkuKaya"""


# ---------------------------------------------------------------------------
# Fungsi bantu: tampilan
# ---------------------------------------------------------------------------

def format_rupiah(amount):
    """Ubah 15000 menjadi 'Rp15.000'.

    f"{n:,}" memberi pemisah ribuan koma (15,000), lalu koma kita ganti
    dengan titik sesuai penulisan rupiah di Indonesia.
    """
    return "Rp" + f"{amount:,}".replace(",", ".")


def note_suffix(note):
    """Teks keterangan untuk pesan sukses.

    Keterangan "-" berarti kosong, jadi tidak perlu ikut ditampilkan.
    """
    return "" if note == "-" else f" - {note}"


def print_table(expenses_with_number):
    """Cetak tabel pengeluaran.

    expenses_with_number: list berisi pasangan (nomor, expense).
    Nomor dibawa dari luar supaya hasil search dan filter tetap memakai nomor
    aslinya di daftar lengkap, bukan nomor urut baru 1, 2, 3 yang membingungkan.
    Nomor asli juga yang dipakai oleh command delete.
    """
    # Lebar kolom jumlah mengikuti angka terpanjang agar rata kanan rapi.
    amount_width = max(len(format_rupiah(e["amount"])) for _, e in expenses_with_number)
    amount_width = max(amount_width, len("Amount"))

    print(f"{'No':>3}  {'Date':<10}  {'Category':<12}  {'Amount':>{amount_width}}  Note")
    for number, e in expenses_with_number:
        print(
            f"{number:>3}  {e['date']:<10}  {e['category']:<12}  "
            f"{format_rupiah(e['amount']):>{amount_width}}  {e['note']}"
        )


# ---------------------------------------------------------------------------
# Handler command
# Setiap handler menerima `args` (teks setelah nama command) dan `expenses`.
# Handler tidak pernah melempar error ke pengguna: semua input salah dijawab
# dengan pesan lalu kembali ke prompt.
# ---------------------------------------------------------------------------

def parse_amount(text):
    """Ubah teks jumlah menjadi int, atau return (None, pesan_error).

    Return berupa pasangan (nilai, error). Salah satunya selalu None.
    """
    try:
        amount = int(text)
    except ValueError:
        # Mencakup "abc", "1.5", "10k", dan teks kosong.
        return None, "Amount must be a whole number."
    if amount <= 0:
        return None, "Amount must be greater than zero."
    if amount > MAX_AMOUNT:
        return None, f"Amount is too large (maximum {format_rupiah(MAX_AMOUNT)})."
    return amount, None


def handle_add(args, expenses):
    """add <amount> <category> [note]  -> R1."""
    # Pisah maksimal 3 bagian: jumlah, kategori, dan sisanya jadi keterangan.
    # Dengan begitu keterangan boleh lebih dari satu kata ("lunch with friends").
    parts = args.split(None, 2)
    if len(parts) < 2:
        print("Usage: add <amount> <category> [note]")
        return

    amount, error = parse_amount(parts[0])
    if error:
        print(error)
        return

    # Kategori disamakan menjadi huruf kecil agar "Food" dan "food" dianggap sama
    # saat dicari nanti.
    category = parts[1].lower()
    note = parts[2].strip() if len(parts) == 3 else "-"

    expense = {
        "amount": amount,
        "category": category,
        "note": note,
        "date": date.today().isoformat(),  # format YYYY-MM-DD
    }
    expenses.append(expense)
    print(f"Expense {len(expenses)} added: {format_rupiah(amount)} ({category}){note_suffix(note)}")


def handle_list(args, expenses):
    """list  -> R2."""
    if args:
        print("Usage: list")
        return
    if not expenses:
        print("No expenses recorded yet.")
        return
    # enumerate(..., start=1) memberi nomor urut mulai dari 1.
    print_table(list(enumerate(expenses, start=1)))


def handle_total(args, expenses):
    """total  -> R3."""
    if args:
        print("Usage: total")
        return
    if not expenses:
        print("No expenses recorded yet.")
        return
    total = sum(e["amount"] for e in expenses)
    print(f"Total: {format_rupiah(total)} ({len(expenses)} expenses)")


def handle_search(args, expenses):
    """search <category>  -> R4."""
    # Kategori hanya satu kata, jadi argumen harus tepat satu potong.
    parts = args.split()
    if len(parts) != 1:
        print("Usage: search <category>")
        return

    category = parts[0].lower()
    # Simpan nomor asli (posisi di daftar lengkap) bersama datanya.
    matches = [
        (number, e)
        for number, e in enumerate(expenses, start=1)
        if e["category"] == category
    ]

    if not matches:
        print(f"No expenses found in category: {category}")
        return
    print_table(matches)
    print(f"{len(matches)} expense(s) in category '{category}'.")


def handle_help(args, expenses):
    """help  -> menampilkan daftar command."""
    print(HELP_TEXT)


# Tabel command -> handler. Menambah command baru cukup menambah satu baris.
# "exit" tidak ada di sini karena ditangani langsung oleh main loop.
COMMANDS = {
    "add": handle_add,
    "list": handle_list,
    "total": handle_total,
    "search": handle_search,
    "help": handle_help,
}


# ---------------------------------------------------------------------------
# Program utama
# ---------------------------------------------------------------------------

def main():
    expenses = []  # sementara hanya di memori; penyimpanan ke file menyusul (R5)
    print("AkuKaya - expense tracker")
    print("Type 'help' to see the commands.")

    while True:
        try:
            line = input("> ").strip()
        except (EOFError, KeyboardInterrupt):
            # Ctrl+D / Ctrl+C: keluar dengan rapi, tidak menampilkan traceback.
            print("\nBye!")
            return

        if not line:
            continue  # baris kosong diabaikan

        # Pisahkan nama command dari argumennya: "add 5000 food" -> "add", "5000 food"
        name, _, args = line.partition(" ")
        name = name.lower()
        args = args.strip()

        if name == "exit":
            print("Bye!")
            return

        handler = COMMANDS.get(name)
        if handler is None:
            print(f"Unknown command: {name}. Type 'help' to see the commands.")
            continue
        handler(args, expenses)


if __name__ == "__main__":
    sys.exit(main())
