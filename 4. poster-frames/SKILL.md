---
name: tin-frame
description: >-
  Đổ một ảnh và một tiêu đề vào khung poster tin vuông của Vibe AI Labs
  (ảnh trên, nhãn kiến thức AI, tiêu đề dưới, chỉ logo ở chân trang). Dùng khi
  người dùng gọi skill tin-frame, khung tin, hoặc bảo thêm ảnh và title vào
  khung poster có sẵn để đăng tin AI, không thiết kế layout mới. Không dùng
  khi họ cần poster tự thiết kế, bố cục riêng, bài Facebook, hay brief.
disable-model-invocation: true
---

# Khung tin

Người dùng đưa tiêu đề và một ảnh. Đổ vào khung có sẵn rồi xuất PNG. **Mọi tiêu đề dùng đúng 54px. Thiếu chữ thì để thoáng, thừa chữ thì rút gọn tiêu đề, không đổi cỡ chữ.** Không thiết kế lại, không thêm chữ.

Khung này là thẻ tin. Không áp giới hạn 8 từ / 30 từ của poster thiết kế.

## Chọn khung

- Không có số: `tin.html`. Tiêu đề 1–3 dòng.
- Có số (`01`, `02`…) hoặc họ nói chuỗi / đánh số: `tin-so.html`. Tiêu đề 1–2 dòng.

Nhãn mặc định là `kiến thức AI`. Chỉ đổi khi họ đưa nhãn khác.

Chỉ tô xanh một cụm khi họ chỉ rõ cụm đó. Không tự chọn từ để nhấn.

`center center` là vùng cắt mặc định. Đổi khi mặt người, sản phẩm, chữ hay mép ảnh bị cắt (ví dụ `center top`). Banner ngang mà căn giữa cắt chữ bên trái thì dịch vùng cắt sang trái để giữ trọn chữ.

## Màu chữ

Tiêu đề không dùng đen `#111827`. Dùng xám đậm `#484C5C`. Màu này nằm trong `frame.css` cho `h1`. Không tự đổi sang màu khác.

## Một cỡ chữ cho cả hai khung

Theo mẫu ChatGPT trên Mac và Gemini: Plus Jakarta Sans 800, **54px** trên khung 1080 × 1080, `line-height: 1.45`, `letter-spacing: 0.02em`, rộng tối đa 920px. CSS tự in hoa. Không chỉnh cỡ chữ, giãn dòng, giãn chữ, lề hay tỷ lệ trong file xuất để ép tiêu đề vừa khung.

1. Thử nguyên văn trước. Ngắn một dòng vẫn giữ 54px, không phóng to, không thêm từ. Giữ cách xuống dòng người dùng đưa nếu vừa; dùng `|` để ngắt dòng khi cần.
2. Nếu tràn, ưu tiên bỏ ngắt dòng ép buộc. `frame.js` đo chữ sau khi tải phông, tự dàn lại rồi mới cắt ở cuối từ nếu vẫn vượt 3 dòng (khung thường) hoặc 2 dòng (khung số). Không đếm chữ hay đặt giới hạn từ cố định.
3. Xem PNG trước khi giao. Nếu câu bị cụt ý, bỏ chi tiết phụ hoặc tin ít quan trọng hơn rồi xuất lại. Giữ chủ thể, hành động, số liệu và điều kiện làm thay đổi nghĩa. Không kết thúc bằng từ nối, không thêm dấu ba chấm. Chỉ rút gọn trên poster, không sửa tiêu đề bài Facebook.

## Xuất

Chạy từ gốc repo:

```bash
python3 "4. poster-frames/scripts/render.py" \
  --title "Dòng một|Dòng hai" \
  --image "/đường/dẫn/ảnh.jpg" \
  --dir "outputs/YYYY-MM-DD-ten-ngan"
```

Thêm `--so 01` khi là khung số. Thêm `--nhan`, `--hl`, `--crop` chỉ khi họ yêu cầu.

Script ghi:

- `outputs/<ngày>-<tên>/source/poster.html`
- `outputs/<ngày>-<tên>/source/anh.<đuôi>`
- `outputs/<ngày>-<tên>/export/vibe-ai-labs_facebook_<tên>_1x1_v01.png`

Ngày là ngày chạy. Tên ngắn là vài từ của tiêu đề, không dấu.

Ảnh phải là file họ đưa. Không dùng `4. poster-frames/mau/nen.svg`. Không sửa `tin.html` hay `tin-so.html`.

## Trả lời

Đưa đường dẫn PNG. Nếu thiếu ảnh hoặc thiếu tiêu đề, hỏi đúng phần đó rồi dừng.
