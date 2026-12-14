"""PHƯƠNG PHÁP 2 – DANH SÁCH MÓC NỐI đơn (chèn đầu, không sắp xếp).
Cùng tệp có thêm hai danh sách móc nối phụ: RecentList (liên hệ gần đây, giới hạn k) và UndoStack (ngăn xếp hoàn tác)."""
from common import base_key, make_key, norm_phone, merge_sort, dedupe_sorted

class Node:
    def __init__(self, data, nxt=None):
        self.data, self.next = data, nxt

class LinkedList:
    label = "Danh sách móc nối"

    def __init__(self):
        self.head, self.n = None, 0

    def __len__(self):
        return self.n

    def _walk(self):
        node = self.head
        while node is not None:
            yield node.data
            node = node.next

    def add(self, c):
        for x in self._walk():                        # kiểm tra trùng khóa: O(n)
            if x.key == c.key:
                return False
        self.head = Node(c, self.head)                # chèn đầu: O(1)
        self.n += 1
        return True

    def remove(self, name, phone):
        key = make_key(name, phone)
        prev, cur = None, self.head
        while cur is not None:
            if cur.data.key == key:
                if prev is None:
                    self.head = cur.next
                else:
                    prev.next = cur.next
                self.n -= 1
                return cur.data
            prev, cur = cur, cur.next
        return None

    def find_by_name(self, name):
        b = base_key(name)
        return merge_sort([c for c in self._walk() if c.key[0] == b])

    def find_by_phone(self, phone):
        p = norm_phone(phone)
        return merge_sort([c for c in self._walk() if c.phone == p])

    def prefix(self, text):
        pb = base_key(text)
        return merge_sort([c for c in self._walk() if c.key[0].startswith(pb)])

    def items(self):
        return merge_sort(list(self._walk()))         # in theo chữ cái: sắp xếp trộn O(n log n)

    def load(self, contacts):
        # Lỗi tự nhiên: sắp xếp nhưng không lọc trùng khóa khi nạp lô
        ordered = merge_sort(contacts)
        self.head = None
        for c in reversed(ordered):                   # chèn từ cuối về đầu -> danh sách có thứ tự
            self.head = Node(c, self.head)
        self.n = len(ordered)


class RecentList:
    """Liên hệ gần đây: chuyển-lên-đầu, cắt phần đuôi khi vượt quá k."""

    def __init__(self, k=5):
        self.k, self.head = k, None

    def touch(self, c):
        self.discard(c)
        self.head = Node(c, self.head)
        self._trim()

    def discard(self, c):
        prev, cur = None, self.head
        while cur is not None:
            if cur.data.key == c.key:
                if prev is None:
                    self.head = cur.next
                else:
                    prev.next = cur.next
                return
            prev, cur = cur, cur.next

    def set_k(self, k):
        self.k = max(1, k)
        self._trim()

    def _trim(self):
        node = self.head
        # Lỗi biên tự nhiên: lặp self.k lần thay vì self.k - 1 nên giữ ít hơn giới hạn k một phần tử
        for _ in range(self.k):
            if node is None:
                return
            node = node.next
        if node is not None:
            node.next = None

    def items(self):
        out, cur = [], self.head
        while cur is not None:
            out.append(cur.data); cur = cur.next
        return out

    def clear(self):
        self.head = None


class UndoStack:
    """Ngăn xếp hoàn tác (vào sau ra trước) cài bằng danh sách móc nối."""

    def __init__(self):
        self.top, self.n = None, 0

    def __len__(self):
        return self.n

    def push(self, op):
        self.top = Node(op, self.top); self.n += 1

    def pop(self):
        if self.top is None:
            return None
        op, self.top = self.top.data, self.top.next
        self.n -= 1
        return op

    def clear(self):
        self.top, self.n = None, 0
