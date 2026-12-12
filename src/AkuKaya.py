import json
import os
import re
import sys
from datetime import date
from pathlib import Path

# ---------------------------------------------------------------------------
# Konstanta
# ---------------------------------------------------------------------------

# File data ada di root repository (satu tingkat di atas folder src/).
# Dihitung dari lokasi file ini, jadi app bisa dijalankan dari folder mana pun.
DATA_FILE = Path(__file__).resolve().parent.parent / "expenses.json"

# Batas atas jumlah supaya input yang tidak masuk akal ditolak (edge case).
MAX_AMOUNT = 1_000_000_000

# Satu record pengeluaran wajib punya field berikut dengan tipe berikut.
# Dipakai saat memvalidasi isi file JSON (lihat is_valid_record).
RECORD_FIELDS = {"amount": int, "category": str, "note": str, "date": str}

# Bentuk tanggal yang diterima command filter: tepat 4 angka, 2 angka, 2 angka.
# Dipisah dari pengecekan kalender asli, yang dilakukan di parse_date.
DATE_PATTERN = r"[0-9]{4}-[0-9]{2}-[0-9]{2}"

HELP_TEXT = """Available commands:
  add <amount> <category> [note]   Add an expense (add 15000 food lunch)
  list                             Show all expenses
  total                            Show the total of all expenses
  search <category>                Show expenses in one category (search food)
  filter <date> [end-date]         Show expenses on a date or in a date range
                                   (filter 2026-12-01 2026-12-31)
  delete <number>                  Delete an expense by its number (delete 2)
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
# Fungsi data: simpan dan muat (R5)
# ---------------------------------------------------------------------------

def is_valid_record(record):
    """True jika satu record punya semua field dengan tipe yang benar."""
    if not isinstance(record, dict):
        return False
    for field, field_type in RECORD_FIELDS.items():
        # bool adalah subclass int di Python, jadi True/False harus ditolak
        # secara eksplisit supaya {"amount": true} tidak dianggap angka.
        if field not in record or isinstance(record[field], bool):
            return False
        if not isinstance(record[field], field_type):
            return False
    return True


def load_expenses(path=DATA_FILE):
    """Baca pengeluaran dari file JSON saat app dimulai (R5).

    Tiga kemungkinan:
      1. File belum ada       -> mulai dengan daftar kosong (pemakaian pertama).
      2. File valid           -> kembalikan isinya.
      3. File rusak/tidak sah -> pindahkan ke .bak (data lama tidak ditimpa),
                                 beri peringatan, lalu mulai dengan daftar kosong.
    """
    if not path.exists():
        return []

    try:
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
        # Isi file harus berupa list, dan setiap itemnya record yang sah.
        if isinstance(data, list) and all(is_valid_record(r) for r in data):
            return data
    except (json.JSONDecodeError, OSError):
        pass  # jatuh ke penanganan file rusak di bawah

    backup = path.with_suffix(".json.bak")
    try:
        os.replace(path, backup)
        print(f"Warning: {path.name} is damaged. Saved a copy as {backup.name}. Starting empty.")
    except OSError:
        print(f"Warning: {path.name} is damaged. Starting empty.")
    return []


def save_expenses(expenses, path=DATA_FILE):
    """Tulis seluruh daftar ke file JSON (R5). Return True jika berhasil.

    Ditulis ke file sementara dulu, baru diganti ke file asli (os.replace).
    Jadi kalau app mati di tengah penulisan, file lama tetap utuh.
    """
    temp = path.with_suffix(".json.tmp")
    try:
        with open(temp, "w", encoding="utf-8") as f:
            json.dump(expenses, f, indent=2, ensure_ascii=False)
        os.replace(temp, path)
        return True
    except OSError as error:
        print(f"Could not save data: {error}")
        return False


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
    """add <amount> <category> [note]  -> R1 (dan R5: langsung disimpan)."""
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

    # Simpan setiap kali ada tambahan, supaya data aman walau app ditutup paksa.
    if save_expenses(expenses):
        print(f"Expense {len(expenses)} added: {format_rupiah(amount)} ({category}){note_suffix(note)}")
    else:
        # Simpan gagal: batalkan penambahan agar data di memori sama dengan file.
        expenses.pop()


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


def handle_delete(args, expenses):
    """delete <number>  -> R6 (dan R5: perubahan langsung disimpan).

    Urutan pengecekan (sesuai docs/04_design.md): argumen, daftar kosong,
    bukan angka, nomor di luar daftar. Berhenti di error pertama dan
    tidak ada yang dihapus kalau terjadi error.
    """
    parts = args.split()
    if len(parts) != 1:
        print("Usage: delete <number>")
        return
    if not expenses:
        print("No expenses recorded yet.")
        return

    try:
        number = int(parts[0])
    except ValueError:
        print("Please enter a number.")
        return

    # Nomor yang valid: 1 sampai jumlah pengeluaran. 0 dan negatif juga "tidak ada".
    if not 1 <= number <= len(expenses):
        print("Expense not found.")
        return

    # Nomor di layar mulai dari 1, sedangkan index list mulai dari 0.
    removed = expenses.pop(number - 1)

    if save_expenses(expenses):
        print(
            f"Expense {number} deleted: {format_rupiah(removed['amount'])} "
            f"({removed['category']}){note_suffix(removed['note'])}"
        )
    else:
        # Simpan gagal: kembalikan ke posisi semula agar data tetap sama dengan file.
        expenses.insert(number - 1, removed)


def parse_date(text):
    """Periksa tanggal berformat YYYY-MM-DD, return (tanggal, error).

    Dua tahap: bentuk teksnya harus pas 4-2-2 angka, lalu harus tanggal
    yang benar-benar ada di kalender (2026-13-45 atau 2026-02-30 ditolak).
    """
    if not re.fullmatch(DATE_PATTERN, text):
        return None, "Invalid date. Use the format YYYY-MM-DD."
    try:
        date.fromisoformat(text)
    except ValueError:
        return None, "Invalid date. Use the format YYYY-MM-DD."
    return text, None


def handle_filter(args, expenses):
    """filter <date> [end-date]  -> R7.

    Satu tanggal: hanya hari itu. Dua tanggal: dari tanggal pertama sampai
    tanggal akhir, kedua hari ikut dihitung.
    Urutan pengecekan: argumen, format tanggal, tanggal akhir sebelum awal.
    """
    parts = args.split()
    if len(parts) not in (1, 2):
        print("Usage: filter <date> [end-date]")
        return

    start, error = parse_date(parts[0])
    if error:
        print(error)
        return

    end = start  # satu tanggal = rentang yang awal dan akhirnya sama
    if len(parts) == 2:
        end, error = parse_date(parts[1])
        if error:
            print(error)
            return
        if end < start:
            print("End date cannot be before the start date.")
            return

    # Tanggal disimpan sebagai teks YYYY-MM-DD, jadi membandingkannya sebagai
    # teks hasilnya sama dengan membandingkan sebagai tanggal.
    matches = [
        (number, e)
        for number, e in enumerate(expenses, start=1)
        if start <= e["date"] <= end
    ]

    if not matches:
        if len(parts) == 1:
            print("No expenses found for that date.")
        else:
            print("No expenses found in that date range.")
        return
    print_table(matches)
    print(f"{len(matches)} expense(s) found.")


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
    "filter": handle_filter,
    "delete": handle_delete,
    "help": handle_help,
}


# ---------------------------------------------------------------------------
# Program utama
# ---------------------------------------------------------------------------

def main():
    expenses = load_expenses()  # R5: muat data lama saat app dimulai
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
