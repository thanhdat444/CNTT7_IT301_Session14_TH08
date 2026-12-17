"""Chương trình menu dòng lệnh tồn kho Coolmate. Chạy: python main.py"""
from ton_kho import StockV1, StockV2, make_store, parse, switch, benchmark

SIZES = (2000, 4000, 8000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== COOLMATE - TỒN KHO =====")
    print("1. Tra tồn theo mã")
    print("2. Nhập kho")
    print("3. Xuất kho")
    print("4. Chọn giải pháp sổ tồn")
    print("5. Đo so sánh hai giải pháp")
    print("6. Thoát")

# Case 1
def search_by_code(store):
    sku = input("Mã SKU: ").strip().upper()

    try:
        qty = store.qty(sku)

        print(f"{sku}: tồn {qty}")
    except ValueError as e:
        print(f"Lỗi: {e}")

# Case 2
def add_store(store):
    imported_goods = input("Hàng nhập: ").strip().upper()

    try:
        sku, qty = parse(imported_goods)

        store.add(sku=sku, qty=qty)
        print(f"Đã nhập {qty} {sku}. Tồn: {store.qty(sku)}")

    except ValueError as e:
        print(f"Lỗi: {e}")

# Case 3
def export_store(store):
    imported_goods = input("Hàng nhập: ").strip().upper()

    try:
        sku, qty = parse(imported_goods)

        store.take(sku=sku, qty=qty)
        print(f"Đã xuất {qty} {sku}. Tồn: {store.qty(sku)}")

    except ValueError as e:
            print(f"Lỗi: {e}")

def switch_stock(store):
    if (isinstance(store.stock, StockV1)):
        switch(store, StockV2)
        print("Đã chuyển sang StockV2")
    else:
        switch(store, StockV1)
        print("Đã chuyển sang StockV1")

def main():
    """Vòng lặp menu: đọc lựa chọn 1-6; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    store = make_store()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-6): ").strip()

        match choice:
            case "1":
                search_by_code(store.stock)
            case "2":
                add_store(store.stock)
            case "3":
                export_store(store.stock)
            case "4":
                switch_stock(store)
            case "5":
                results = benchmark(SIZES)

                print("\n===== KẾT QUẢ SO SÁNH =====")
                print(f"{'Số SKU':<12}{'StockV1 (ms)':<18}{'StockV2 (ms)':<18}")

                for n, time_v1, time_v2 in results:
                    print(f"{n:<12}{time_v1:<18.2f}{time_v2:<18.2f}")
            case "6":
                print("Cảm ơn đã dùng chương trình!!!")
                break
            case _:
                print("Lỗi: Lựa chọn không hợp lệ!!")


if __name__ == "__main__":
    main()
