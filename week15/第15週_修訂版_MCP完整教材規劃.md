# 第15週修訂版｜MCP完整教材規劃（已確認並製作）

> 2026-12-26使用者同意照建議製作，並要求說清楚為什麼需要MCP、原理與架構。成品與本規劃的差別：第2、3節加寬為7個小節，B移到接上模型之前，共58格。結果見[教師導讀](第15週_修訂版_教師導讀與修訂紀錄.md)。以下保留規劃當時的內容。

規劃日期：2026-12-26（Claude Code依使用者要求）。使用者要求：第15週也要是能完整介紹MCP概念的教材，並能像前面各週一樣，用ipynb逐格說明，再用`app.py`整合。

本檔只是規劃，還沒有修改Notebook、程式或其他教材。

## 1 現有修訂版缺什麼

| 項目 | 現況 | 問題 |
|---|---|---|
| Notebook | 21格，6格程式，都沒有真的使用MCP | 只能看手寫例子和預錄檔，無法逐格講解 |
| 為什麼需要MCP | 只有三種接法比較 | 沒講每個App各自接工具的重複問題 |
| resources、prompts | 只寫「認識名字，不實作」 | 三種能力只教了一種 |
| 怎麼寫server | 只有老師的`server.py`，Notebook沒有說明 | 學生看不到工具規格從哪裡來 |
| 模型怎麼用MCP工具 | 示範裡沒有模型 | 和第13、14週接不起來 |
| 連線方式 | 只有stdio | 沒說明遠端server怎麼連 |
| 整合App | 沒有 | 沒有`app.py`可以收尾 |
| 篇幅 | 150分鐘裡，MCP只有60分鐘 | 其餘90分鐘是部署與期末測試 |

### 1-1 協定已經改版

2026-12-26查閱官方文件：

- MCP現行規格是**2026-07-28版**。教材寫的`2025-11-25`是前一版。
- 新版取消了`initialize`開場握手，也取消協定層的session。每個請求自己帶版本與能力；想先知道server有什麼，用`server/discover`。
- Roots、Sampling、Logging已列為「即將移除」，教材不教。
- Python SDK目前是`2.4.1`。教材固定的`1.26.0`是2026年1月的版本。
- 新版寫法比較短：server用`MCPServer`，client用一個`Client`物件。`Client`可以直接接server物件，不用另開程式，因此適合在Notebook逐格執行。

## 2 新的主線

**一週只做一件事：把「查宿舍規定」做成MCP server，再讓模型透過MCP使用它。**

- 題材沿用期末範例的虛構「青嵐宿舍」規定，學生可以對照[宿舍規定助理](../final_project/example_dorm/README.md)：同樣是查規定，那邊的工具寫在App裡，這週的工具由MCP server提供。
- 查詢改用簡單的關鍵字比對，不用Embedding，重點留在MCP。
- 部署與期末測試縮成最後一節的連結，內容由[期末專題說明書](../final_project/期末專題說明書.md)和[期末驗收表範本](../final_project/templates/期末驗收表_範本.md)負責。

學完後，學生能做到：

1. 說明MCP解決什麼問題，以及它和Tool Calling、Agent的關係。
2. 指出host、client、server各自負責什麼。
3. 分辨tools、resources、prompts，並各舉一例。
4. 寫出一個MCP工具（A）。
5. 說明模型提出呼叫後，程式怎麼檢查、怎麼經過MCP執行、怎麼交回結果。
6. 寫出工具放行規則（B），並說出三個使用外部server的風險。

## 3 Notebook章節（預估36～40格，約13格程式）

| 節 | 內容 | 程式 | 付費API |
|---|---|---|---:|
| 1 | 目標、先備、課程地圖 | 安裝套件 | 0 |
| 2 | 為什麼需要MCP：3個App各接3種工具要寫9份；有共同標準後，各自只做一次 | 無 | 0 |
| 3 | host、client、server；和Tool Calling、Agent的比較表 | 無 | 0 |
| 4 | 寫第一個server：函式、型別提示、說明文字 → 自動變成工具規格 | 建立server與`search_rules` | 0 |
| 5 | 用client連上：連線、列工具、呼叫工具 | 3格，一格一步 | 0 |
| 6 | 成功與錯誤：先看`is_error`，再看內容 | 1格 | 0 |
| 7 | 三種能力：tools（模型決定用）、resources（App讀進來）、prompts（使用者選範本） | resource與prompt各1格 | 0 |
| 8 | **A：自己加一個工具**，再列一次工具，看見它出現 | A定義、A檢查 | 0 |
| 9 | 底層訊息：看一次`tools/call`的請求與回應；連線方式比較stdio與Streamable HTTP | 顯示訊息 | 0 |
| 10 | 接上模型：MCP工具規格 → Responses的`tools` → 模型提出呼叫 → 經MCP執行 → 交回結果 | 離線版1～2格、真實版1格 | 預設0；開啟後最多3次Responses |
| 11 | **B：放行規則**與安全：白名單、使用者同意、工具結果只是資料 | B定義、B檢查 | 0 |
| 12 | 整合App：說明`app.py`怎麼對應前面各節，並讀回App下載的紀錄 | 讀回格 | 0 |
| 13 | 選讀：Responses直接連遠端MCP、在Claude Desktop使用同一個server、遠端授權 | 無 | 0 |
| 14 | 接到第16週：部署、驗收表、報告的連結 | 無 | 0 |

比喻沿用一個就好：MCP像共同規格的插座，不同App都能接上同一個工具；插得上不代表可以隨便用，所以還需要B。

### 3-1 學生練習

- **A：寫工具`get_contact(topic)`**。輸入主題，回傳負責單位與分機；查不到就回報錯誤。約4～6行，學生會用到型別提示、說明文字和回傳值。
- **B：沿用現有的`allow_tool`**。工具在白名單，而且使用者同意，才回傳`True`。

## 4 整合App

```text
week15/week15_mcp_revised/
├─ server.py          MCP server：2個工具、1種resource、1個prompt
├─ teacher/app.py     Streamlit host：含完整A、B
├─ student/app.py     只有B待完成；A放在學生版server
├─ data/              虛構宿舍規定
├─ requirements.txt、.env.example、.gitignore、README.md
```

`app.py`預估150～180行，畫面分三塊：

1. **連線**：顯示server名稱、協定版本、工具清單。0次API。
2. **手動呼叫**：選工具、填參數、按同意後執行。0次API，沒有金鑰也能上課。
3. **問模型**：模型提出工具呼叫，畫面顯示工具與參數，程式依B檢查後經MCP執行，最後回答。每題最多3次Responses，預設關閉。

App用stdio啟動`server.py`，不用另開終端機。下載的紀錄可以回到Notebook第12節讀回。

## 5 課堂時間（150分鐘；自主學習可分三段）

| 時間 | 內容 | 自主學習 |
|---|---|---|
| 0～25 | 第1～3節：概念 | 第一段 |
| 25～65 | 第4～7節：server、client、三種能力 | 第一段 |
| 65～85 | 第8節：A | 第二段 |
| 85～115 | 第9～10節：訊息、接上模型 | 第二段 |
| 115～130 | 第11節：B與安全 | 第三段 |
| 130～150 | 第12節：App整合，第14節收尾 | 第三段 |

## 6 檔案怎麼處理

- 依專案規則，在既有修訂版續改，不另建第三個版本。Notebook檔名不變，期末說明書的連結仍然有效。
- Codex首版（`mcp_demo/`與相關檔案）不動。
- `mcp_demo_revised/`由新的App資料夾取代。舊內容留在Git紀錄。
- 修訂版的B判讀紀錄與上線驗收表：B判讀併入Notebook，上線驗收改用期末版，兩份舊表移除。
- 期末說明書第8節目前寫「選讀：MCP」。是否改成必讀，由使用者決定；預設不改，因為學生只剩一週。

## 7 已確認與還沒確認

已在本機試過（mcp 1.26.0、暫存資料夾、0次付費API）：

- Notebook可以逐格連上MCP server，tools、resources、prompts都能列出與使用。
- 直接照一般寫法用stdio會出現`UnsupportedOperation: fileno`，要另外指定錯誤輸出檔才會成功。所以Notebook改用「直接接server物件」，stdio留給App。

製作時才能確認：

- SDK 2.4.1的實際行為。本次只讀了官方文件，還沒有安裝。它和專案現有套件是否相容，會先在獨立環境測試，再決定要不要升級`.venv`。
- 升級`.venv`後，Codex首版的示範與驗證腳本需要1.26.0，將無法在同一個環境執行。因此新版會使用獨立環境，專案`.venv`維持原樣。
- Colab、Streamlit Cloud上能否由App啟動stdio server、真實API、真人瀏覽器與試教。

## 8 需要使用者決定

| 項目 | 建議 | 另一個選擇 |
|---|---|---|
| SDK與協定版本 | 改用2.4.1與2026-07-28版 | 維持1.26.0，不用裝新環境，但教的是前一版協定 |
| 部署與期末測試 | 移到期末說明書，這週專心講MCP | 保留一節簡短部署檢查 |
| 整合App | 做，含模型 | 只做Notebook |

製作時需要在獨立環境安裝`mcp==2.4.1`與其相依套件（來源PyPI）。

## 9 官方文件（2026-12-26查閱）

- [MCP架構](https://modelcontextprotocol.io/docs/2026-07-28/learn/architecture)
- [2026-07-28版主要變更](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [即將移除的功能](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
- [Python SDK](https://py.sdk.modelcontextprotocol.io/)與[1.x升級說明](https://py.sdk.modelcontextprotocol.io/migration/)
- [OpenAI remote MCP](https://developers.openai.com/api/docs/guides/tools-connectors-mcp)
