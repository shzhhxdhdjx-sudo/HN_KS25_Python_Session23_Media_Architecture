# tác hại của việc sử dụng from datetime import *:
# Gây ô nhiễm không gian tên (Namespace Pollution) Điều này làm tăng nguy cơ trùng tên biến (Name Collision) với các biến hoặc hàm do lập trình viên tự định nghĩa.
# Nếu trong mã nguồn có biến global: time = 120 thì khi ta thực hiện câu lệnh import tên time từ module datetime sẽ được import vào namespace hiện tại và có thể gây xung đột tên (name collision).

# Hàm tối ưu hơn os.mkdir(): os.makedirs() vì Tạo được nhiều cấp thư mục lồng nhau trong một lần.

# Cáu trúc cây:
# HN_JV26_Python_Session05_Modules_Packages
# │
# ├── main.py
# │
# ├── core
# │   ├── __init__.py
# │   ├── storage_calculator.py
# │   ├── media_classifier.py
# │   └── date_checker.py
# │
# ├── utils
# │   ├── __init__.py
# │   └── file_helper.py
# │
# └── media_vault


from storage.disk_manager import (
    calculate_disk_blocks
)

from storage.io_helper import (
    safe_create_dir
)
from analytics.time_validator import (
    parse_and_inspect_date
)
raw_files = [
    {
        "filename": "pod_ep1.mp3",
        "size_bytes": 4500,
        "duration_sec": 180,
        "upload_at": "2026-06-10"
    },
    {
        "filename": "movie_trailer.mp4",
        "size_bytes": 105000,
        "duration_sec": 145,
        "upload_at": "2026-06-31"
    },
    {
        "filename": "clip_short.mp4",
        "size_bytes": 8200,
        "duration_sec": 15,
        "upload_at": "2026-05-15"
    }
]


def get_media_type(filename):
    if filename.endswith(".mp3"):
        return "audio"
    if filename.endswith(".mp4"):
        return "video"
    return "unknown"


def main():

    successful_files = 0
    print(
        "======== HỆ THỐNG QUẢN LÝ "
        "LƯU TRỮ RIKKEI MEDIA ======"
    )
    safe_create_dir(
        "media_vault"
    )
    print(
        "[SYSTEM] Kiểm tra hạ tầng "
        "lưu trữ... Hoàn tất."
    )
    print("-" * 75)
    for media_file in raw_files:
        print(
            f"\n[TỆP TIN: "
            f"{media_file['filename']}]"
        )

        upload_date = (
            parse_and_inspect_date(
                media_file["upload_at"]
            )
        )

        if upload_date is None:

            print(
                " + Trạng thái phân loại: "
                " THẤT BẠI "
                f"(Lỗi: Định dạng ngày upload "
                f"'{media_file['upload_at']}' "
                f"không tồn tại)"
            )

            continue

        blocks_used = (
            calculate_disk_blocks(
                media_file["size_bytes"]
            )
        )
        media_type = (
            get_media_type(
                media_file["filename"]
            )
        )
        safe_create_dir(
            f"media_vault/{media_type}"
        )
        print(
            f" + Dung lượng thực tế: "
            f"{media_file['size_bytes']:,} Bytes"
        )
        print(
            f" + Số khối phân vùng "
            f"(4KB Block): "
            f"{blocks_used} Blocks"
        )
        print(
            f" + Trạng thái phân loại: "
            f"HỢP LỆ "
            f"(Lưu trữ vào thư mục "
            f"'{media_type}')"
        )
        successful_files += 1

    print("=" * 56)
    print(
        f"TIẾN ĐỘ QUÉT: "
        f"Hoàn thành xử lý "
        f"{successful_files}/"
        f"{len(raw_files)} "
        f"tệp tin thành công. "
        f"Hệ thống ổn định."
    )

if __name__ == "__main__":
    main()