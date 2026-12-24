# Quán nhỏ

API đặt món cho một quán ăn nhỏ: khách xem thực đơn và đặt đơn, nhân viên xác nhận đơn, quản trị quản lý món.

Đây là dự án học tập. Cùng một API được viết bằng FastAPI rồi viết lại bằng NestJS, sau đó đưa lên Kubernetes và tự kiểm thử bảo mật.

## Trạng thái

Đang ở bước khởi động, chưa có API chạy được.

- [ ] **Backend:** API FastAPI và NestJS cùng qua một bộ test hợp đồng
- [ ] **DevOps:** CI/CD, Kubernetes, giám sát, sao lưu và khôi phục
- [ ] **Bảo mật:** pentest trong lab riêng, vá lỗi, viết quy tắc phát hiện

## Công nghệ dự kiến

| Phần | Công cụ |
|---|---|
| API | FastAPI (Python 3.12), NestJS (TypeScript) |
| Dữ liệu | PostgreSQL, Redis |
| Kiểm thử | pytest, Jest, k6 |
| Hạ tầng | Docker, GitHub Actions, Kubernetes, Terraform, Ansible |
| Giám sát | Prometheus, Grafana, OpenTelemetry |

## Cấu trúc

| Thư mục | Nội dung |
|---|---|
| `api-fastapi/` | Bản API chính |
| `api-nestjs/` | Bản API song song, cùng đặc tả OpenAPI |
| `contract-tests/` | Bộ test dùng chung cho cả hai bản |
| `load-tests/` | Kiểm thử tải |
| `infra/` | Linux, Docker, Kubernetes, Terraform, Ansible, giám sát |
| `security/` | Ghi chú lab, báo cáo pentest, quy tắc phát hiện |
| `docs/` | Đặc tả API, nhật ký tuần, báo cáo, postmortem, runbook |

## Cách chạy

Sẽ bổ sung khi API đầu tiên chạy được.

## Lưu ý bảo mật

`security/quan-nho-co-loi/` dành cho phiên bản cố ý có lỗ hổng để luyện tập. Chỉ chạy trong môi trường cô lập, không triển khai ra Internet.
