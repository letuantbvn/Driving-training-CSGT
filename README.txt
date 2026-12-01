MỞ WEB: nhấp đúp index.html (offline). Có mục lục, tìm kiếm, các mô phỏng tương tác, sơ đồ chạy từng bước và nút in. Không cần Internet.
TẠO LẠI: python build.py (yêu cầu Pillow đã có trên máy). Nguồn duy nhất: bao-cao-nguon.txt, là bản phân tích đã cung cấp. Không sửa tệp gốc.
MÔ PHỎNG: chỉ minh họa; không dùng để xác định khoảng cách vận hành, giới hạn lật hoặc quy trình phanh khẩn cấp. Nội dung pháp lý cần xác minh trước khi dùng chính thức.

UI v2: open index.html or Mo-web.bat. To regenerate: python build.py then python upgrade-ui.py. To restore original UI: copy index.v1.html over index.html. Browser QA: python verify-ui-v2.py (Playwright and Edge).

TRA CỨU KÝ HIỆU (01/12/2026): Mở index.html, chọn Tra mã trên thanh trên hoặc Tra cứu ký hiệu trong mục lục. Ctrl+Shift+K mở tra cứu; Esc đóng. 104 mục, gồm 46 mã câu hỏi và nguồn, không chứa đáp án hoặc URL hồ sơ riêng. Tìm theo mã, từ khóa không dấu, hoặc dán cả cụm nguồn; lọc nhóm, sao chép kết quả. Đường dẫn Final trong kết quả là thư mục Khung chương trình/Final thuộc dự án CSGT. Chạy offline.
Nguồn dữ liệu: Khung chương trình/Final/06-Tra-cuu-ky-hieu-va-nguon.docx và trường id/src trong ngan-hang-cau-hoi.json. Tệp glossary-data.js, glossary-ui.js, glossary-ui.css cần đi cùng index.html. Sau khi tái tạo báo cáo bằng build.py và upgrade-ui.py, chạy python install-glossary.py để cài lại tính năng và đồng bộ nguồn (cần python-docx, tài liệu nguồn trên máy nội bộ). Kiểm thử: python verify-glossary.py và python verify-ui-v2.py; đã đạt trên Edge headless 1440px và 390px. Không tự công khai dữ liệu hay push repository.
