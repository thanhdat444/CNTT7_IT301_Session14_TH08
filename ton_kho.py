"""Sổ tồn kho theo mã SKU của Coolmate, hai giải pháp cùng giao diện."""
import timeit


class StockV1:
    """Giải pháp 1. Lỗi: "Không có mã <SKU>", "Không đủ hàng <SKU> (còn <k>)"."""

    def __init__(self):
        self._rows = []                        # list các cặp [sku, số lượng]

    def add(self, sku, qty):
        """Nhập kho qty cái; trả tồn mới."""
        for item in self._rows:
            if (item[0] == sku):
                item[1] += qty
                return

        self._rows.append([sku, qty])

    def take(self, sku, qty):
        """Xuất kho qty cái; trả tồn còn lại."""
        for item in self._rows:
            if (item[0] == sku):

                if (item[1] < qty):
                    raise ValueError(f"Không đủ hàng {sku} (còn {item[1]})")
                
                item[1] -= qty
                return item[1]

        raise ValueError(f"Không có mã {sku}")

    def qty(self, sku):
        """Tồn của mã; mã chưa từng nhập thì báo lỗi."""
        for item in self._rows:
            if (item[0] == sku):
                return item[1]

        raise ValueError(f"Không có mã {sku}")

    def size(self):
        """Số mã SKU khác nhau."""
        return len(self._rows)

    def pairs(self):
        """List (sku, tồn) theo thứ tự bất kỳ."""
        return self._rows.copy()


class StockV2:
    """Giải pháp 2: bảng băm chaining tự cài (không dùng dict, set), giữ hệ số tải không quá 0,75."""

    def __init__(self):
        self._capacity = 8
        self._buckets = [[] for _ in range(8)]
        self._size = 0

    def add(self, sku, qty):
        """Nhập kho qty cái; trả tồn mới."""
        index = hash(sku) % self._capacity

        for item in self._buckets[index]:
            if (item[0] == sku):
                item[1] += qty
                return

        self._buckets[index].append([sku, qty])
        self._size += 1

        if self._size / self._capacity > 0.75:
            self._resize()

    def _resize(self):
        old_buckets = self._buckets

        self._capacity *= 2
        self._buckets = [[] for _ in range(self._capacity)]

        for bucket in old_buckets:
            for item in bucket:
                index = hash(item[0]) % self._capacity
                self._buckets[index].append(item)

    def take(self, sku, qty):
        """Xuất kho qty cái; trả tồn còn lại."""
        index = hash(sku) % self._capacity

        for item in self._buckets[index]:
            if (item[0] == sku):

                if (item[1] < qty):
                    raise ValueError(f"Không đủ hàng {sku} (còn {item[1]})")
                
                item[1] -= qty
                return item[1]

        raise ValueError(f"Không có mã {sku}")

    def qty(self, sku):
        """Tồn của mã; mã chưa từng nhập thì báo lỗi."""
        index = hash(sku) % self._capacity

        for item in self._buckets[index]:
            if (item[0] == sku):
                return item[1]

        raise ValueError(f"Không có mã {sku}")

    def size(self):
        """Số mã SKU khác nhau."""
        return self._size

    def pairs(self):
        """List (sku, tồn) theo thứ tự bất kỳ."""
        result = []

        for bucket in self._buckets:
            for item in bucket:
                result.append((item[0], item[1]))

        return result


class Store:
    """Có sẵn. Kho: sổ tồn đang dùng."""

    def __init__(self, stock):
        self.stock = stock


def make_store(cls=StockV1):
    """Có sẵn. Kho mẫu: 6 mã."""
    stock = cls()
    for sku, qty in (("AT-BASIC-M", 120), ("AT-BASIC-L", 80), ("QJ-SHORT-M", 45), ("TAT-COTTON", 300), ("AK-GIO-XL", 12), ("QL-JOG-L", 0)):
        stock.add(sku, qty)
    return Store(stock)


def parse(text: str):
    """(SKU in hoa, số lượng) từ "SKU xSỐ"; SKU 3 đến 15 ký tự chữ, số, gạch ngang; số lượng 1 đến 10000."""
    text = text.upper().strip()
    parts = text.split("X")

    if (len(parts) != 2):
        raise ValueError(f"Dòng hàng sai dạng: {text}")

    sku = parts[0].strip()
    qty = int(parts[1].strip())

    if not (3 <= len(sku) <= 15):
        raise ValueError("SKU phải từ 3 đến 15 ký tự")

    for char in sku:
        if not (char.isascii() and char.isalnum() or char == "-"):
            raise ValueError("SKU không hợp lệ")

    if not (1 <= qty <= 10000):
        raise ValueError("Số lượng phải từ 1 đến 10000")

    return sku , qty

def switch(store, cls):
    """Đổi giải pháp, giữ nguyên mọi mã và tồn."""
    old_stock = store.stock
    new_stock = cls()

    for sku, qty in old_stock.pairs():
        new_stock.add(sku, qty)

    store.stock = new_stock
        


def workload(cls, n):
    """Có sẵn. Nhập n mã, rồi n lần xuất kho và n lần tra."""
    s = cls()
    for i in range(n):
        s.add("SKU%06d" % i, 5)
    for i in range(n):
        s.take("SKU%06d" % ((i * 7919) % n), 1)
        s.qty("SKU%06d" % ((i * 104729) % n))


def benchmark(sizes):
    """Mỗi n: (n, ms giải pháp 1, ms giải pháp 2) của workload."""

    result = []

    for n in sizes:
        time_v1 = timeit.timeit(
            lambda: workload(StockV1, n),
            number=1
        )

        time_v2 = timeit.timeit(
            lambda: workload(StockV2, n),
            number=1
        )

        ms_v1 = time_v1 * 1000
        ms_v2 = time_v2 * 1000

        result.append((n, ms_v1, ms_v2))

    return result
