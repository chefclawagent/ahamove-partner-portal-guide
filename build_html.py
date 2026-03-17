#!/usr/bin/env python3
"""Build a self-contained HTML guide with embedded screenshots."""
import base64, os, sys

SCREENSHOTS_DIR = os.path.join(os.path.dirname(__file__), 'screenshots')

def img_b64(filename):
    path = os.path.join(SCREENSHOTS_DIR, filename)
    if not os.path.exists(path):
        return ''
    ext = filename.rsplit('.', 1)[-1].lower()
    mime = 'image/png' if ext == 'png' else 'image/jpeg'
    with open(path, 'rb') as f:
        data = base64.b64encode(f.read()).decode()
    return f'data:{mime};base64,{data}'

def figure(filename, caption, num):
    src = img_b64(filename)
    if not src:
        return f'<p class="img-missing">⚠️ Hình {num}: {caption} (file not found)</p>'
    return f'''<figure>
  <img src="{src}" alt="{caption}" loading="lazy">
  <figcaption>Hình {num}: {caption}</figcaption>
</figure>'''

CSS = '''
:root { --brand: #F5A623; --brand-dark: #E0941A; --text: #333; --bg: #fff; --sidebar-bg: #f8f8f8; --border: #e0e0e0; }
* { box-sizing: border-box; margin: 0; padding: 0; }
body { font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; color: var(--text); line-height: 1.7; display: flex; min-height: 100vh; }
nav.toc { width: 280px; min-width: 280px; background: var(--sidebar-bg); border-right: 1px solid var(--border); padding: 24px 16px; position: sticky; top: 0; height: 100vh; overflow-y: auto; }
nav.toc h2 { color: var(--brand-dark); font-size: 18px; margin-bottom: 16px; padding-bottom: 8px; border-bottom: 2px solid var(--brand); }
nav.toc a { display: block; padding: 6px 8px; color: #555; text-decoration: none; font-size: 14px; border-radius: 4px; margin-bottom: 2px; }
nav.toc a:hover { background: var(--brand); color: #fff; }
nav.toc a.sub { padding-left: 24px; font-size: 13px; color: #888; }
main { flex: 1; max-width: 900px; margin: 0 auto; padding: 32px 40px; }
h1 { color: var(--brand-dark); font-size: 32px; margin-bottom: 8px; border-bottom: 3px solid var(--brand); padding-bottom: 12px; }
h1 + p.subtitle { color: #666; font-size: 16px; margin-bottom: 32px; }
h2 { color: var(--brand-dark); font-size: 24px; margin-top: 40px; margin-bottom: 16px; padding-bottom: 6px; border-bottom: 1px solid var(--border); }
h3 { color: #444; font-size: 18px; margin-top: 24px; margin-bottom: 12px; }
p { margin-bottom: 12px; }
ul, ol { margin: 8px 0 16px 24px; }
li { margin-bottom: 6px; }
table { width: 100%; border-collapse: collapse; margin: 16px 0; font-size: 14px; }
th { background: var(--brand); color: #fff; padding: 10px 12px; text-align: left; font-weight: 600; }
td { padding: 8px 12px; border-bottom: 1px solid var(--border); }
tr:hover td { background: #fef9f0; }
.note { background: #fff8e1; border-left: 4px solid var(--brand); padding: 12px 16px; margin: 16px 0; border-radius: 0 4px 4px 0; font-size: 14px; }
.note strong { color: var(--brand-dark); }
.step { margin: 8px 0; padding: 8px 12px; background: #f9f9f9; border-radius: 4px; }
.step strong { color: var(--brand-dark); }
figure { margin: 20px 0; text-align: center; }
figure img { max-width: 100%; border: 2px solid var(--border); border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1); }
figcaption { color: #888; font-size: 13px; font-style: italic; margin-top: 8px; }
.flow { background: #f5f5f5; padding: 16px; border-radius: 8px; font-family: monospace; font-size: 14px; margin: 12px 0; text-align: center; letter-spacing: 1px; }
.divider { border: 0; border-top: 1px solid var(--border); margin: 32px 0; }
footer { margin-top: 40px; padding-top: 16px; border-top: 1px solid var(--border); color: #999; font-size: 13px; font-style: italic; }
@media print { nav.toc { display: none; } main { max-width: 100%; padding: 16px; } figure img { max-width: 80%; } }
@media (max-width: 768px) { body { flex-direction: column; } nav.toc { width: 100%; min-width: auto; height: auto; position: static; } main { padding: 16px 20px; } }
'''

html = f'''<!DOCTYPE html>
<html lang="vi">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Hướng Dẫn Sử Dụng Ahamove Partner Portal</title>
<style>{CSS}</style>
</head>
<body>
<nav class="toc">
  <h2>📋 Mục Lục</h2>
  <a href="#intro">1. Giới thiệu</a>
  <a href="#login">2. Đăng nhập</a>
  <a href="#orders">3. Lịch sử đơn hàng</a>
  <a href="#detail">4. Chi tiết đơn hàng</a>
  <a href="#filters">5. Bộ lọc & Tìm kiếm</a>
  <a href="#testing">6. Testing Tool</a>
  <a href="#addresses">7. Địa điểm đã lưu</a>
  <a href="#staff">8. Quản lý nhân viên</a>
  <a class="sub" href="#staff-add">Thêm nhân viên</a>
  <a class="sub" href="#staff-perm">Phân quyền</a>
  <a href="#api-account">9. Tài khoản tích hợp</a>
  <a class="sub" href="#api-update">Cập nhật thông tin</a>
  <a class="sub" href="#api-key">Lấy lại API Key</a>
  <a href="#sidebar">Menu điều hướng</a>
</nav>

<main>
<h1>Hướng Dẫn Sử Dụng Ahamove Partner Portal</h1>
<p class="subtitle">Tài liệu hướng dẫn chi tiết dành cho Đối tác tích hợp API với Ahamove</p>

<!-- 1. GIỚI THIỆU -->
<h2 id="intro">1. Giới thiệu</h2>
<p>Ahamove Partner Portal là trang quản lý dành cho Đối tác tích hợp API với Ahamove. Tại đây, Đối tác có thể:</p>
<ul>
  <li>Xem lịch sử đơn hàng được tạo thông qua API</li>
  <li>Phân quyền nhân viên quản lý đơn hàng</li>
  <li>Cấu hình tài khoản tích hợp API</li>
  <li>Quản lý địa điểm đã lưu</li>
  <li>Sử dụng Testing Tool để kiểm tra luồng đơn hàng (trên Staging)</li>
</ul>

<h3>Môi trường truy cập</h3>
<table>
  <tr><th>Môi trường</th><th>Link truy cập</th></tr>
  <tr><td><strong>Staging (Test)</strong></td><td><a href="https://partnerstg.ahamove.com/v3/records">partnerstg.ahamove.com/v3/records</a></td></tr>
  <tr><td><strong>Production (Thật)</strong></td><td><a href="https://partner.ahamove.com/v3/records">partner.ahamove.com/v3/records</a></td></tr>
</table>
<div class="note"><strong>⚠️ Lưu ý:</strong> Ahamove sẽ cấp sẵn quyền truy cập đối với tài khoản đã đăng ký thông tin tích hợp và gửi cùng API Key qua email của Đối tác.</div>

<!-- 2. ĐĂNG NHẬP -->
<h2 id="login">2. Đăng nhập</h2>
<div class="step"><strong>Bước 1:</strong> Truy cập link Partner Portal (Staging hoặc Production).</div>
<div class="step"><strong>Bước 2:</strong> Nhập số điện thoại đã đăng ký tích hợp với Ahamove.</div>
<div class="step"><strong>Bước 3:</strong> Xác nhận OTP và đăng nhập.</div>
<div class="note"><strong>⚠️ Lưu ý:</strong> Nếu muốn sử dụng tài khoản khác, Đối tác liên hệ Ahamove để được cấp quyền truy cập. Sau khi được cấp quyền, có thể đăng nhập và phân quyền cho các tài khoản khác.</div>

<!-- 3. LỊCH SỬ ĐƠN HÀNG -->
<h2 id="orders">3. Lịch sử đơn hàng</h2>
<p><strong>Đường dẫn:</strong> Menu bên trái → <strong>Lịch sử đơn hàng</strong> (hoặc truy cập <code>/records</code>)</p>
{figure('01-records-list.png', 'Màn hình danh sách đơn hàng', 1)}

<p>Trang này hiển thị tất cả đơn hàng được tạo từ API với các thông tin:</p>
<table>
  <tr><th>Cột</th><th>Mô tả</th></tr>
  <tr><td><strong>Mã đơn hàng</strong></td><td>Mã đơn Ahamove (ví dụ: #26INUMNO)</td></tr>
  <tr><td><strong>Đường đi</strong></td><td>Thông tin điểm lấy hàng và điểm giao hàng</td></tr>
  <tr><td><strong>Khởi tạo</strong></td><td>Thời gian tạo đơn + Tên/SĐT người tạo</td></tr>
  <tr><td><strong>Trạng thái</strong></td><td>Trạng thái hiện tại của đơn hàng</td></tr>
  <tr><td><strong>Phí giao hàng</strong></td><td>Tổng phí vận chuyển</td></tr>
  <tr><td><strong>Đối tác giao hàng</strong></td><td>Thông tin tài xế giao đơn</td></tr>
  <tr><td><strong>Thao tác</strong></td><td>Các hành động: xem chi tiết, testing tool...</td></tr>
</table>

<h3>Các tab trạng thái</h3>
<p>Phía trên bảng có các tab để lọc nhanh theo trạng thái:</p>
<ul>
  <li><strong>Tất cả</strong> — Hiển thị tất cả đơn</li>
  <li><strong>Chờ hẹn giờ</strong> — Đơn hẹn giờ chưa bắt đầu</li>
  <li><strong>Tìm tài xế</strong> — Đang tìm tài xế nhận đơn</li>
  <li><strong>Đã nhận</strong> — Tài xế đã nhận đơn</li>
  <li><strong>Đang giao</strong> — Đang trong quá trình giao</li>
  <li><strong>Hoàn thành</strong> — Giao thành công</li>
  <li><strong>Đã huỷ</strong> — Đơn bị huỷ</li>
</ul>

<!-- 4. CHI TIẾT ĐƠN HÀNG -->
<h2 id="detail">4. Chi tiết đơn hàng</h2>
<p><strong>Cách truy cập:</strong> Tại danh sách đơn hàng, click vào icon <strong>Chi tiết</strong> ở cột <strong>Thao tác</strong>.</p>
{figure('03-order-detail.png', 'Màn hình chi tiết đơn hàng', 2)}

<h3>Thông tin đơn hàng (bên trái)</h3>
<ul>
  <li><strong>Mã đơn hàng</strong> và loại dịch vụ</li>
  <li><strong>Thông tin tài xế giao hàng:</strong> Tên, SĐT</li>
  <li><strong>Thông tin đường đi:</strong> Khoảng cách, điểm lấy hàng → điểm giao hàng</li>
  <li><strong>Bảng phí vận chuyển:</strong> Phí điểm dừng, Phí khoảng cách, Tổng cộng, Hình thức thanh toán, COD</li>
</ul>

<h3>Lộ trình giao hàng & Callback (bên phải)</h3>
<ul>
  <li>Timeline các mốc thời gian từ <strong>Tạo đơn → Tìm tài xế → Nhận đơn → Giao hàng → Hoàn thành/Huỷ</strong></li>
  <li>Trạng thái callback webhook: <strong>Notifications success</strong> hoặc <strong>Notifications failed</strong></li>
  <li>Hỗ trợ gửi lại callback cho các status bị lỗi</li>
</ul>

<h3>Huỷ đơn hàng</h3>
<p>Đối tác có thể huỷ đơn ngay trên giao diện chi tiết:</p>
<div class="step"><strong>Bước 1:</strong> Vào xem chi tiết đơn hàng, ở góc phải có biểu tượng <strong>⋯</strong>, chọn <strong>Hủy đơn hàng</strong>.</div>
<div class="step"><strong>Bước 2:</strong> Nhập lý do hủy đơn và xác nhận <strong>Hủy</strong>.</div>
<div class="step"><strong>Bước 3:</strong> Theo dõi trạng thái đơn sau khi hủy ở tab <strong>Đã hủy</strong>.</div>
<div class="note"><strong>⚠️ Lưu ý:</strong> Chỉ các đơn ở trạng thái <strong>Chờ hẹn giờ</strong>, <strong>Tìm tài xế</strong>, và <strong>Đã nhận</strong> mới cho phép huỷ.</div>

<!-- 5. BỘ LỌC VÀ TÌM KIẾM -->
<h2 id="filters">5. Bộ lọc và Tìm kiếm đơn hàng</h2>
{figure('08-order-list-filters.jpg', 'Bộ lọc và tìm kiếm đơn hàng', 3)}

<h3>Bộ lọc thời gian</h3>
<p>Click vào nút ngày để mở dropdown với các tuỳ chọn:</p>
<ul>
  <li><strong>Hôm nay</strong> / <strong>Hôm qua</strong></li>
  <li><strong>7 ngày qua</strong> / <strong>30 ngày qua</strong></li>
  <li><strong>Tuần này</strong> / <strong>Tháng này</strong></li>
  <li><strong>Tùy chọn ngày</strong> — Chọn khoảng thời gian cụ thể</li>
  <li><strong>Tùy chọn tháng</strong> — Lọc theo tháng</li>
</ul>
<div class="note"><strong>⚠️ Lưu ý:</strong> Có thể lọc đơn hàng được tạo trong vòng <strong>5 tháng</strong> tính đến thời điểm hiện tại.</div>

<h3>Bộ lọc dịch vụ</h3>
<p>Dropdown <strong>"Chọn dịch vụ"</strong> để lọc theo loại dịch vụ (ví dụ: HAN-BIKE, Siêu Tốc...).</p>

<h3>Bộ lọc người giao hàng</h3>
<p>Dropdown <strong>"Chọn người giao hàng"</strong> để lọc đơn theo tài xế cụ thể.</p>

<h3>Tìm kiếm</h3>
<p>Thanh <strong>"Tìm kiếm trong bảng"</strong> hỗ trợ tìm theo:</p>
<ul>
  <li>Mã đơn hàng Ahamove (ví dụ: #26INUMNO)</li>
  <li>Mã theo dõi / tracking_number (ví dụ: 822FDFC4)</li>
  <li>Số điện thoại tài xế</li>
</ul>

<h3>Tuỳ chọn cột hiển thị</h3>
<p>Nút <strong>"7 columns selected"</strong> cho phép chọn/bỏ chọn các cột muốn hiển thị trong bảng.</p>

<!-- 6. TESTING TOOL -->
<h2 id="testing">6. Testing Tool <span style="color:#999;font-size:14px;">(Chỉ có trên Staging)</span></h2>
{figure('02-testing-tool.png', 'Màn hình Testing Tool', 4)}

<p>Testing Tool giúp Đối tác cập nhật trạng thái đơn hàng trong quá trình test API. <strong>Chỉ hoạt động trên môi trường Staging.</strong></p>
<p><strong>Cách truy cập:</strong> Tại danh sách đơn hàng → cột <strong>Thao tác</strong> → click icon Testing Tool.</p>

<h3>Luồng trạng thái đơn hàng</h3>
<div class="flow">Tạo đơn → Đang tìm tài xế (ASSIGNING) → Tài xế đã nhận (ACCEPTED) → Đang giao hàng (IN PROCESS) → Hoàn tất (COMPLETED)</div>

<h3>Các thao tác</h3>
<table>
  <tr><th>Nút</th><th>Chức năng</th></tr>
  <tr><td><strong>Tiếp tục</strong> (xanh dương)</td><td>Tự động chuyển sang trạng thái kế tiếp</td></tr>
  <tr><td><strong>Hủy đơn</strong> (cam)</td><td>Hủy đơn bởi khách hàng — chọn lý do hủy</td></tr>
  <tr><td><strong>Gán đơn</strong> (xanh lá)</td><td>Gán đơn cho tài xế cụ thể bằng SĐT</td></tr>
  <tr><td><strong>Tài xế hủy đơn</strong></td><td>Hủy đơn bởi tài xế — chọn lý do hủy</td></tr>
</table>

<h3>Gán đơn cho tài xế</h3>
<p><strong>Cách 1: Tài xế mặc định</strong></p>
<p>Khi đơn ở trạng thái <strong>Đang tìm tài xế</strong>, chọn <strong>Tiếp tục</strong> → hệ thống gán tài xế mặc định.</p>

<p><strong>Cách 2: Tài xế của Đối tác</strong></p>
<div class="step"><strong>Bước 1:</strong> Chọn <strong>Gán đơn</strong>, nhập SĐT tài xế đã cấu hình trên Staging.</div>
<div class="step"><strong>Bước 2:</strong> Mở ứng dụng tài xế (AhaSTG) và tìm đơn đã gán.</div>
<div class="step"><strong>Bước 3:</strong> Thao tác cập nhật trạng thái trên ứng dụng tài xế.</div>

<h3>Kiểm tra Callback/Webhook</h3>
<p>Phần <strong>Danh sách Callback</strong> hiển thị:</p>
<ul>
  <li>Status gửi callback (ASSIGNING, ACCEPTED, IN PROCESS, COMPLETED, CANCELLED...)</li>
  <li>Thời gian gửi callback</li>
  <li>Response Code từ hệ thống Đối tác (200 = thành công)</li>
  <li>Chi tiết request: URL, Headers (Authorization, Content-Type)</li>
</ul>
<div class="note"><strong>⚠️ Lưu ý:</strong> Với các callback bị lỗi (response code khác 200), Đối tác có thể <strong>gửi lại callback</strong> ở status tương ứng.</div>

<!-- 7. ĐỊA ĐIỂM ĐÃ LƯU -->
<h2 id="addresses">7. Địa điểm đã lưu</h2>
<p><strong>Đường dẫn:</strong> Menu bên trái → <strong>Địa điểm đã lưu</strong></p>
{figure('04-saved-addresses.png', 'Màn hình Địa điểm đã lưu', 5)}

<p>Tính năng này giúp Đối tác lưu trữ các địa chỉ thường dùng để tiện sử dụng khi tạo đơn.</p>
<table>
  <tr><th>Cột</th><th>Mô tả</th></tr>
  <tr><td><strong>Tên địa điểm</strong></td><td>Tên gợi nhớ (ví dụ: Work, Khách hàng thân thiết)</td></tr>
  <tr><td><strong>Địa chỉ</strong></td><td>Địa chỉ đầy đủ</td></tr>
  <tr><td><strong>Địa chỉ chi tiết</strong></td><td>Mô tả bổ sung (tầng, phòng...)</td></tr>
  <tr><td><strong>Tên người liên hệ</strong></td><td>Người nhận/gửi tại địa chỉ</td></tr>
  <tr><td><strong>Số điện thoại</strong></td><td>SĐT liên hệ</td></tr>
  <tr><td><strong>Thao tác</strong></td><td>Sửa / Xoá</td></tr>
</table>

<h3>Thêm địa điểm mới</h3>
<div class="step"><strong>Bước 1:</strong> Click nút <strong>"+ Thêm mới"</strong> (màu cam, góc phải trên).</div>
<div class="step"><strong>Bước 2:</strong> Điền thông tin: Tên địa điểm, Địa chỉ, Địa chỉ chi tiết, Tên người liên hệ, SĐT.</div>
<div class="step"><strong>Bước 3:</strong> Xác nhận <strong>Lưu</strong>.</div>

<h3>Sửa / Xoá địa điểm</h3>
<ul>
  <li>Click <strong>Sửa</strong> ở cột Thao tác để cập nhật thông tin.</li>
  <li>Click <strong>Xoá</strong> để xoá địa điểm khỏi danh sách.</li>
</ul>

<!-- 8. QUẢN LÝ NHÂN VIÊN -->
<h2 id="staff">8. Quản lý nhân viên</h2>
<p><strong>Đường dẫn:</strong> Menu bên trái → <strong>Quản lý nhân viên</strong></p>
{figure('05-user-permission-list.png', 'Danh sách nhân viên', 6)}

<h3>Danh sách nhân viên</h3>
<table>
  <tr><th>Cột</th><th>Mô tả</th></tr>
  <tr><td><strong>ID</strong></td><td>Số điện thoại nhân viên</td></tr>
  <tr><td><strong>Tên</strong></td><td>Tên nhân viên</td></tr>
  <tr><td><strong>Email</strong></td><td>Email nhân viên</td></tr>
  <tr><td><strong>Quyền</strong></td><td>Phân quyền hiện tại (Admin, hoặc quyền tuỳ chỉnh)</td></tr>
  <tr><td><strong>Trạng thái</strong></td><td>ACTIVATED / DEACTIVATED</td></tr>
  <tr><td><strong>Chi nhánh</strong></td><td>Chi nhánh được gán</td></tr>
  <tr><td><strong>Thao tác</strong></td><td>Nút Cập nhật</td></tr>
</table>

<h3>Các loại phân quyền</h3>
<table>
  <tr><th>Phân quyền</th><th>Chức năng</th></tr>
  <tr><td><strong>Quản lý đơn hàng</strong></td><td>Xem và theo dõi tất cả đơn hàng API</td></tr>
  <tr><td><strong>Quản lý nhân viên</strong></td><td>Quản lý danh sách và phân quyền nhân viên</td></tr>
  <tr><td><strong>Quản lý tài khoản tích hợp</strong></td><td>Quản lý cấu hình API</td></tr>
  <tr><td><strong>Cập nhật đơn hàng của tôi</strong></td><td>Chỉ huỷ đơn do mình tạo</td></tr>
  <tr><td><strong>Cập nhật tất cả đơn hàng</strong></td><td>Huỷ được tất cả đơn của Partner</td></tr>
  <tr><td><strong>Thống kê</strong></td><td>Xem dashboard thống kê</td></tr>
</table>

<h3 id="staff-add">Thêm nhân viên mới</h3>
<div class="step"><strong>Bước 1:</strong> Click nút <strong>"+ Thêm"</strong> trên trang Quản lý nhân viên.</div>
<div class="step"><strong>Bước 2:</strong> Nhập <strong>số điện thoại</strong> nhân viên vào mục ID. Nhân viên cần có tài khoản Ahamove. Khi nhập đúng, <strong>Tên</strong> và <strong>Email</strong> tự động điền.</div>
<div class="step"><strong>Bước 3:</strong> Chọn <strong>loại phân quyền</strong> để cấp cho nhân viên.</div>
<div class="step"><strong>Bước 4:</strong> Xác nhận <strong>Lưu</strong>.</div>

<h3 id="staff-perm">Cập nhật phân quyền</h3>
{figure('06-user-permission-update.png', 'Cập nhật phân quyền nhân viên', 7)}
<div class="step"><strong>Bước 1:</strong> Click <strong>Cập nhật</strong> ở dòng thông tin nhân viên.</div>
<div class="step"><strong>Bước 2:</strong> Modal hiển thị ID, Tên, Email và dropdown chọn quyền.</div>
<div class="step"><strong>Bước 3:</strong> Chọn quyền mới và nhấn <strong>Lưu</strong>.</div>
<div class="note"><strong>⚠️ Lưu ý:</strong> Chỉ nhân viên có quyền <strong>Quản lý nhân viên</strong> mới có thể cập nhật phân quyền cho người khác.</div>

<h3>Tạo phân quyền mới</h3>
<div class="step"><strong>Bước 1:</strong> Click <strong>"Quản lý phân quyền"</strong> trên trang Quản lý nhân viên.</div>
<div class="step"><strong>Bước 2:</strong> Nhập tên quyền mới (ví dụ: "Nhân viên theo dõi đơn").</div>
<div class="step"><strong>Bước 3:</strong> Tích chọn các tính năng được phép sử dụng.</div>
<div class="step"><strong>Bước 4:</strong> Nhấn <strong>Lưu</strong>.</div>

<h3>Xoá phân quyền</h3>
<p>Chọn biểu tượng <strong>⋯</strong> ở góc trái bên dưới → nhập tên quyền muốn xoá → xác nhận.</p>

<!-- 9. TÀI KHOẢN TÍCH HỢP -->
<h2 id="api-account">9. Tài khoản tích hợp (API Account)</h2>
<p><strong>Đường dẫn:</strong> Menu bên trái → <strong>Tài khoản tích hợp</strong></p>
<p>Trang này giúp Đối tác quản lý thông tin đã đăng ký tích hợp với Ahamove.</p>

<h3>Thông tin hiển thị</h3>
<table>
  <tr><th>Trường</th><th>Mô tả</th></tr>
  <tr><td><strong>ID</strong></td><td>Mã định danh Đối tác (readonly)</td></tr>
  <tr><td><strong>Tên Hợp Pháp Công Ty</strong></td><td>Tên chính thức đăng ký kinh doanh</td></tr>
  <tr><td><strong>Tên Nhãn Hiệu</strong></td><td>Tên thương hiệu</td></tr>
  <tr><td><strong>Số điện thoại</strong></td><td>SĐT đăng ký tích hợp</td></tr>
  <tr><td><strong>Email</strong></td><td>Email nhận thông tin tích hợp</td></tr>
  <tr><td><strong>Webhook URL</strong></td><td>URL nhận callback từ Ahamove</td></tr>
</table>

<h3 id="api-update">Cập nhật thông tin</h3>
{figure('07-api-account-update.jpg', 'Cập nhật tài khoản tích hợp', 8)}
<div class="step"><strong>Bước 1:</strong> Click nút <strong>"Cập nhật"</strong> (góc phải trên, màu cam).</div>
<div class="step"><strong>Bước 2:</strong> Modal hiển thị form: Tên Công Ty, Tên Nhãn Hiệu, SĐT, Email, Webhook URL, và các trường Auth (Auth Body, Auth URL, Auth Token, Auth Header, Auth Scheme).</div>
<div class="step"><strong>Bước 3:</strong> Cập nhật thông tin và nhấn <strong>Lưu</strong>.</div>
<div class="note"><strong>⚠️ Lưu ý:</strong> Trường hợp Đối tác dùng authentication dạng <strong>API-KEY</strong> hoặc <strong>BASIC-AUTH</strong> cho webhook, Ahamove đề xuất liên hệ Ahamove để được hỗ trợ cập nhật.</div>

<h3 id="api-key">Lấy lại API Key</h3>
<p>Nếu đã làm mất API Key:</p>
<div class="step"><strong>Bước 1:</strong> Vào giao diện <strong>Cập nhật tài khoản</strong>.</div>
<div class="step"><strong>Bước 2:</strong> Tích chọn <strong>"Gửi email"</strong>.</div>
<div class="step"><strong>Bước 3:</strong> Nhấn <strong>Lưu</strong>. API Key sẽ được gửi đến email đã đăng ký.</div>

<hr class="divider">

<!-- SIDEBAR -->
<h2 id="sidebar">Menu điều hướng (Sidebar)</h2>
<p>Sidebar bên trái hiển thị các mục:</p>
<ol>
  <li><strong>Lịch sử đơn hàng</strong> — Danh sách đơn hàng thường</li>
  <li><strong>Lịch sử đơn hàng kho</strong> — Đơn hàng Warehouse</li>
  <li><strong>Dashboard</strong> — Thống kê tổng quan</li>
  <li><strong>Địa điểm đã lưu</strong> — Quản lý địa chỉ thường dùng</li>
  <li><strong>Quản lý nhân viên</strong> — Phân quyền nhân viên</li>
  <li><strong>Tài khoản tích hợp</strong> — Cấu hình API</li>
  <li><strong>Đăng xuất</strong> — Thoát khỏi hệ thống</li>
</ol>
<div class="note"><strong>💡 Tip:</strong> Click icon ☰ (hamburger menu) để mở rộng sidebar hiển thị tên các mục.</div>

<footer>
  <p>Tài liệu được tạo dựa trên Ahamove Partner Portal (Staging) — Tháng 3/2026</p>
  <p>Tham khảo thêm: <a href="https://developers.ahamove.com/partner/introduction">developers.ahamove.com/partner/introduction</a></p>
</footer>
</main>
</body>
</html>'''

output = os.path.join(os.path.dirname(__file__), 'partner-portal-guide.html')
with open(output, 'w', encoding='utf-8') as f:
    f.write(html)
print(f'Saved: {output}')
print(f'Size: {os.path.getsize(output) / 1024 / 1024:.1f} MB')
