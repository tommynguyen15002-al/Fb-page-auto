from pathlib import Path


def peek_next_topic(file_path: Path) -> str | None:
    """Xem chủ đề đầu tiên chưa viết (chưa xóa ngay để tránh mất nếu quá trình viết bị lỗi)."""
    if not file_path.exists():
        return None

    lines = [
        line.strip()
        for line in file_path.read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]
    return lines[0] if lines else None


def remove_first_topic(file_path: Path) -> None:
    """Xóa chủ đề đầu tiên khỏi danh sách sau khi đã viết và lưu bài thành công."""
    if not file_path.exists():
        return

    lines = [
        line.strip()
        for line in file_path.read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]
    remaining = lines[1:]
    content = "\n".join(remaining) + ("\n" if remaining else "")
    file_path.write_text(content, encoding="utf-8")
