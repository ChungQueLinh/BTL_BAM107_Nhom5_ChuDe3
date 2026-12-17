"""Lớp dịch vụ: nối giao diện với cấu trúc đang chọn. Thêm, tìm, xóa, hoàn tác xóa, liên hệ gần đây, gộp trùng số."""
import random
import re

from bst import BST
from common import Contact, base_key, merge_sort, dedupe_sorted, norm_phone, read_csv, write_csv
from linked_list import LinkedList, RecentList, UndoStack
from sorted_array import SortedArray

STRUCTS = {SortedArray.label: SortedArray, LinkedList.label: LinkedList, BST.label: BST}


class Service:
    def __init__(self, label=SortedArray.label, k=5):
        self.label = label
        self.book = STRUCTS[label]()
        self.recent = RecentList(k)
        self.undo_stack = UndoStack()

    def load(self, contacts):
        self.book = STRUCTS[self.label]()
        self.book.load(contacts)
        self.recent.clear()
        self.undo_stack.clear()

    def switch(self, label):
        """Đổi cấu trúc, giữ nguyên dữ liệu (xáo trộn trước khi nạp để BST không bị lệch thành một nhánh)."""
        items = self.book.items()
        random.Random(0).shuffle(items)
        self.label = label
        self.book = STRUCTS[label]()
        self.book.load(items)

    def import_csv(self, path):
        contacts, errors = read_csv(path)
        contacts = dedupe_sorted(merge_sort(contacts))  # giữ bản trùng xuất hiện đầu tiên
        random.Random(0).shuffle(contacts)              # tránh BST suy biến
        self.load(contacts)
        return len(self.book), errors

    def export_csv(self, path):
        write_csv(path, self.book.items())

    # Thêm / xóa / tìm
    def add(self, name, phone, group="Khác", note= ""):
        try:
            c = Contact(name, phone, group, note)
        except ValueError as e:
            return False, str(e)
        if not self.book.add(c):                      # khóa (tên, số) đã tồn tại
            return False, "Khóa trùng: đã có '%s' với số %s" % (c.name, c.phone)
        self.recent.touch(c)
        others = [x for x in self.book.find_by_phone(c.phone) if x is not c]
        note = " (lưu ý: số này cũng thuộc '%s', có thể Gộp trùng)" % others[0].name if others else ""
        return True, "Đã thêm '%s' - %s%s" % (c.name, c.phone, note)

    def delete(self, name, phone):
        try:
            c = self.book.remove(name, phone)
        except ValueError as e:
            return False, str(e)
        if c is None:
            return False, "Không tìm thấy liên hệ"
        self.recent.discard(c)
        self.undo_stack.push(("delete", c))
        return True, "Đã xóa '%s' - %s (có thể hoàn tác)" % (c.name, c.phone)

    def search(self, text, mode="auto"):
        """mode: auto (tự nhận tên hay số) | name | phone | prefix. Trả về (ok, thông báo, danh sách)."""
        text = text.strip()
        if not text:
            return False, "Hãy nhập nội dung cần tìm", []
        if mode == "auto":
            mode = "phone" if text.replace("+", "").replace(" ", "").replace("-", "").replace(".", "").isdigit() else "name"
        note= ""
        if mode == "phone":
            digits = re.sub(r"\D", "", text)
            if len(digits) < 2:
                return False, "Nhập ít nhất 2 chữ số", []
            try:
                found = self.book.find_by_phone(text)
            except ValueError:
                found = []
            if not found:
                found = [c for c in self.book.items() if digits in c.phone]
                note = " (số có chứa '%s')" % digits
        else:
            found = {"prefix": self.book.prefix}.get(mode, self.book.find_by_name)(text)
        if mode == "name" and not found:                 # không trùng khớp cả tên -> tìm tên CÓ CHỨA chuỗi (vd: "linh")
            b = base_key(text)
            found = [c for c in self.book.items() if b in c.key[0]]
            note = " (tên có chứa '%s')" % text
        for c in reversed(found[:self.recent.k]):
            self.recent.touch(c)
        return True, "Tìm thấy %d liên hệ%s" % (len(found), note), found
        

    # Hoàn tác, gộp trùng
    def undo(self):
        op = self.undo_stack.pop()
        if op is None:
            return False, "Không còn thao tác để hoàn tác"
        if op[0] == "delete":
            c = op[1]
            if not self.book.add(c):
                return False, "Không hoàn tác được: khóa của '%s' đã được dùng lại" % c.name
            self.recent.touch(c)
            return True, "Đã khôi phục '%s'" % c.name
        for keeper, old_note, others in reversed(op[1]):   # hoàn tác lần gộp
            keeper.note = old_note
            for o in others:
                self.book.add(o)
        return True, "Đã hoàn tác lần gộp trùng số"

    def merge_duplicates(self):
        """Gộp các liên hệ cùng số: giữ tên đứng đầu chữ cái, tên còn lại ghi vào ghi chú."""
        by_phone = merge_sort(self.book.items(), key=lambda c: c.phone)   # sắp xếp ổn định theo số
        ops, i, removed = [], 0, 0
        while i < len(by_phone):
            j = i
            while j + 1 < len(by_phone) and by_phone[j + 1].phone == by_phone[i].phone:
                j += 1
            if j > i:
                keeper, others = by_phone[i], by_phone[i + 1:j + 1]
                old = keeper.note
                keeper.note = (old + " | " if old else "") + "Gộp: " + "; ".join(o.name for o in others)
                for o in others:
                    self.book.remove(o.name, o.phone)
                    self.recent.discard(o)
                ops.append((keeper, old, others))
                removed += len(others)
            i = j + 1
        if not ops:
            return True, "Không có liên hệ nào trùng số điện thoại"
        self.undo_stack.push(("merge", ops))
        return True, "Đã gộp %d nhóm trùng số, bỏ %d liên hệ thừa" % (len(ops), removed)
