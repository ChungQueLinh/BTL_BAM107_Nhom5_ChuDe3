# Danh bạ điện thoại – Bài tập lớn BAM107 (Chủ đề 03)

Cài đặt và so sánh **ba cấu trúc dữ liệu** cho danh bạ từ 1.000 đến 100.000 liên hệ, viết bằng Python, có giao diện tkinter.

- **Mảng sắp xếp** – tìm kiếm nhị phân tự cài đặt (`sorted_array.py`)
- **Danh sách móc nối** – chèn đầu, sắp xếp trộn khi in (`linked_list.py`)
- **Cây nhị phân tìm kiếm (BST)** – thêm/xóa, duyệt và tiền tố đệ quy (`bst.py`)

Hai thuật toán sắp xếp (trộn, nhanh), liên hệ gần đây giới hạn k, hoàn tác xóa, gộp trùng số điện thoại, thực nghiệm đo thời gian và biểu đồ.

## Thành viên và phân công

| Thành viên | MSV | File phụ trách | Mục của đề |
|---|---|---|---|
| Phạm Thanh Thảo | 257460112015 | `common.py`, `sorted_array.py`, `benchmark.py` | dữ liệu, mảng sắp xếp, sắp xếp, thực nghiệm |
| Trần Minh Ánh | 257460112003 | `linked_list.py`, `service.py`, `test.py` | danh sách móc nối, gần đây, hoàn tác, gộp trùng |
| Chung Quế Linh | 257460112029 | `bst.py`, `app.py` | BST, đệ quy, giao diện |

## Chạy chương trình

Yêu cầu Python 3.9+, không cần thư viện ngoài. Ubuntu/Debian cần `sudo apt install python3-tk`; Windows và macOS đã có sẵn tkinter.

```bash
python app.py                 # mở giao diện
python test.py                # chạy kiểm thử
python benchmark.py           # thực nghiệm n = 1.000 ... 100.000 (1–3 phút), vẽ biểu đồ vào charts/
python benchmark.py nhanh     # đo nhanh để thử (vài giây)
```

Vẽ biểu đồ cần `pip install matplotlib` (chỉ cần cho `benchmark.py`). Luôn chạy lệnh trong thư mục dự án.

## Cấu trúc thư mục

```
common.py        # liên hệ, khóa so sánh, sắp xếp trộn/nhanh, CSV, sinh dữ liệu
sorted_array.py  # cấu trúc 1: mảng sắp xếp
linked_list.py   # cấu trúc 2: danh sách móc nối + RecentList + UndoStack
bst.py           # cấu trúc 3: cây nhị phân tìm kiếm
service.py       # thêm, tìm, xóa, hoàn tác, gộp trùng
app.py           # giao diện tkinter
benchmark.py     # thực nghiệm và biểu đồ (chạy riêng)
test.py          # kiểm thử
```

## Quy ước làm việc nhóm

**Hợp đồng chung của ba cấu trúc** – mỗi lớp phải có: `add(c)`, `remove(name, phone)`, `find_by_name(name)`, `find_by_phone(phone)`, `prefix(text)`, `items()`, `load(contacts)`, `__len__()`. Muốn đổi tên hoặc tham số, nhắn cả nhóm trước.

**Nhánh**
- `main`: luôn chạy được, không push trực tiếp, chỉ merge qua Pull Request có ít nhất 1 người duyệt.
- Mỗi người một nhánh: `feature/sorted-array` (A), `feature/linked-list` (B), `feature/bst` (C). Việc khác: `fix/...`, `docs/...`.

**Commit** – nhỏ, một ý, có tiền tố: `feat:` (tính năng), `fix:` (sửa lỗi), `test:` (kiểm thử), `docs:` (tài liệu). Ví dụ `feat: thêm tìm nhị phân cho mảng sắp xếp`.

**Quy tắc**
1. Không sửa file của người khác; cần sửa thì mở Issue hoặc nhắn người phụ trách.
2. Trước khi push: `git pull --rebase origin main`, rồi chạy `python test.py`.
3. Pull Request nêu rõ đã làm gì, đã chạy gì. Người duyệt chạy thử trước khi merge.
4. Thứ tự merge lần đầu: `common` → `sorted_array` → `linked_list` → `bst` → `service` → `app`.

## Tiến độ

| Giai đoạn | Nội dung | Người | Trạng thái |
|---|---|---|---|
| 0 | Tạo repo, README, `common.py` | A | ☐ |
| 1 | `sorted_array.py` | A | ☐ |
| 1 | `linked_list.py` | B | ☐ |
| 1 | `bst.py` | C | ☐ |
| 2 | `service.py`, `test.py` | B | ☐ |
| 3 | `app.py` | C | ☐ |
| 3 | `benchmark.py`, chạy đo 1.000–100.000 | A | ☐ |
| 4 | Sửa lỗi, tag `v1.0`, báo cáo, slide | Cả nhóm | ☐ |

## Lệnh Git hay dùng

```bash
git clone <link-repo>
git checkout -b feature/bst
git add bst.py && git commit -m "feat: thêm BST"
git pull --rebase origin main
git push -u origin feature/bst      # rồi mở Pull Request trên GitHub
git shortlog -sn                    # số commit từng người (cho báo cáo mục 4.4)
```
