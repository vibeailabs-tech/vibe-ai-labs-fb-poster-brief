# fb-writing

Skill viết bài Facebook tiếng Việt cho **Vibe AI Labs** (Marketing × AI × Creative), dùng được với Devin, Claude Code và các agent hỗ trợ định dạng `SKILL.md`.

## Cài đặt

```bash
# Theo project
git clone https://github.com/vibeailabs-tech/fb-writing-skill.git .devin/skills/fb-writing

# Hoặc global
git clone https://github.com/vibeailabs-tech/fb-writing-skill.git ~/.config/devin/skills/fb-writing
```

## Cấu trúc

- `SKILL.md`: hướng dẫn chính (kèm thẻ tóm tắt nhanh)
- `references/brand-foundation.md`: định vị thương hiệu, 19 nhóm dịch vụ, triết lý, thông tin liên hệ đã xác nhận
- `references/golden-samples.md`: bài mẫu chuẩn hoàn chỉnh của Vibe AI Labs (1 bài nội dung, 1 bài dịch vụ)
- `references/content-post.md` / `service-post.md`: cấu trúc hai loại bài, gồm hướng dẫn biên tập bản tin AI trong bài nội dung
- `references/voice-and-format.md`: giọng văn và định dạng Facebook
- `references/style-samples.md`: bài mẫu của thương hiệu khác để học phong cách (không chép nội dung)
- `scripts/check_post.py`: rà tiêu đề, định dạng, lời hứa quá mức, số liệu cần nguồn và liên hệ chưa xác nhận. Dùng `--type content` hoặc `--type service`. Với bản tin AI, chạy `python3 scripts/check_post.py <file> --type content --news` để kiểm tra cả tiền tố, ngày trên tiêu đề và đoạn dẫn.
- `evals/evals.json`: bộ test prompt kèm tiêu chí chấm (assertions)

Liên hệ: vibeailabs@gmail.com
