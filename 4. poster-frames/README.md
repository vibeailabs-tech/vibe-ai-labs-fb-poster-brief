# Khung poster tin

Skill `tin-frame`. Gọi skill, đưa tiêu đề và một ảnh. Script đổ vào khung và xuất PNG.

Hai khung, cùng khổ 1080 × 1080:

| File | Dùng khi |
|---|---|
| `tin.html` | Một tin. Ảnh trên, tiêu đề 1–3 dòng dưới. |
| `tin-so.html` | Chuỗi tin. Thêm số lớn `01`, `02`, `03` trên tiêu đề. |

Cả hai khung dùng tiêu đề Plus Jakarta Sans 800, **54px**, giãn dòng 1.45, giãn chữ 0.02em. Tiêu đề ngắn không phóng to. Khi tràn, trình duyệt bỏ ngắt dòng thủ công trước, sau đó mới rút phần cuối theo chiều rộng thực tế của chữ. Kiểm tra PNG để bảo đảm tiêu đề còn đủ ý. Không chỉnh cỡ riêng từng poster.

Mẫu tham khảo là thẻ tin của Advertising Vietnam. Nhãn, màu nhấn và chân trang là của Vibe AI Labs. Cụm nhấn trong tiêu đề dùng xanh `#2563FF`.

## Chạy

```bash
python3 "4. poster-frames/scripts/render.py" \
  --title "Dòng một|Dòng hai" \
  --image "/đường/dẫn/ảnh.jpg" \
  --dir "outputs/YYYY-MM-DD-ten-ngan"
```

Thêm `--so 01` cho khung đánh số.

## Sửa tay

Mở file khung. Trên thẻ `<body>`:

- `data-anh` — ảnh. Bỏ file vào `anh/`, ví dụ `anh/openai.jpg`.
- `data-nhan` — chữ trên nhãn đen. Mặc định `kiến thức AI`.
- `data-crop` — vùng cắt ảnh, ví dụ `center top`.

Trong `<h1>`, xuống dòng bằng `<br>`. Bọc cụm cần đổi màu bằng `<span class="hl">`.

Khung đánh số sửa thêm số trong `<p class="num">`.

## Xuất

```bash
bash "4. poster-frames/xuat.sh"
```

Ảnh PNG 2160 × 2160 nằm trong `4. poster-frames/xuat/`.
