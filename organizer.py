"""
檔案整理小工具 (File Organizer)
自動將資料夾內的檔案依副檔名分類整理
"""

import os
import shutil
from pathlib import Path

# ── 分類規則：副檔名 → 資料夾名稱 ──────────────────────
CATEGORIES = {
    "Images":     [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg", ".webp", ".ico"],
    "Videos":     [".mp4", ".mov", ".avi", ".mkv", ".flv", ".wmv", ".webm"],
    "Audio":      [".mp3", ".wav", ".flac", ".aac", ".ogg", ".m4a"],
    "Documents":  [".pdf", ".doc", ".docx", ".xls", ".xlsx", ".ppt", ".pptx", ".txt", ".csv"],
    "Code":       [".py", ".js", ".ts", ".html", ".css", ".json", ".xml", ".sh", ".java", ".cpp", ".c"],
    "Archives":   [".zip", ".rar", ".7z", ".tar", ".gz", ".bz2"],
    "Others":     []   # 不符合以上分類的檔案
}

def get_category(extension: str) -> str:
    """根據副檔名回傳對應的分類資料夾名稱"""
    ext = extension.lower()
    for category, extensions in CATEGORIES.items():
        if ext in extensions:
            return category
    return "Others"

def organize_folder(target_path: str, dry_run: bool = False) -> dict:
    """
    整理指定資料夾
    
    參數:
        target_path: 要整理的資料夾路徑
        dry_run: True = 只預覽，不實際移動檔案
    
    回傳:
        統計結果 dict
    """
    folder = Path(target_path)
    
    if not folder.exists():
        print(f"❌ 找不到資料夾：{target_path}")
        return {}
    
    stats = {}
    moved = 0
    skipped = 0

    print(f"\n{'🔍 預覽模式' if dry_run else '🚀 開始整理'}：{folder.resolve()}\n")
    print("-" * 50)

    for file in folder.iterdir():
        # 跳過資料夾本身 & 隱藏檔案
        if file.is_dir() or file.name.startswith("."):
            skipped += 1
            continue

        category = get_category(file.suffix)
        dest_folder = folder / category

        # 統計
        stats[category] = stats.get(category, 0) + 1

        print(f"  {'[預覽] ' if dry_run else ''}📄 {file.name}")
        print(f"         → 移到 {category}/")

        if not dry_run:
            dest_folder.mkdir(exist_ok=True)
            dest_file = dest_folder / file.name

            # 如果目的地已有同名檔案，自動重新命名
            counter = 1
            while dest_file.exists():
                stem = file.stem
                suffix = file.suffix
                dest_file = dest_folder / f"{stem}_{counter}{suffix}"
                counter += 1

            shutil.move(str(file), str(dest_file))
        
        moved += 1

    print("-" * 50)
    print(f"\n✅ {'預覽' if dry_run else '完成'}！共 {moved} 個檔案，略過 {skipped} 個資料夾/隱藏檔案")
    
    if stats:
        print("\n📊 分類統計：")
        for cat, count in sorted(stats.items()):
            print(f"   {cat:<12} {count} 個檔案")

    return stats


if __name__ == "__main__":
    import sys

    print("=" * 50)
    print("  📁 檔案整理小工具 File Organizer")
    print("=" * 50)

    # 從命令列參數取得路徑，預設為目前資料夾
    if len(sys.argv) >= 2:
        path = sys.argv[1]
    else:
        path = input("\n請輸入要整理的資料夾路徑（直接 Enter 使用當前資料夾）：").strip()
        if not path:
            path = "."

    # 詢問是否先預覽
    preview = input("\n是否先預覽，不實際移動檔案？(y/n，預設 y)：").strip().lower()
    dry_run = preview != "n"

    organize_folder(path, dry_run=dry_run)

    if dry_run:
        confirm = input("\n確認要實際整理嗎？(y/n)：").strip().lower()
        if confirm == "y":
            organize_folder(path, dry_run=False)
        else:
            print("\n已取消，沒有移動任何檔案。")
