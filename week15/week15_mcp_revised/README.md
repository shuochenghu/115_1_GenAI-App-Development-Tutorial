# 第15週｜宿舍規定小幫手（MCP整合App）

這個App是MCP的host：它用client啟動並連上`server.py`，再把工具交給模型使用。資料是虛構的「青嵐宿舍」規定。

- [學生Notebook](../生成式AI應用開發_第15週_MCP概念、部署與專題測試_修訂版_學生版.ipynb)／[學生閱讀版](../生成式AI應用開發_第15週_MCP概念、部署與專題測試_修訂版_學生版.md)
- [教師導讀](../第15週_修訂版_教師導讀與修訂紀錄.md)
- 學生起點：[student/app.py](student/app.py)、[student/server.py](student/server.py)；教師完整範例：[teacher/app.py](teacher/app.py)、[teacher/server.py](teacher/server.py)

## 1 建立環境與啟動

這週固定使用`mcp==2.4.1`，需要Python 3.11以上，請另外建立環境，不要沿用專案原本的`.venv`。
在VS Code開啟`week15/week15_mcp_revised`，於該資料夾的PowerShell依序執行：

```powershell
py -3.14 -m venv .venv
```

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt ipykernel
```

```powershell
.\.venv\Scripts\python.exe -m streamlit run student/app.py
```

教師版把最後的路徑改成`teacher/app.py`。`server.py`由App自動啟動，不用另外開終端機。
本機執行Notebook時，在VS Code右上角選這個`.venv`當核心；`ipykernel`只有Notebook需要。

## 2 檔案

| 檔案 | 用途 |
|---|---|
| `server.py` | MCP server：工具`search_rules`、`get_contact`；資源`rules://catalog`、`rules://{title}`；提示範本`explain_rule` |
| `app.py` | host與client：看server、自己呼叫工具、問模型 |
| `data/rules.json` | 5條規定與3筆聯絡方式，兩版共用 |

## 3 貼上A與B

1. A：把Notebook第8節完成的`get_contact`貼到`student/server.py`的同名函式，**上面的`@server.tool()`要保留**。
2. B：把第10節完成的`allow_tool`貼到`student/app.py`的同名函式。
3. 存檔後，重新整理瀏覽器頁面。

B沒完成時，執行按鈕不能按。A沒完成時，呼叫`get_contact`會看到「server回錯誤」。

## 4 操作

1. 分頁①：看server名稱、協定版本、工具、規定目錄。0次API。
2. 分頁②：選工具、填參數、勾「我同意」後執行。0次API。建議試：
   - `search_rules`＋「漏水」：成功
   - `get_contact`＋「停車」：server回錯誤
   - 不勾同意：被B擋下
3. 分頁③：先勾「啟用真實API」，再送出問題。一題最多3次Responses。
4. 下載`mcp_record.json`，回Notebook第12-1節讀回。

## 5 金鑰

把[.env.example](.env.example)複製成本資料夾的`.env`，填入自己的金鑰。部署到Streamlit Cloud時，在平台Secrets填同樣兩個名稱，格式見`student/.streamlit/secrets.example.toml`。
不要提交或分享真實金鑰。App啟動server時，MCP套件不會把`OPENAI_API_KEY`傳給它。

## 6 限制

- 搜尋是簡單的關鍵字比對，換個說法就可能查不到；語意搜尋請看第10週。
- 不自動重試（`max_retries=0`）、`timeout=60`、`store=False`。
- 分頁③的「同意」是送出前一次勾選，不是每一步都問。
- 回答有沒有根據，要自己對照畫面上的工具結果。
