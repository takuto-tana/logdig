# logdig
アプリ/サーバのログから `ERROR` 等を抽出し、**日付ごとの件数をCSV化**する Python CLI です。  
障害初動で「いつどれくらい起きているか」を数秒で把握できます。

## 必要環境
- Python 3.10+（推奨 3.11）
- Windows / macOS / Linux


## セットアップ（任意）
```powershell
# Windows PowerShell
.\.venv\Scripts\Activate.ps1
python -m pip install -U pip
python -m pip install -r requirements.txt
```