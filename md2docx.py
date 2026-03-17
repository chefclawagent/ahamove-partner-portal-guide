#!/usr/bin/env python3
"""Convert the partner portal guide markdown to a formatted .docx file."""
import re
from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH

def add_heading(doc, text, level):
    h = doc.add_heading(text, level=level)
    return h

def add_table(doc, headers, rows):
    table = doc.add_table(rows=1 + len(rows), cols=len(headers))
    table.style = 'Light Grid Accent 1'
    # Headers
    for i, header in enumerate(headers):
        cell = table.rows[0].cells[i]
        cell.text = header
        for p in cell.paragraphs:
            for run in p.runs:
                run.bold = True
    # Rows
    for r_idx, row in enumerate(rows):
        for c_idx, val in enumerate(row):
            table.rows[r_idx + 1].cells[c_idx].text = val
    doc.add_paragraph()

def add_note(doc, text):
    p = doc.add_paragraph()
    run = p.add_run("⚠️ Lưu ý: ")
    run.bold = True
    run.font.color.rgb = RGBColor(0xE6, 0x5C, 0x00)
    p.add_run(text)

def add_step(doc, step_num, text):
    p = doc.add_paragraph()
    run = p.add_run(f"Bước {step_num}: ")
    run.bold = True
    p.add_run(text)

def main():
    doc = Document()
    
    # Title
    title = doc.add_heading('Hướng Dẫn Sử Dụng Ahamove Partner Portal', level=0)
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    doc.add_paragraph('Tài liệu hướng dẫn chi tiết dành cho Đối tác tích hợp API với Ahamove')
    doc.add_paragraph()
    
    # TOC
    add_heading(doc, 'Mục Lục', 1)
    toc_items = [
        '1. Giới thiệu',
        '2. Đăng nhập',
        '3. Lịch sử đơn hàng',
        '4. Chi tiết đơn hàng',
        '5. Bộ lọc và Tìm kiếm đơn hàng',
        '6. Testing Tool (Staging)',
        '7. Địa điểm đã lưu',
        '8. Quản lý nhân viên',
        '9. Tài khoản tích hợp (API Account)',
    ]
    for item in toc_items:
        doc.add_paragraph(item, style='List Number')
    doc.add_page_break()
    
    # Section 1
    add_heading(doc, '1. Giới thiệu', 1)
    doc.add_paragraph('Ahamove Partner Portal là trang quản lý dành cho Đối tác tích hợp API với Ahamove. Tại đây, Đối tác có thể:')
    features = [
        'Xem lịch sử đơn hàng được tạo thông qua API',
        'Phân quyền nhân viên quản lý đơn hàng',
        'Cấu hình tài khoản tích hợp API',
        'Quản lý địa điểm đã lưu',
        'Sử dụng Testing Tool để kiểm tra luồng đơn hàng (trên Staging)',
    ]
    for f in features:
        doc.add_paragraph(f, style='List Bullet')
    
    add_heading(doc, 'Môi trường truy cập', 2)
    add_table(doc, ['Môi trường', 'Link truy cập'], [
        ['Staging (Test)', 'https://partnerstg.ahamove.com/v3/records'],
        ['Production (Thật)', 'https://partner.ahamove.com/v3/records'],
    ])
    add_note(doc, 'Ahamove sẽ cấp sẵn quyền truy cập đối với tài khoản đã đăng ký thông tin tích hợp và gửi cùng API Key qua email của Đối tác.')
    
    # Section 2
    add_heading(doc, '2. Đăng nhập', 1)
    add_step(doc, 1, 'Truy cập link Partner Portal (Staging hoặc Production).')
    add_step(doc, 2, 'Nhập số điện thoại đã đăng ký tích hợp với Ahamove.')
    add_step(doc, 3, 'Xác nhận OTP và đăng nhập.')
    add_note(doc, 'Nếu muốn sử dụng tài khoản khác, Đối tác liên hệ Ahamove để được cấp quyền truy cập. Sau khi được cấp quyền, có thể đăng nhập và phân quyền cho các tài khoản khác.')
    
    # Section 3
    add_heading(doc, '3. Lịch sử đơn hàng', 1)
    doc.add_paragraph('Đường dẫn: Menu bên trái → Lịch sử đơn hàng (hoặc truy cập /records)')
    p = doc.add_paragraph()
    run = p.add_run('📸 Hình 1: Màn hình danh sách đơn hàng')
    run.italic = True
    run.font.color.rgb = RGBColor(0x66, 0x66, 0x66)
    
    doc.add_paragraph('Trang này hiển thị tất cả đơn hàng được tạo từ API với các thông tin:')
    add_table(doc, ['Cột', 'Mô tả'], [
        ['Mã đơn hàng', 'Mã đơn Ahamove (ví dụ: #26INUMNO)'],
        ['Đường đi', 'Thông tin điểm lấy hàng và điểm giao hàng'],
        ['Khởi tạo', 'Thời gian tạo đơn + Tên/SĐT người tạo'],
        ['Trạng thái', 'Trạng thái hiện tại của đơn hàng'],
        ['Phí giao hàng', 'Tổng phí vận chuyển'],
        ['Đối tác giao hàng', 'Thông tin tài xế giao đơn'],
        ['Thao tác', 'Các hành động: xem chi tiết, testing tool...'],
    ])
    
    add_heading(doc, 'Các tab trạng thái', 2)
    tabs = [
        ('Tất cả', 'Hiển thị tất cả đơn'),
        ('Chờ hẹn giờ', 'Đơn hẹn giờ chưa bắt đầu'),
        ('Tìm tài xế', 'Đang tìm tài xế nhận đơn'),
        ('Đã nhận', 'Tài xế đã nhận đơn'),
        ('Đang giao', 'Đang trong quá trình giao'),
        ('Hoàn thành', 'Giao thành công'),
        ('Đã huỷ', 'Đơn bị huỷ'),
    ]
    for name, desc in tabs:
        p = doc.add_paragraph(style='List Bullet')
        run = p.add_run(f'{name}')
        run.bold = True
        p.add_run(f' — {desc}')
    
    # Section 4
    add_heading(doc, '4. Chi tiết đơn hàng', 1)
    doc.add_paragraph('Cách truy cập: Tại danh sách đơn hàng, click vào icon Chi tiết ở cột Thao tác.')
    p = doc.add_paragraph()
    run = p.add_run('📸 Hình 3: Màn hình chi tiết đơn hàng')
    run.italic = True
    run.font.color.rgb = RGBColor(0x66, 0x66, 0x66)
    
    add_heading(doc, 'Thông tin đơn hàng (bên trái)', 2)
    info_items = [
        'Mã đơn hàng và loại dịch vụ',
        'Thông tin tài xế giao hàng: Tên, SĐT',
        'Thông tin đường đi: Khoảng cách, điểm lấy hàng → điểm giao hàng',
        'Bảng phí vận chuyển: Phí điểm dừng, Phí khoảng cách, Tổng cộng, Hình thức thanh toán, COD',
    ]
    for item in info_items:
        doc.add_paragraph(item, style='List Bullet')
    
    add_heading(doc, 'Lộ trình giao hàng & Callback (bên phải)', 2)
    callback_items = [
        'Timeline các mốc thời gian từ Tạo đơn → Tìm tài xế → Nhận đơn → Giao hàng → Hoàn thành/Huỷ',
        'Trạng thái callback webhook: Notifications success hoặc Notifications failed',
        'Hỗ trợ gửi lại callback cho các status bị lỗi',
    ]
    for item in callback_items:
        doc.add_paragraph(item, style='List Bullet')
    
    add_heading(doc, 'Huỷ đơn hàng', 2)
    doc.add_paragraph('Đối tác có thể huỷ đơn ngay trên giao diện chi tiết:')
    add_step(doc, 1, 'Vào xem chi tiết đơn hàng, ở góc phải có biểu tượng ⋯, chọn Hủy đơn hàng.')
    add_step(doc, 2, 'Nhập lý do hủy đơn và xác nhận Hủy.')
    add_step(doc, 3, 'Theo dõi trạng thái đơn sau khi hủy ở tab Đã hủy.')
    add_note(doc, 'Chỉ các đơn ở trạng thái Chờ hẹn giờ, Tìm tài xế, và Đã nhận mới cho phép huỷ.')
    
    # Section 5
    add_heading(doc, '5. Bộ lọc và Tìm kiếm đơn hàng', 1)
    p = doc.add_paragraph()
    run = p.add_run('📸 Hình 8: Bộ lọc và tìm kiếm đơn hàng')
    run.italic = True
    run.font.color.rgb = RGBColor(0x66, 0x66, 0x66)
    
    add_heading(doc, 'Bộ lọc thời gian', 2)
    doc.add_paragraph('Click vào nút ngày để mở dropdown với các tuỳ chọn:')
    time_filters = ['Hôm nay / Hôm qua', '7 ngày qua / 30 ngày qua', 'Tuần này / Tháng này', 'Tùy chọn ngày — Chọn khoảng thời gian cụ thể', 'Tùy chọn tháng — Lọc theo tháng']
    for f in time_filters:
        doc.add_paragraph(f, style='List Bullet')
    add_note(doc, 'Có thể lọc đơn hàng được tạo trong vòng 5 tháng tính đến thời điểm hiện tại.')
    
    add_heading(doc, 'Bộ lọc dịch vụ', 2)
    doc.add_paragraph('Dropdown "Chọn dịch vụ" để lọc theo loại dịch vụ (ví dụ: HAN-BIKE, Siêu Tốc...).')
    
    add_heading(doc, 'Bộ lọc người giao hàng', 2)
    doc.add_paragraph('Dropdown "Chọn người giao hàng" để lọc đơn theo tài xế cụ thể.')
    
    add_heading(doc, 'Tìm kiếm', 2)
    doc.add_paragraph('Thanh "Tìm kiếm trong bảng" hỗ trợ tìm theo:')
    search_items = ['Mã đơn hàng Ahamove (ví dụ: #26INUMNO)', 'Mã theo dõi / tracking_number (ví dụ: 822FDFC4)', 'Số điện thoại tài xế']
    for s in search_items:
        doc.add_paragraph(s, style='List Bullet')
    
    add_heading(doc, 'Tuỳ chọn cột hiển thị', 2)
    doc.add_paragraph('Nút "7 columns selected" cho phép chọn/bỏ chọn các cột muốn hiển thị trong bảng.')
    
    # Section 6
    doc.add_page_break()
    add_heading(doc, '6. Testing Tool (Chỉ có trên Staging)', 1)
    p = doc.add_paragraph()
    run = p.add_run('📸 Hình 2: Màn hình Testing Tool')
    run.italic = True
    run.font.color.rgb = RGBColor(0x66, 0x66, 0x66)
    
    doc.add_paragraph('Testing Tool giúp Đối tác cập nhật trạng thái đơn hàng trong quá trình test API. Chỉ hoạt động trên môi trường Staging.')
    doc.add_paragraph('Cách truy cập: Tại danh sách đơn hàng → cột Thao tác → click icon Testing Tool.')
    
    add_heading(doc, 'Luồng trạng thái đơn hàng', 2)
    doc.add_paragraph('Tạo đơn → Đang tìm tài xế (ASSIGNING) → Tài xế đã nhận (ACCEPTED) → Đang giao hàng (IN PROCESS) → Hoàn tất (COMPLETED)')
    
    add_heading(doc, 'Các thao tác', 2)
    add_table(doc, ['Nút', 'Chức năng'], [
        ['Tiếp tục (xanh dương)', 'Tự động chuyển sang trạng thái kế tiếp'],
        ['Hủy đơn (cam)', 'Hủy đơn bởi khách hàng — chọn lý do hủy'],
        ['Gán đơn (xanh lá)', 'Gán đơn cho tài xế cụ thể bằng SĐT'],
        ['Tài xế hủy đơn', 'Hủy đơn bởi tài xế — chọn lý do hủy'],
    ])
    
    add_heading(doc, 'Gán đơn cho tài xế', 2)
    p = doc.add_paragraph()
    run = p.add_run('Cách 1: Tài xế mặc định')
    run.bold = True
    doc.add_paragraph('Khi đơn ở trạng thái Đang tìm tài xế, chọn Tiếp tục → hệ thống gán tài xế mặc định.')
    
    p = doc.add_paragraph()
    run = p.add_run('Cách 2: Tài xế của Đối tác')
    run.bold = True
    add_step(doc, 1, 'Chọn Gán đơn, nhập SĐT tài xế đã cấu hình trên Staging.')
    add_step(doc, 2, 'Mở ứng dụng tài xế (AhaSTG) và tìm đơn đã gán.')
    add_step(doc, 3, 'Thao tác cập nhật trạng thái trên ứng dụng tài xế.')
    
    add_heading(doc, 'Kiểm tra Callback/Webhook', 2)
    doc.add_paragraph('Phần Danh sách Callback hiển thị:')
    callback_info = [
        'Status gửi callback (ASSIGNING, ACCEPTED, IN PROCESS, COMPLETED, CANCELLED...)',
        'Thời gian gửi callback',
        'Response Code từ hệ thống Đối tác (200 = thành công)',
        'Chi tiết request: URL, Headers (Authorization, Content-Type)',
    ]
    for c in callback_info:
        doc.add_paragraph(c, style='List Bullet')
    add_note(doc, 'Với các callback bị lỗi (response code khác 200), Đối tác có thể gửi lại callback ở status tương ứng.')
    
    # Section 7
    add_heading(doc, '7. Địa điểm đã lưu', 1)
    p = doc.add_paragraph()
    run = p.add_run('📸 Hình 4: Màn hình Địa điểm đã lưu')
    run.italic = True
    run.font.color.rgb = RGBColor(0x66, 0x66, 0x66)
    
    doc.add_paragraph('Đường dẫn: Menu bên trái → Địa điểm đã lưu')
    doc.add_paragraph('Tính năng này giúp Đối tác lưu trữ các địa chỉ thường dùng để tiện sử dụng khi tạo đơn.')
    
    add_table(doc, ['Cột', 'Mô tả'], [
        ['Tên địa điểm', 'Tên gợi nhớ (ví dụ: Work, Khách hàng thân thiết)'],
        ['Địa chỉ', 'Địa chỉ đầy đủ'],
        ['Địa chỉ chi tiết', 'Mô tả bổ sung (tầng, phòng...)'],
        ['Tên người liên hệ', 'Người nhận/gửi tại địa chỉ'],
        ['Số điện thoại', 'SĐT liên hệ'],
        ['Thao tác', 'Sửa / Xoá'],
    ])
    
    add_heading(doc, 'Thêm địa điểm mới', 2)
    add_step(doc, 1, 'Click nút "+ Thêm mới" (màu cam, góc phải trên).')
    add_step(doc, 2, 'Điền thông tin: Tên địa điểm, Địa chỉ, Địa chỉ chi tiết, Tên người liên hệ, SĐT.')
    add_step(doc, 3, 'Xác nhận Lưu.')
    
    add_heading(doc, 'Sửa / Xoá địa điểm', 2)
    doc.add_paragraph('Click Sửa ở cột Thao tác để cập nhật thông tin.', style='List Bullet')
    doc.add_paragraph('Click Xoá để xoá địa điểm khỏi danh sách.', style='List Bullet')
    
    # Section 8
    doc.add_page_break()
    add_heading(doc, '8. Quản lý nhân viên', 1)
    p = doc.add_paragraph()
    run = p.add_run('📸 Hình 5: Danh sách nhân viên  |  📸 Hình 6: Cập nhật phân quyền')
    run.italic = True
    run.font.color.rgb = RGBColor(0x66, 0x66, 0x66)
    
    doc.add_paragraph('Đường dẫn: Menu bên trái → Quản lý nhân viên')
    
    add_heading(doc, 'Danh sách nhân viên', 2)
    add_table(doc, ['Cột', 'Mô tả'], [
        ['ID', 'Số điện thoại nhân viên'],
        ['Tên', 'Tên nhân viên'],
        ['Email', 'Email nhân viên'],
        ['Quyền', 'Phân quyền hiện tại (Admin, hoặc quyền tuỳ chỉnh)'],
        ['Trạng thái', 'ACTIVATED / DEACTIVATED'],
        ['Chi nhánh', 'Chi nhánh được gán'],
        ['Thao tác', 'Nút Cập nhật'],
    ])
    
    add_heading(doc, 'Các loại phân quyền', 2)
    add_table(doc, ['Phân quyền', 'Chức năng'], [
        ['Quản lý đơn hàng', 'Xem và theo dõi tất cả đơn hàng API'],
        ['Quản lý nhân viên', 'Quản lý danh sách và phân quyền nhân viên'],
        ['Quản lý tài khoản tích hợp', 'Quản lý cấu hình API'],
        ['Cập nhật đơn hàng của tôi', 'Chỉ huỷ đơn do mình tạo'],
        ['Cập nhật tất cả đơn hàng', 'Huỷ được tất cả đơn của Partner'],
        ['Thống kê', 'Xem dashboard thống kê'],
    ])
    
    add_heading(doc, 'Thêm nhân viên mới', 2)
    add_step(doc, 1, 'Click nút "+ Thêm" trên trang Quản lý nhân viên.')
    add_step(doc, 2, 'Nhập số điện thoại nhân viên vào mục ID. Nhân viên cần có tài khoản Ahamove. Khi nhập đúng, Tên và Email tự động điền.')
    add_step(doc, 3, 'Chọn loại phân quyền để cấp cho nhân viên.')
    add_step(doc, 4, 'Xác nhận Lưu.')
    
    add_heading(doc, 'Cập nhật phân quyền', 2)
    add_step(doc, 1, 'Click Cập nhật ở dòng thông tin nhân viên.')
    add_step(doc, 2, 'Modal hiển thị ID, Tên, Email và dropdown chọn quyền.')
    add_step(doc, 3, 'Chọn quyền mới và nhấn Lưu.')
    add_note(doc, 'Chỉ nhân viên có quyền Quản lý nhân viên mới có thể cập nhật phân quyền cho người khác.')
    
    add_heading(doc, 'Tạo phân quyền mới', 2)
    add_step(doc, 1, 'Click "Quản lý phân quyền" trên trang Quản lý nhân viên.')
    add_step(doc, 2, 'Nhập tên quyền mới (ví dụ: "Nhân viên theo dõi đơn").')
    add_step(doc, 3, 'Tích chọn các tính năng được phép sử dụng.')
    add_step(doc, 4, 'Nhấn Lưu.')
    
    add_heading(doc, 'Xoá phân quyền', 2)
    doc.add_paragraph('Chọn biểu tượng ⋯ ở góc trái bên dưới → nhập tên quyền muốn xoá → xác nhận.')
    
    # Section 9
    add_heading(doc, '9. Tài khoản tích hợp (API Account)', 1)
    p = doc.add_paragraph()
    run = p.add_run('📸 Hình 7: Cập nhật tài khoản tích hợp')
    run.italic = True
    run.font.color.rgb = RGBColor(0x66, 0x66, 0x66)
    
    doc.add_paragraph('Đường dẫn: Menu bên trái → Tài khoản tích hợp')
    doc.add_paragraph('Trang này giúp Đối tác quản lý thông tin đã đăng ký tích hợp với Ahamove.')
    
    add_heading(doc, 'Thông tin hiển thị', 2)
    add_table(doc, ['Trường', 'Mô tả'], [
        ['ID', 'Mã định danh Đối tác (readonly)'],
        ['Tên Hợp Pháp Công Ty', 'Tên chính thức đăng ký kinh doanh'],
        ['Tên Nhãn Hiệu', 'Tên thương hiệu'],
        ['Số điện thoại', 'SĐT đăng ký tích hợp'],
        ['Email', 'Email nhận thông tin tích hợp'],
        ['Webhook URL', 'URL nhận callback từ Ahamove'],
    ])
    
    add_heading(doc, 'Cập nhật thông tin', 2)
    add_step(doc, 1, 'Click nút "Cập nhật" (góc phải trên, màu cam).')
    add_step(doc, 2, 'Modal hiển thị form với các trường: Tên Công Ty, Tên Nhãn Hiệu, SĐT, Email, Webhook URL, và các trường Auth (Auth Body, Auth URL, Auth Token, Auth Header, Auth Scheme).')
    add_step(doc, 3, 'Cập nhật thông tin và nhấn Lưu.')
    add_note(doc, 'Trường hợp Đối tác dùng authentication dạng API-KEY hoặc BASIC-AUTH cho webhook, Ahamove đề xuất liên hệ Ahamove để được hỗ trợ cập nhật.')
    
    add_heading(doc, 'Lấy lại API Key', 2)
    add_step(doc, 1, 'Vào giao diện Cập nhật tài khoản.')
    add_step(doc, 2, 'Tích chọn "Gửi email".')
    add_step(doc, 3, 'Nhấn Lưu. API Key sẽ được gửi đến email đã đăng ký.')
    
    # Sidebar reference
    doc.add_page_break()
    add_heading(doc, 'Menu điều hướng (Sidebar)', 1)
    doc.add_paragraph('Sidebar bên trái hiển thị các mục:')
    sidebar_items = [
        'Lịch sử đơn hàng — Danh sách đơn hàng thường',
        'Lịch sử đơn hàng kho — Đơn hàng Warehouse',
        'Dashboard — Thống kê tổng quan',
        'Địa điểm đã lưu — Quản lý địa chỉ thường dùng',
        'Quản lý nhân viên — Phân quyền nhân viên',
        'Tài khoản tích hợp — Cấu hình API',
        'Đăng xuất — Thoát khỏi hệ thống',
    ]
    for i, item in enumerate(sidebar_items, 1):
        doc.add_paragraph(f'{i}. {item}')
    
    p = doc.add_paragraph()
    run = p.add_run('💡 Tip: ')
    run.bold = True
    p.add_run('Click icon ☰ (hamburger menu) để mở rộng sidebar hiển thị tên các mục.')
    
    # Footer
    doc.add_paragraph()
    doc.add_paragraph('─' * 50)
    p = doc.add_paragraph()
    run = p.add_run('Tài liệu được tạo dựa trên Ahamove Partner Portal (Staging) — Tháng 3/2026')
    run.italic = True
    p = doc.add_paragraph()
    run = p.add_run('Tham khảo thêm: https://developers.ahamove.com/partner/introduction')
    run.italic = True
    
    output = '/Users/thangls/.openclaw/workspace-work/docs-ahamove/Huong-Dan-Su-Dung-Ahamove-Partner-Portal.docx'
    doc.save(output)
    print(f'Saved: {output}')

if __name__ == '__main__':
    main()
