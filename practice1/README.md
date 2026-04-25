# Practice 1 – Uptime Monitor

## Problem Statement
**Tiếng Việt:**  
Người dùng là quản trị viên hệ thống và chủ website. Họ cần một dịch vụ kiểm tra định kỳ tình trạng hoạt động của website. Hệ thống phải lưu kết quả kiểm tra, cảnh báo khi website không phản hồi, và cung cấp giao diện API để đăng ký URL cần giám sát. Hệ thống có thể tích hợp với dịch vụ ngoài như Telegram để gửi thông báo.

**Tiếng Nga:**  
Пользователи — системные администраторы и владельцы сайтов. Им нужен сервис для периодической проверки доступности веб‑сайтов. Система должна сохранять результаты проверок, уведомлять при недоступности и предоставлять API для регистрации URL. Возможна интеграция с внешними сервисами (например, Telegram) для отправки уведомлений.

---

## Context Diagram
![Context](diagrams/context.png)  
[Code](diagrams/context.puml)

| Аспект | Что сгенерировал ИИ | Что исправлено вручную | Обоснование |
|--------|---------------------|------------------------|-------------|
| Liên kết Telegram | AI thêm endpoint trực tiếp từ API → Telegram | Sửa thành Worker → Telegram | Đúng logic: Worker mới là thành phần gửi cảnh báo |

---

## Container Diagram
![Container](diagrams/container.png)  
[Code](diagrams/container.puml)

| Аспект | Что сгенерировал ИИ | Что исправлено вручную | Обоснование |
|--------|---------------------|------------------------|-------------|
| Database | AI đề xuất SQLite | Đổi thành PostgreSQL | Phù hợp yêu cầu tối thiểu và dễ mở rộng |
| Worker | AI sinh thêm “Scheduler” riêng | Gộp vào Worker | Đơn giản hóa kiến trúc, dễ triển khai |

---

## Component Diagram
![Component](diagrams/component.png)  
[Code](diagrams/component.puml)

| Аспект | Что сгенерировал ИИ | Что исправлено вручную | Обоснование |
|--------|---------------------|------------------------|-------------|
| Endpoint | AI sinh GET /status | Đổi thành GET /metrics | Phù hợp chuẩn monitoring |
| Repository | AI để tên chung “DB Adapter” | Đổi thành “PostgreSQL Adapter” | Rõ ràng hơn, đúng công nghệ sử dụng |

---

## Kết luận
AI hỗ trợ sinh sơ đồ nhanh, tiết kiệm thời gian nhưng thường tạo ra chi tiết thừa hoặc sai logic. Việc chỉnh sửa thủ công là cần thiết để đảm bảo kiến trúc phù hợp thực tế. Qua bài này, ta thấy AI hữu ích trong việc tạo khung ban đầu, nhưng vai trò của người thiết kế vẫn quan trọng để tinh chỉnh và xác nhận tính đúng đắn.
