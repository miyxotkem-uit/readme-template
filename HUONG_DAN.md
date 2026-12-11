# Hướng dẫn dùng README template

Template này tạo README theo đúng kiểu của các repo [IT008](https://github.com/miyxotkem/IT008), [SE104](https://github.com/miyxotkem/SE104), [SE114](https://github.com/miyxotkem/SE114), [SE361](https://github.com/miyxotkem/SE361): banner SVG riêng, hàng link điều hướng, lưới 6 tính năng, sơ đồ mermaid gọn, các phần dài được gập lại.

```text
readme-template/
├── README.md              khung README, các chỗ cần điền là {{PLACEHOLDER}}
├── assets/banner.svg      banner mẫu (sẽ bị ghi đè khi bạn tạo banner mới)
├── tools/make_banner.py   tạo banner
├── tools/check_readme.py  kiểm tra README trước khi push
└── HUONG_DAN.md           file này
```

Hai script chỉ cần **Python 3.8+**, không cài thêm gì.

---

## Cách 1 — Repo mới

1. Trên trang repo này bấm **Use this template → Create a new repository**, đặt tên (ví dụ `SE999`).
2. Clone repo mới về:
   ```powershell
   gh repo clone miyxotkem/SE999
   cd SE999
   ```
3. Tạo banner, điền README, kiểm tra (xem các mục bên dưới).
4. Xoá phần không thuộc dự án rồi push:
   ```powershell
   Remove-Item -Recurse tools, HUONG_DAN.md
   git add -A
   git commit -m "docs: add README"
   git push
   ```

## Cách 2 — Repo đã có code

Chạy trong thư mục repo của bạn:

```powershell
gh repo clone miyxotkem/readme-template $env:TEMP\readme-template
Copy-Item $env:TEMP\readme-template\README.md .\README.md      # ghi đè README cũ
Copy-Item -Recurse $env:TEMP\readme-template\tools .\tools
New-Item -ItemType Directory -Force assets | Out-Null
```

Sau khi xong thì xoá thư mục `tools` (không commit nó).

---

## Bước 1 — Tạo banner

```powershell
python tools/make_banner.py --code SE999 --title "Tên dự án" `
  --tagline "Một câu ngắn mô tả dự án" `
  --chips ".NET 9" "WPF" "SQL Server" `
  --accent "#60a5fa" --motif cards
```

| Tham số | Ý nghĩa |
| :-- | :-- |
| `--code` | Mã môn, hiện ở góc trên: `UIT · SE999` |
| `--title` | Tên dự án — nên dưới ~22 ký tự để không đè hình minh hoạ |
| `--tagline` | Một dòng mô tả — nên dưới ~55 ký tự |
| `--chips` | 3–5 công nghệ chính |
| `--accent` | Màu chủ đạo dạng `#rrggbb` |
| `--motif` | Hình minh hoạ bên phải (bảng dưới) |
| `-o` | Nơi lưu, mặc định `assets/banner.svg` |

| Motif | Hình | Hợp với |
| :-- | :-- | :-- |
| `code` | cửa sổ code | dự án chung chung (mặc định) |
| `nodes` | mạng lưới service | microservices, hệ phân tán, network |
| `cards` | phiếu có dấu tick | giáo dục, quản lý công việc, form |
| `chat` | bong bóng chat + sóng | chat, gọi điện, mạng xã hội |
| `seats` | sơ đồ ghế | rạp phim, sự kiện, đặt vé theo chỗ ngồi |
| `calendar` | lịch có khoảng ngày đã đặt | đặt phòng, khách sạn, lịch hẹn, thuê theo ngày |
| `none` | không có hình | khi tiêu đề dài |

Màu đã dùng: xanh lá `#34d399` (SE361), xanh dương `#60a5fa` (SE104), tím `#a78bfa` (SE114), đỏ `#f43f5e` (IT008). Mỗi repo nên một màu khác nhau.

Muốn xem banner: mở `assets/banner.svg` bằng trình duyệt.

## Bước 2 — Điền README

- Tìm và thay mọi `{{...}}`. Phần chữ sau dấu `—` trong placeholder là gợi ý viết, thay luôn cả nó.
- Không dùng phần nào thì **xoá cả khối**, và xoá link tương ứng ở hàng điều hướng đầu trang.
- Bảng Overview: **tên môn ghi tiếng Anh, tiếng Việt trong ngoặc**, ví dụ `Visual Programming (Lập trình trực quan)`. **Giảng viên ghi học vị tiếng Anh**: TS → `Dr.`, ThS → `M.Sc.`, PGS.TS → `Assoc. Prof.`, GS.TS → `Prof.` — ví dụ `Dr. Nguyễn Thị Xuân Hương`.
- Thêm thành viên: nhân bản dòng `<td>` trong bảng Team; ảnh đại diện tự lấy từ `github.com/<user>.png`.
- Có ảnh chụp màn hình thì để trong `assets/` và chèn ngay dưới Overview:
  ```html
  <p align="center"><img src="assets/screenshot.png" width="85%" alt="Màn hình chính" /></p>
  ```

**Quy tắc để README đẹp và không lỗi:**

1. **Không đặt emoji trong tiêu đề `##`.** Emoji có ký tự ẩn làm hỏng link nhảy mục.
2. Hàng link điều hướng phải khớp tên tiêu đề: `## Getting started` ↔ `#getting-started`.
3. Highlights giữ đúng 6 ô, mỗi ô một câu.
4. Sơ đồ mermaid 4–8 hộp; nhiều hộp giống nhau thì gom vào một `subgraph`.
5. Mọi thông tin phải đúng với code (tên class, đường dẫn, port, phiên bản).
6. **Không bao giờ dán mật khẩu, connection string hay API key vào README hoặc code.** Dùng `.env` (đã gitignore) kèm `.env.example`, hoặc `dotnet user-secrets`.

## Bước 3 — Kiểm tra

```powershell
python tools/check_readme.py
```

Script báo lỗi khi còn `{{PLACEHOLDER}}` chưa điền, link `#...` không khớp tiêu đề nào, hoặc đường dẫn/ảnh trỏ tới file không tồn tại. In `README.md: OK` là đạt.

Sau khi push, mở trang repo trên GitHub, bấm thử các link điều hướng và xem sơ đồ mermaid đã hiện chưa.

## Bước 4 — Mô tả và topics của repo

Bấm bánh răng ⚙ cạnh mục **About** trên trang repo.

**Description** — tiếng Anh, không emoji, theo mẫu:

```text
<Tên app> — <app làm gì> (<2–3 công nghệ chính>). UIT <MÃ MÔN> <Tên môn tiếng Anh> project.
```

Ví dụ: `Knock — homestay booking system with zero overbooking (React, Vite, Supabase). UIT SE100 Object-Oriented Software Development Methods project.`

**Topics** — đúng 10 tag, viết thường, nối bằng gạch ngang:

| Số tag | Nhóm | Ví dụ |
| :-- | :-- | :-- |
| 3 | Chung, repo nào cũng có | `uit` `university-project` `uit-se100` (mã môn) |
| 1 | Ngôn ngữ chính | `csharp` / `java` / `javascript` |
| 4 | Framework, CSDL, dịch vụ | `react` `supabase` `postgresql` `netlify` |
| 2 | Lĩnh vực của app | `booking-system` `homestay` |
