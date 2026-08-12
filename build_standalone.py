#!/usr/bin/env python3
"""
Tạo bản "một file" của từng trang: nhúng thẳng CSS và JS vào trong HTML.

Dùng khi nào?
  - Muốn xem thử nhanh mà không cần chạy web server.
  - Muốn gửi một file HTML duy nhất cho đồng nghiệp qua email.

Không cần cho GitHub Pages — bản nhiều file ở thư mục gốc đã chạy tốt.

Chạy:  python build_standalone.py
Kết quả: thư mục standalone/
"""

import pathlib
import re


ROOT = pathlib.Path(__file__).parent
OUT = ROOT / "standalone"

PAGES = ["index.html", "research.html", "publications.html",
         "members.html", "contact.html"]


def read(rel):
    return (ROOT / rel).read_text(encoding="utf-8")


def inline(html):
    """Thay <link rel=stylesheet href=...> và <script src=...> bằng nội dung thật."""

    def css_repl(m):
        href = m.group(1)
        if href.startswith("http"):
            return m.group(0)            # giữ nguyên font từ Google Fonts
        return "<style>\n" + read(href) + "\n</style>"

    def js_repl(m):
        src = m.group(1)
        if src.startswith("http"):
            return m.group(0)
        return "<script>\n" + read(src) + "\n</script>"

    html = re.sub(r'<link[^>]*rel="stylesheet"[^>]*href="([^"]+)"[^>]*>',
                  css_repl, html)
    html = re.sub(r'<script[^>]*src="([^"]+)"[^>]*>\s*</script>',
                  js_repl, html)
    return html


def main():
    # Ghi đè thay vì xoá thư mục — một số ổ đĩa mạng / thư mục đồng bộ không cho xoá file.
    OUT.mkdir(exist_ok=True)

    for page in PAGES:
        html = inline(read(page))
        (OUT / page).write_text(html, encoding="utf-8")

        # kiểm tra: không còn tham chiếu tới file cục bộ nào
        leftovers = re.findall(r'(?:href|src)="(assets/[^"]+)"', html)
        status = "CÒN SÓT: " + ", ".join(leftovers) if leftovers else "ok"
        print(f"{page:22s} {len(html)/1024:6.1f} KB   {status}")

    print(f"\nXong. Mở {OUT / 'index.html'} bằng trình duyệt.")


if __name__ == "__main__":
    main()
