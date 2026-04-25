# Practice 2 – Uptime Monitor MVP

## Microservices
- **API Gateway (FastAPI)**: đăng ký URL, cung cấp endpoint /metrics.
- **Worker (Python script)**: ping website định kỳ, ghi kết quả vào DB.
- **Database (PostgreSQL)**: lưu URL và kết quả kiểm tra.

## Cách chạy
```bash
docker-compose up --build
