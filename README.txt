MỞ WEB: nhấp đúp index.html (offline). Có mục lục, tìm kiếm, các mô phỏng tương tác, sơ đồ chạy từng bước và nút in. Không cần Internet.
TẠO LẠI: python build.py (yêu cầu Pillow đã có trên máy). Nguồn duy nhất: bao-cao-nguon.txt, là bản phân tích đã cung cấp. Không sửa tệp gốc.
MÔ PHỎNG: chỉ minh họa; không dùng để xác định khoảng cách vận hành, giới hạn lật hoặc quy trình phanh khẩn cấp. Nội dung pháp lý cần xác minh trước khi dùng chính thức.

UI v2: open index.html or Mo-web.bat. To regenerate: python build.py then python upgrade-ui.py. To restore original UI: copy index.v1.html over index.html. Browser QA: python verify-ui-v2.py (Playwright and Edge).
