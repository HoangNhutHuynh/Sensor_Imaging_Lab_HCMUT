# Sensor and Imaging Lab — website

Website tĩnh thuần HTML/CSS/JS, không cần build, không cần Node/Ruby. Đưa lên GitHub Pages là chạy.

Nội dung lấy từ lý lịch khoa học của PGS. TS. Trần Trung Nghĩa (`002730_BK.docx`): 121 công bố,
15 đề tài, 4 giải thưởng, thông tin đào tạo và chuyển giao công nghệ.

## Những chỗ vẫn cần bạn kiểm tra

- **Chức danh thành viên** trong `members.html` — hiện suy ra từ đồng tác giả, cần sửa lại cho đúng (NCS / học viên / trợ lý nghiên cứu).
- **Link Google Scholar** — đang để `https://scholar.google.com/`, thay bằng link hồ sơ thật.
- **Ảnh** — chưa có ảnh nào, xem mục 5 bên dưới.
- **Số liệu trang chủ** (121 / 17 / 15 / 69) — đúng theo lý lịch tính đến 8/2026, nhớ cập nhật khi có bài mới.

---

## 1. Đưa lên GitHub Pages (~5 phút)

**Cách A — kéo thả trên web (không cần cài Git):**

1. Tạo tài khoản GitHub, bấm **New repository**.
2. Đặt tên repo là `<tên-tài-khoản>.github.io` (ví dụ `nguyenvana.github.io`) → website sẽ ở địa chỉ `https://nguyenvana.github.io`.
   Nếu muốn đặt tên khác (ví dụ `sail`), địa chỉ sẽ là `https://nguyenvana.github.io/sail/`.
3. Chọn **Public**, bấm **Create repository**.
4. Bấm **uploading an existing file** → kéo thả **toàn bộ nội dung bên trong** thư mục này (index.html, research.html, ..., thư mục `assets/`). Lưu ý: kéo phần bên trong, không kéo cả thư mục cha.
5. Bấm **Commit changes**.
6. Vào **Settings → Pages** → mục *Build and deployment*, chọn Source = **Deploy from a branch**, Branch = **main**, folder = **/ (root)** → **Save**.
7. Đợi 1–2 phút, tải lại trang Settings → Pages để lấy link.

**Cách B — dùng Git:**

```bash
cd lab-website
git init
git add .
git commit -m "Khoi tao website lab"
git branch -M main
git remote add origin https://github.com/<tài-khoản>/<repo>.git
git push -u origin main
```

Rồi làm bước 6 ở trên.

---

## 2. Gắn tên miền riêng (tuỳ chọn)

Nếu trường cấp cho bạn tên miền dạng `lab.truongabc.edu.vn`:

1. Tạo file tên `CNAME` (không có đuôi) ở thư mục gốc repo, nội dung đúng một dòng: `lab.truongabc.edu.vn`
2. Nhờ bộ phận IT của trường thêm bản ghi DNS: `CNAME` trỏ `lab` → `<tài-khoản>.github.io`
3. Vào **Settings → Pages**, nhập tên miền và bật **Enforce HTTPS**.

---

## 3. Những chỗ cần sửa nội dung

| Cần thay | Nằm ở đâu |
|---|---|
| Link Google Scholar (`https://scholar.google.com/`) | footer mọi trang, `contact.html`, `publications.html` |
| Chức danh thành viên | `members.html` |
| Ảnh chân dung | `members.html` (xem mục 5) |
| Số liệu trang chủ (121 / 17 / 15 / 69) | `index.html`, khối `.stat` |
| Tin tức | `index.html`, khối `.news-item` |
| Danh mục bài báo | `assets/js/publications.js` (xem mục 4) |

Mẹo: mở thư mục bằng VS Code, dùng **Ctrl+Shift+H** (Find & Replace toàn bộ thư mục) để thay một lượt
các chuỗi lặp ở header/footer của cả 5 trang.

---

## 4. Cập nhật danh mục công bố

File `assets/js/publications.js` **được sinh tự động** từ lý lịch. Có hai cách cập nhật:

**Cách A — cập nhật lý lịch rồi sinh lại (khuyến nghị):**

```bash
pip install python-docx
python tools/gen_publications.py duong/dan/ly-lich-moi.docx
python build_standalone.py          # đồng bộ bản standalone/
```

Script đọc bảng 8–11 trong file .docx (tạp chí quốc tế, tạp chí trong nước, hội nghị quốc tế,
hội nghị trong nước), tự tách năm, chỉ số ISI/Scopus, điểm IF và gắn thẻ chủ đề theo từ khoá.

**Cách B — thêm tay một bài:** chèn khối sau vào đầu mảng `PUBLICATIONS`:

```js
{
  "year": 2026,
  "kind": "intl-journal",              // intl-journal | intl-conf | dom-journal | dom-conf
  "citation": "Tác giả A, Tác giả B, Tên bài báo, Tên tạp chí, vol, trang, 2026",
  "index": "Web of Science: SCIE",
  "if": 3.9,
  "tags": ["EIT", "AI"]                // EIT | MWT | AI | Optics | Sensing | Laser
},
```

Lưu ý: sinh lại bằng cách A sẽ **ghi đè** các bài thêm tay ở cách B.

### Chỉnh cách gắn thẻ chủ đề

Sửa biến `TOPICS` trong `tools/gen_publications.py`. Mỗi dòng là một cặp `(tên thẻ, biểu thức từ khoá)`.
Thêm chủ đề mới thì nhớ thêm nhãn vào `TOPIC_LABEL` và một nút `<button class="chip" data-filter="...">`
trong `publications.html`.

Hiện có **16 bài** không khớp chủ đề nào (cơ học tính toán, CFD, thiết bị chỉnh hình, hạt nhân) —
chúng nằm ở tab **Other**.

### Tên tác giả được in đậm

Danh sách các cách viết tên nằm ở biến `PI_VARIANTS` trong script, xuất ra thành `HIGHLIGHT_AUTHORS`.
Hiện in đậm được 120/121 bài; bài còn lại (2007, ký tên "R.Tran") cần thêm biến thể nếu muốn.

---

## 5. Thêm ảnh

Tạo thư mục `assets/img/`, bỏ ảnh vào đó.

Ảnh chân dung thành viên — trong `members.html`, thay:

```html
<div class="avatar placeholder">NH</div>
```

bằng:

```html
<img class="avatar" src="assets/img/ttnghia.jpg" alt="Tran Trung Nghia">
```

Nên cắt ảnh vuông ~400×400 px và nén xuống dưới 150 KB (dùng squoosh.app).

---

## 6. Đổi màu thương hiệu

Mở `assets/css/style.css`, sửa phần đầu:

```css
:root {
  --accent:   #0b5fa5;   /* màu chính */
  --accent-2: #0d9488;   /* màu phụ, dùng cho gradient */
}
```

Khối `html[data-theme="dark"]` ngay bên dưới là màu cho giao diện tối — nhớ chọn màu sáng hơn để đủ tương phản trên nền tối.

---

## 7. Xem thử trên máy

Mở thẳng `index.html` bằng trình duyệt là được. Nếu muốn giống môi trường thật:

```bash
cd lab-website
python -m http.server 8000
# mở http://localhost:8000
```

**Nếu trang hiện ra không có định dạng** (chữ đen trên nền trắng, không màu): đó là do file HTML bị tách khỏi thư mục `assets/`. Trang cần nằm cùng cấp với `assets/` mới nạp được CSS. Trường hợp cần gửi một file HTML đơn lẻ cho ai đó, dùng bản trong thư mục `standalone/` — CSS và JS đã nhúng sẵn bên trong.

## 8. Thư mục `standalone/`

Bản sao của 5 trang với CSS/JS nhúng thẳng vào file, mỗi trang tự chạy độc lập. Dùng để xem nhanh hoặc gửi qua email.

Sau khi sửa nội dung ở thư mục gốc, chạy lại để đồng bộ:

```bash
python build_standalone.py
```

Lưu ý: **đừng sửa trực tiếp trong `standalone/`** — mọi thay đổi sẽ mất khi chạy lại lệnh trên. Luôn sửa ở thư mục gốc. Khi deploy lên GitHub Pages thì dùng bản gốc, không dùng `standalone/`.

---

## Cấu trúc thư mục

```
lab-website/
├── index.html            Trang chủ (hero, 6 hướng NC, tin tức)
├── research.html         6 hướng nghiên cứu + đề tài đang triển khai
├── publications.html     121 công bố, lọc theo loại và chủ đề
├── members.html          PI, thành viên, cộng tác viên, học viên, giải thưởng
├── contact.html          Liên hệ, tuyển sinh, chuyển giao công nghệ
├── .nojekyll             Tắt Jekyll trên GitHub Pages
├── README.md             File này
├── build_standalone.py   Tạo bản một-file trong standalone/
├── standalone/           Bản tự chạy độc lập (sinh tự động, đừng sửa tay)
├── tools/
│   └── gen_publications.py   Sinh publications.js từ file lý lịch .docx
└── assets/
    ├── css/style.css     Toàn bộ giao diện, có dark mode
    └── js/
        ├── main.js           Dark mode, menu mobile
        └── publications.js   Dữ liệu 121 công bố (sinh tự động)
```
