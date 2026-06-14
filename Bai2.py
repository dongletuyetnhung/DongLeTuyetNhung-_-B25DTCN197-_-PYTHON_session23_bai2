import os
import datetime
import math

raw_files = [
    {"filename": "pod_ep1.mp3", "size_bytes": 4500, "upload_at": "2026-06-10"},
    {"filename": "movie_trailer.mp4", "size_bytes": 105000, "upload_at": "2026-06-31"},
    {"filename": "clip_short.mp4", "size_bytes": 8200, "upload_at": "2026-05-15"}
]

# Tạo thư mục cơ bản: kiểm tra trước khi tạo
if not os.path.exists("media_vault"):
    os.mkdir("media_vault")

print("======== HỆ THỐNG QUẢN LÝ LƯU TRỮ RIKKEI MEDIA ======")
print("[SYSTEM] Kiểm tra hạ tầng lưu trữ... Hoàn tất.")
print("---------------------------------------------------------------------------")

success_count = 0

for f in raw_files:
    print(f"[TỆP TIN: {f['filename']}]")
    try:
        up_date = datetime.datetime.strptime(f["upload_at"], "%Y-%m-%d")
        blocks = math.ceil(f["size_bytes"] / 4096)
        print(f" + Dung lượng thực tế: {f['size_bytes']:,} Bytes")
        print(f" + Số khối phân vùng (4KB Block): {blocks} Blocks")

        if f["filename"].endswith(".mp3"):
            print(" + Trạng thái phân loại: 🟢 HỢP LỆ (audio)")
        elif f["filename"].endswith(".mp4"):
            print(" + Trạng thái phân loại: 🟢 HỢP LỆ (video)")
        success_count += 1

    except ValueError:
        print(f" + Trạng thái phân loại: 🔴 THẤT BẠI (Ngày upload '{f['upload_at']}' không hợp lệ)")

print("========================================================")
print(f"TIẾN ĐỘ QUÉT: Hoàn thành xử lý {success_count}/{len(raw_files)} tệp tin thành công.")
