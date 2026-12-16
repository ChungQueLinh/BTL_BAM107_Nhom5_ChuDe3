# Danh bạ điện thoại ( Nhóm 5 - Chủ đề 3 )

Cài đặt và so sánh **ba cấu trúc dữ liệu** cho danh bạ từ 1.000 đến 100.000 liên hệ, viết bằng Python, có giao diện tkinter.

- **Mảng sắp xếp** – tìm kiếm nhị phân tự cài đặt (`sorted_array.py`)
- **Danh sách móc nối** – chèn đầu, sắp xếp trộn khi in (`linked_list.py`)
- **Cây nhị phân tìm kiếm (BST)** – thêm/xóa, duyệt và tiền tố đệ quy (`bst.py`)

Ngoài ra chương trình có sắp xếp trộn/nhanh, danh sách liên hệ gần đây giới hạn `k`, hoàn tác thao tác xóa, gộp trùng số điện thoại và đo thời gian thực nghiệm kèm vẽ biểu đồ.

## Thành viên và phân công

| Thành viên | MSV | File phụ trách | Mục của đề |
|---|---|---|---|
| Phạm Thanh Thảo | 257460112015 | `common.py`, `sorted_array.py`, `benchmark.py` | dữ liệu, mảng sắp xếp, sắp xếp, thực nghiệm |
| Trần Minh Ánh | 257460112003 | `linked_list.py`, `service.py`, `test.py` | danh sách móc nối, gần đây, hoàn tác, gộp trùng |
| Chung Quế Linh | 257460112029 | `bst.py`, `app.py` | BST, đệ quy, giao diện |

## Chạy chương trình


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


