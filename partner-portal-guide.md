# Hướng Dẫn Sử Dụng Ahamove Partner Portal

## Mục Lục
1. Giới thiệu
2. Đăng nhập
3. Lịch sử đơn hàng
4. Chi tiết đơn hàng
5. Bộ lọc và Tìm kiếm đơn hàng
6. Testing Tool (Staging)
7. Địa điểm đã lưu
8. Quản lý nhân viên
9. Tài khoản tích hợp (API Account)

---

## 1. Giới thiệu

Ahamove Partner Portal là trang quản lý dành cho Đối tác tích hợp API với Ahamove. Tại đây, Đối tác có thể:

- Xem lịch sử đơn hàng được tạo thông qua API
- Phân quyền nhân viên quản lý đơn hàng
- Cấu hình tài khoản tích hợp API
- Quản lý địa điểm đã lưu
- Sử dụng Testing Tool để kiểm tra luồng đơn hàng (trên Staging)

### Môi trường truy cập

| Môi trường | Link truy cập |
|---|---|
| **Staging (Test)** | https://partnerstg.ahamove.com/v3/records |
| **Production (Thật)** | https://partner.ahamove.com/v3/records |

> **Lưu ý:** Ahamove sẽ cấp sẵn quyền truy cập đối với tài khoản đã đăng ký thông tin tích hợp và gửi cùng API Key qua email của Đối tác.

---

## 2. Đăng nhập

**Bước 1:** Truy cập link Partner Portal (Staging hoặc Production).

**Bước 2:** Nhập số điện thoại đã đăng ký tích hợp với Ahamove.

**Bước 3:** Xác nhận OTP và đăng nhập.

> **Lưu ý:** Nếu muốn sử dụng tài khoản khác, Đối tác liên hệ Ahamove để được cấp quyền truy cập. Sau khi được cấp quyền, có thể đăng nhập và phân quyền cho các tài khoản khác.

---

## 3. Lịch sử đơn hàng

**Đường dẫn:** Menu bên trái → **Lịch sử đơn hàng** (hoặc truy cập `/records`)

📸 *Hình 1: Màn hình danh sách đơn hàng*

Trang này hiển thị tất cả đơn hàng được tạo từ API với các thông tin:

| Cột | Mô tả |
|---|---|
| **Mã đơn hàng** | Mã đơn Ahamove (ví dụ: #26INUMNO) |
| **Đường đi** | Thông tin điểm lấy hàng và điểm giao hàng |
| **Khởi tạo** | Thời gian tạo đơn + Tên/SĐT người tạo |
| **Trạng thái** | Trạng thái hiện tại (Chờ xác nhận, Tìm tài xế, Đang giao, Hoàn thành, Đã huỷ...) |
| **Phí giao hàng** | Tổng phí vận chuyển |
| **Đối tác giao hàng** | Thông tin tài xế giao đơn |
| **Thao tác** | Các hành động: xem chi tiết, testing tool... |

### Các tab trạng thái

Phía trên bảng có các tab để lọc nhanh theo trạng thái:
- **Tất cả** — Hiển thị tất cả đơn
- **Chờ hẹn giờ** — Đơn hẹn giờ chưa bắt đầu
- **Tìm tài xế** — Đang tìm tài xế nhận đơn
- **Đã nhận** — Tài xế đã nhận đơn
- **Đang giao** — Đang trong quá trình giao
- **Hoàn thành** — Giao thành công
- **Đã huỷ** — Đơn bị huỷ

---

## 4. Chi tiết đơn hàng

**Cách truy cập:** Tại danh sách đơn hàng, click vào icon **Chi tiết** ở cột **Thao tác**.

📸 *Hình 3: Màn hình chi tiết đơn hàng*

Giao diện chi tiết hiển thị:

### Thông tin đơn hàng (bên trái)
- **Mã đơn hàng** và loại dịch vụ
- **Thông tin tài xế giao hàng**: Tên, SĐT
- **Thông tin đường đi**: Khoảng cách, điểm lấy hàng → điểm giao hàng
- **Bảng phí vận chuyển**:
  - Phí điểm dừng
  - Phí khoảng cách
  - Tổng cộng
  - Hình thức thanh toán
  - COD (thu hộ)

### Lộ trình giao hàng & Callback (bên phải)
- Timeline các mốc thời gian từ **Tạo đơn → Tìm tài xế → Nhận đơn → Giao hàng → Hoàn thành/Huỷ**
- Trạng thái callback webhook: **Notifications success** hoặc **Notifications failed**
- Hỗ trợ gửi lại callback cho các status bị lỗi

### Huỷ đơn hàng

Đối tác có thể huỷ đơn ngay trên giao diện chi tiết:

**Bước 1:** Vào xem chi tiết đơn hàng, ở góc phải có biểu tượng **⋯**, chọn **Hủy đơn hàng**.

**Bước 2:** Nhập lý do hủy đơn và xác nhận **Hủy**.

**Bước 3:** Theo dõi trạng thái đơn sau khi hủy ở tab **Đã hủy**.

> **Lưu ý:** Chỉ các đơn ở trạng thái **Chờ hẹn giờ**, **Tìm tài xế**, và **Đã nhận** mới cho phép huỷ.

---

## 5. Bộ lọc và Tìm kiếm đơn hàng

📸 *Hình 8: Bộ lọc và tìm kiếm đơn hàng*

### Bộ lọc thời gian
Click vào nút ngày để mở dropdown với các tuỳ chọn:
- **Hôm nay** / **Hôm qua**
- **7 ngày qua** / **30 ngày qua**
- **Tuần này** / **Tháng này**
- **Tùy chọn ngày** — Chọn khoảng thời gian cụ thể
- **Tùy chọn tháng** — Lọc theo tháng

> **Lưu ý:** Có thể lọc đơn hàng được tạo trong vòng **5 tháng** tính đến thời điểm hiện tại.

### Bộ lọc dịch vụ
Dropdown **"Chọn dịch vụ"** để lọc theo loại dịch vụ (ví dụ: HAN-BIKE, Siêu Tốc...).

### Bộ lọc người giao hàng
Dropdown **"Chọn người giao hàng"** để lọc đơn theo tài xế cụ thể.

### Tìm kiếm
Thanh **"Tìm kiếm trong bảng"** hỗ trợ tìm theo:
- **Mã đơn hàng Ahamove** (ví dụ: #26INUMNO)
- **Mã theo dõi** / tracking_number (ví dụ: 822FDFC4)
- **Số điện thoại tài xế**

### Tuỳ chọn cột hiển thị
Nút **"7 columns selected"** cho phép chọn/bỏ chọn các cột muốn hiển thị trong bảng.

---

## 6. Testing Tool (Chỉ có trên Staging)

📸 *Hình 2: Màn hình Testing Tool*

Testing Tool giúp Đối tác cập nhật trạng thái đơn hàng trong quá trình test API. **Chỉ hoạt động trên môi trường Staging.**

**Cách truy cập:** Tại danh sách đơn hàng → cột **Thao tác** → click icon **Testing Tool**.

### Giao diện Testing Tool

**Progress bar** hiển thị luồng đơn hàng:

```
Tạo đơn → Đang tìm tài xế → Tài xế đã nhận → Đang giao hàng → Hoàn tất
(ASSIGNING)   (ACCEPTED)      (IN PROCESS)    (COMPLETED)
```

### Các thao tác

| Nút | Chức năng |
|---|---|
| **Tiếp tục** (xanh dương) | Tự động chuyển sang trạng thái kế tiếp theo thứ tự |
| **Hủy đơn** (cam) | Hủy đơn bởi khách hàng — chọn lý do hủy |
| **Gán đơn** (xanh lá) | Gán đơn cho tài xế cụ thể bằng SĐT |
| **Tài xế hủy đơn** | Hủy đơn bởi tài xế — chọn lý do hủy |

### Gán đơn cho tài xế

**Cách 1: Tài xế mặc định**
- Khi đơn ở trạng thái **Đang tìm tài xế**, chọn **Tiếp tục** → hệ thống gán tài xế mặc định.

**Cách 2: Tài xế của Đối tác**
- **Bước 1:** Chọn **Gán đơn**, nhập SĐT tài xế đã cấu hình trên Staging.
- **Bước 2:** Mở ứng dụng tài xế (AhaSTG) và tìm đơn đã gán.
- **Bước 3:** Thao tác cập nhật trạng thái trên ứng dụng tài xế.

### Kiểm tra Callback/Webhook

Phần **Danh sách Callback** hiển thị:
- **Status** gửi callback (ASSIGNING, ACCEPTED, IN PROCESS, COMPLETED, CANCELLED...)
- **Thời gian** gửi callback
- **Response Code** từ hệ thống Đối tác (200 = thành công)
- **Chi tiết request**: URL, Headers (Authorization, Content-Type)

> Với các callback bị lỗi (response code khác 200), Đối tác có thể **gửi lại callback** ở status tương ứng.

---

## 7. Địa điểm đã lưu

📸 *Hình 4: Màn hình Địa điểm đã lưu*

**Đường dẫn:** Menu bên trái → **Địa điểm đã lưu**

Tính năng này giúp Đối tác lưu trữ các địa chỉ thường dùng để tiện sử dụng khi tạo đơn.

### Thông tin hiển thị

| Cột | Mô tả |
|---|---|
| **Tên địa điểm** | Tên gợi nhớ (ví dụ: Work, Khách hàng thân thiết) |
| **Địa chỉ** | Địa chỉ đầy đủ |
| **Địa chỉ chi tiết** | Mô tả bổ sung (tầng, phòng...) |
| **Tên người liên hệ** | Người nhận/gửi tại địa chỉ |
| **Số điện thoại** | SĐT liên hệ |
| **Thao tác** | Sửa / Xoá |

### Thêm địa điểm mới

**Bước 1:** Click nút **"+ Thêm mới"** (màu cam, góc phải trên).

**Bước 2:** Điền thông tin: Tên địa điểm, Địa chỉ, Địa chỉ chi tiết, Tên người liên hệ, SĐT.

**Bước 3:** Xác nhận **Lưu**.

### Sửa / Xoá địa điểm
- Click **Sửa** ở cột Thao tác để cập nhật thông tin.
- Click **Xoá** để xoá địa điểm khỏi danh sách.

---

## 8. Quản lý nhân viên

📸 *Hình 5: Danh sách nhân viên*
📸 *Hình 6: Cập nhật phân quyền nhân viên*

**Đường dẫn:** Menu bên trái → **Quản lý nhân viên**

### Danh sách nhân viên

Bảng hiển thị các thông tin:

| Cột | Mô tả |
|---|---|
| **ID** | Số điện thoại nhân viên |
| **Tên** | Tên nhân viên |
| **Email** | Email nhân viên |
| **Quyền** | Phân quyền hiện tại (Admin, hoặc quyền tuỳ chỉnh) |
| **Trạng thái** | ACTIVATED / DEACTIVATED |
| **Chi nhánh** | Chi nhánh được gán |
| **Thao tác** | Nút Cập nhật |

### Các loại phân quyền

| Phân quyền | Chức năng |
|---|---|
| **Quản lý đơn hàng** | Xem và theo dõi tất cả đơn hàng API |
| **Quản lý nhân viên** | Quản lý danh sách và phân quyền nhân viên |
| **Quản lý tài khoản tích hợp** | Quản lý cấu hình API |
| **Cập nhật đơn hàng của tôi** | Chỉ huỷ đơn do mình tạo |
| **Cập nhật tất cả đơn hàng** | Huỷ được tất cả đơn của Partner |
| **Thống kê** | Xem dashboard thống kê |

### Thêm nhân viên mới

**Bước 1:** Click nút **"+ Thêm"** trên trang Quản lý nhân viên.

**Bước 2:** Nhập **số điện thoại** nhân viên vào mục ID. Nhân viên cần có tài khoản Ahamove. Khi nhập đúng, **Tên** và **Email** tự động điền.

**Bước 3:** Chọn **loại phân quyền** để cấp cho nhân viên.

**Bước 4:** Xác nhận **Lưu**.

### Cập nhật phân quyền

**Bước 1:** Click **Cập nhật** ở dòng thông tin nhân viên.

**Bước 2:** Modal hiển thị ID, Tên, Email và dropdown chọn quyền.

**Bước 3:** Chọn quyền mới và nhấn **Lưu**.

> **Lưu ý:** Chỉ nhân viên có quyền **Quản lý nhân viên** mới có thể cập nhật phân quyền cho người khác.

### Quản lý phân quyền (tạo quyền mới)

**Bước 1:** Click **"Quản lý phân quyền"** trên trang Quản lý nhân viên.

**Bước 2:** Nhập tên quyền mới (ví dụ: "Nhân viên theo dõi đơn").

**Bước 3:** Tích chọn các tính năng được phép sử dụng.

**Bước 4:** Nhấn **Lưu**.

### Xoá phân quyền

Chọn biểu tượng **⋯** ở góc trái bên dưới → nhập tên quyền muốn xoá → xác nhận.

---

## 9. Tài khoản tích hợp (API Account)

📸 *Hình 7: Cập nhật tài khoản tích hợp*

**Đường dẫn:** Menu bên trái → **Tài khoản tích hợp**

Trang này giúp Đối tác quản lý thông tin đã đăng ký tích hợp với Ahamove.

### Thông tin hiển thị

| Trường | Mô tả |
|---|---|
| **ID** | Mã định danh Đối tác (readonly) |
| **Tên Hợp Pháp Công Ty** | Tên chính thức đăng ký kinh doanh |
| **Tên Nhãn Hiệu** | Tên thương hiệu |
| **Số điện thoại** | SĐT đăng ký tích hợp |
| **Email** | Email nhận thông tin tích hợp |
| **Webhook URL** | URL nhận callback từ Ahamove |

### Cập nhật thông tin

**Bước 1:** Click nút **"Cập nhật"** (góc phải trên, màu cam).

**Bước 2:** Modal hiển thị form với các trường có thể sửa:
- Tên Hợp Pháp Công Ty, Tên Nhãn Hiệu
- Số Điện Thoại, Email
- **Webhook URL** — URL nhận callback
- **Auth Body, Auth URL, Auth Token, Auth Header, Auth Scheme** — Cấu hình authentication cho webhook

**Bước 3:** Cập nhật thông tin và nhấn **Lưu**.

> **Lưu ý:** Trường hợp Đối tác dùng authentication dạng **API-KEY** hoặc **BASIC-AUTH** cho webhook, Ahamove đề xuất liên hệ Ahamove để được hỗ trợ cập nhật.

### Lấy lại API Key

Nếu đã làm mất API Key:

**Bước 1:** Vào giao diện **Cập nhật tài khoản**.

**Bước 2:** Tích chọn **"Gửi email"**.

**Bước 3:** Nhấn **Lưu**. API Key sẽ được gửi đến email đã đăng ký.

---

## Menu điều hướng (Sidebar)

Sidebar bên trái hiển thị các mục:

1. **Lịch sử đơn hàng** — Danh sách đơn hàng thường
2. **Lịch sử đơn hàng kho** — Đơn hàng Warehouse
3. **Dashboard** — Thống kê tổng quan
4. **Địa điểm đã lưu** — Quản lý địa chỉ thường dùng
5. **Quản lý nhân viên** — Phân quyền nhân viên
6. **Tài khoản tích hợp** — Cấu hình API
7. **Đăng xuất** — Thoát khỏi hệ thống

> **Tip:** Click icon ☰ (hamburger menu) để mở rộng sidebar hiển thị tên các mục.

---

*Tài liệu được tạo dựa trên Ahamove Partner Portal (Staging) — Tháng 3/2026*
*Tham khảo thêm: https://developers.ahamove.com/partner/introduction*
