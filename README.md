# DSX-Air

靜態網站起始專案。使用 Python 3.12 標準函式庫，無須安裝第三方套件。

在專案根目錄執行以下指令啟動開發伺服器。

```sh
python3 -m http.server 8000 --bind 127.0.0.1 --directory public
```

開啟 http://127.0.0.1:8000/ 查看首頁。編輯 `public/index.html` 後重新整理即可查看變更。按 Ctrl+C 停止服務。

執行 `python3 -m unittest -v` 進行 HTTP 測試。測試會自行啟動臨時伺服器。
