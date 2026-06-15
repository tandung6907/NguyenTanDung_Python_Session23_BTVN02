from storage.NguyenTanDung_Python_Session23_BTVN02_disk_manager import calculate_disk_blocks
from storage.NguyenTanDung_Python_Session23_BTVN02_io_helper import safe_create_dir
from analytics.NguyenTanDung_Python_Session23_BTVN02_time_validator import parse_and_inspect_date

raw_files = [
    {"filename": "pod_ep1.mp3", "size_bytes": 4500, "duration_sec": 180, "upload_at": "2026-06-10"},
    {"filename": "movie_trailer.mp4", "size_bytes": 105000, "duration_sec": 145, "upload_at": "2026-06-31"},
    {"filename": "clip_short.mp4", "size_bytes": 8200, "duration_sec": 15, "upload_at": "2026-05-15"},
]

VIDEO_EXTENSIONS = (".mp4", ".mov", ".avi", ".mkv")
AUDIO_EXTENSIONS = (".mp3", ".wav", ".aac", ".flac")

print("======== HỆ THỐNG QUẢN LÝ LƯU TRỮ RIKKEI MEDIA ======")
safe_create_dir("media_vault")
print("[SYSTEM] Kiểm tra hạ tầng lưu trữ... Hoàn tất.")
print("-" * 75)

success_count = 0
total_count = len(raw_files)

for media_file in raw_files:
    filename = media_file["filename"]
    size_bytes = media_file["size_bytes"]
    upload_at = media_file["upload_at"]

    print(f"[TỆP TIN: {filename}]")

    parsed_date = parse_and_inspect_date(upload_at)

    if parsed_date is None:
        print(f" + Trạng thái phân loại: 🔴 THẤT BẠI (Lỗi: Định dạng ngày upload '{upload_at}' không tồn tại)")
        print()
        continue

    disk_blocks = calculate_disk_blocks(size_bytes)

    if filename.endswith(VIDEO_EXTENSIONS):
        category_folder = "video"
    elif filename.endswith(AUDIO_EXTENSIONS):
        category_folder = "audio"
    else:
        category_folder = "other"

    safe_create_dir(f"media_vault/{category_folder}")

    print(f" + Dung lượng thực tế: {size_bytes:,} Bytes")
    print(f" + Số khối phân vùng (4KB Block): {disk_blocks} Blocks")
    print(f" + Trạng thái phân loại: 🟢 HỢP LỆ (Lưu trữ vào thư mục '{category_folder}')")
    print()

    success_count += 1

print("=" * 56)
print(f"TIẾN ĐỘ QUÉT: Hoàn thành xử lý {success_count}/{total_count} tệp tin thành công. Hệ thống ổn định.")