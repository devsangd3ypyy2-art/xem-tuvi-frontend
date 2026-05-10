import os

# Danh sách các thư mục cần tạo
folders = [
    "xem-tuvi-project/frontend/css",
    "xem-tuvi-project/frontend/js",
    "xem-tuvi-project/frontend/assets",
    "xem-tuvi-project/backend/src/config",
    "xem-tuvi-project/backend/src/routes",
    "xem-tuvi-project/backend/src/controllers",
    "xem-tuvi-project/backend/src/services",
    "xem-tuvi-project/backend/src/middlewares",
    "xem-tuvi-project/backend/src/ai-prompts",
    "xem-tuvi-project/backend/src/utils"
]

# Danh sách các file trống cần tạo sẵn
files = [
    "xem-tuvi-project/frontend/index.html",
    "xem-tuvi-project/frontend/laso.html",
    "xem-tuvi-project/frontend/css/style.css",
    "xem-tuvi-project/frontend/js/app.js",
    "xem-tuvi-project/backend/.env",
    "xem-tuvi-project/backend/src/app.ts"
]

print("Đang khởi tạo dự án Xem-Tuvi...")

# Tạo thư mục
for folder in folders:
    os.makedirs(folder, exist_ok=True)

# Tạo file
for file in files:
    with open(file, 'w', encoding='utf-8') as f:
        pass # Chỉ tạo file rỗng

print("🎉 Xong! Toàn bộ thư mục và file đã được tạo thành công.")