# 📁 檔案整理小工具 File Organizer

一個用 Python 寫的自動化腳本，可以將指定資料夾內的檔案依照副檔名自動分類整理。

## ✨ 功能特色

- 自動辨識 6 大類檔案（圖片、影片、音樂、文件、程式碼、壓縮檔）
- **預覽模式**：先看會移動哪些檔案，確認後再執行
- 同名檔案自動重新命名，不覆蓋原有檔案
- 整理完顯示統計報告

## 📂 分類規則

| 資料夾 | 包含的副檔名 |
|--------|-------------|
| Images | .jpg .jpeg .png .gif .bmp .svg .webp |
| Videos | .mp4 .mov .avi .mkv .flv .wmv |
| Audio | .mp3 .wav .flac .aac .ogg .m4a |
| Documents | .pdf .doc .docx .xls .xlsx .ppt .pptx .txt .csv |
| Code | .py .js .ts .html .css .json .xml .sh |
| Archives | .zip .rar .7z .tar .gz |
| Others | 其他所有檔案 |

## 🚀 使用方式

### 方法一：互動模式
```bash
python organizer.py
```
程式會詢問資料夾路徑，並先進入預覽模式。

### 方法二：指定路徑
```bash
python organizer.py /path/to/your/folder
```

### 範例輸出
```
🔍 預覽模式：/Users/you/Downloads

--------------------------------------------------
  [預覽] 📄 photo.jpg
         → 移到 Images/
  [預覽] 📄 report.pdf
         → 移到 Documents/
  [預覽] 📄 music.mp3
         → 移到 Audio/
--------------------------------------------------

✅ 預覽！共 3 個檔案，略過 0 個資料夾/隱藏檔案

📊 分類統計：
   Audio        1 個檔案
   Documents    1 個檔案
   Images       1 個檔案
```

## 🛠️ 環境需求

- Python 3.6 以上
- 不需要安裝任何額外套件（使用標準函式庫）

## 📝 License

MIT License
