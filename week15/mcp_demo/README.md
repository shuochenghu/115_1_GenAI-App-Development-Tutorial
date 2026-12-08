# 第15週教師MCP示範：本機stdio

本機host內的client列工具，再由教師指定搜尋→閱讀。後端只讀固定資料，沒有OpenAI client、模型請求或外網抓頁；不需要金鑰、不讀.env或Secrets。已通過真正本機stdio整合，不能把固定結果說成即時官方搜尋。

## 1 檔案與版本

| 檔案 | 用途 |
|---|---|
| client.py | 教師完整規則、六筆A前檢、列工具、逐次同意、最多3次呼叫、事件保存 |
| client_student.py | 相同配套，只保留A骨架；貼入Notebook同一答案即可 |
| server.py | SDK FastMCP的兩個工具；每個stdio程序一個session，搜尋清空來源登記 |
| fixture.json | 2026-12-07製作的手寫候選、HTML與片段，附官方參考網址；非下載原文 |
| protocol_illustration.json | 手寫協定示意，未實際連MCP，不能當預錄 |
| prerecorded_mcp_events.json | 只有真正SDK整合成功才生成的預錄備援；缺檔代表尚無實測備援 |

requirements固定為 **mcp==1.26.0**，使用該標籤的ClientSession／FastMCP介面。2026-12-07已在專案.venv（Windows／CPython 3.14.0）實測通過，initialize協商協定為2025-11-25。[v1.26.0官方client範例](https://github.com/modelcontextprotocol/python-sdk/blob/v1.26.0/examples/snippets/clients/stdio_client.py)、[版本相依](https://github.com/modelcontextprotocol/python-sdk/blob/v1.26.0/pyproject.toml)。協定版本讀initialize的協商結果，不從網頁規格日期猜測。

## 2 安裝與驗證

目前專案.venv已安裝所需套件，不需連網或再安裝。在Repo根目錄的PowerShell執行：

```powershell
.\.venv\Scripts\python.exe -X utf8 scripts/build_week15.py
.\.venv\Scripts\python.exe -X utf8 scripts/verify_week15.py --record-backup
```

verify會清除OPENAI_*，主程序與stdio子程序禁止非loopback網路與DNS；Windows事件迴圈本機socketpair可用。測試不載入.env，不讀Secrets，也不安裝套件。其他電腦若缺SDK，需另備固定版本與相依套件後再驗證。

預設verify缺SDK會失敗；`--offline-only`只檢查靜態、A與實際工具函式，**不能代替stdio整合**。`--record-backup`僅在真正整合通過後保存本次事件；一般build不捏造或覆蓋預錄。

## 3 教師示範

1. 在client.py檔尾改`RUN_MCP_DEMO = True`；`SAVE_TEACHER_RECORD`需要存檔才改True。這兩個開關預設False。
2. 從Repo根目錄執行：

   ```powershell
   .\.venv\Scripts\python.exe -X utf8 week15/mcp_demo/client.py
   ```

3. client會自動啟動server，不需另一個終端機或HTTP埠。先通過A六筆檢查，再初始化及列工具。
4. 每一步先顯示工具／參數，再輸入`yes`同意該次操作；其他輸入視為不同意。未知工具即使同意仍會被擋下。固定四步為搜尋、讀s1、讀s9、未知工具。
5. 預期兩個工具；搜尋與讀s1成功，讀s9的SDK結果isError=True，未知工具是host的blocked事件。共1次tools/list、3次tools/call；其中失敗也算呼叫。初始化及結束訊息另計，不當成模型請求。
6. 全部不同意仍可列工具，但0次tools/call。A未完成或規格不合，在連線前停止。重新啟動會換session與空來源；本題新搜尋也清空先前來源。
7. 檔尾會印本次JSON；啟用保存時寫teacher_mcp_record.json（已忽略）。示範完成將兩個開關恢復False。

不要單獨啟動server後期待聊天介面；它的stdout是協定通道，不能放print提示。發生啟動或傳輸錯誤時client不保存半成品為成功紀錄；看錯誤類別後切換備援。

## 4 學生A

先在Notebook完成allow_tool並通過六筆檢查，再貼同一函式到client_student.py對應位置。保留輸入型別檢查，其他程式不用改。自行啟用檔尾開關後，用同樣命令改執行client_student.py。這是移入同一答案，不是第二個TODO，也不要求改自己的期末App。

`run_demo(rule, consent, actions, record)`只供教師驗證回查：rule是A函式；consent預設None逐次詢問，bool由測試提供；actions預設四個固定步驟；record預設建立新dict，可讓測試觀察失敗前的計數。學生不用改這四個參數。

## 5 事件與備援

正常紀錄含mode、SDK／協定版本、session、時間、events、counts。工具結果外層是SDK content／structuredContent／isError，內層才是ok／candidates／excerpt等欄位；MCP請求識別不是OpenAI call_id。本檔記應用層事件，沒有冒充完整JSON-RPC封包擷取。

本配套的`-> dict`工具在SDK 1.26.0下，成功結果的structuredContent為null，JSON放在content的單一text區塊，屬正常回傳。verify先拒絕isError，再解析structuredContent或文字JSON並檢查內層資料；server錯誤文字不能當成功JSON。

已提供prerecorded_mcp_events.json，供規劃第3-2節與Notebook第5節備援：真正本機stdio傳輸，1次tools/list、3次tools/call，包含成功、server拒絕及host擋下事件；結果仍是fixture。保留mode的預錄標記，播放不算本次重新連線。執行上面的`--record-backup`可在完整整合通過後更新預錄；缺檔時Notebook只提示，不補造成功。protocol_illustration.json仍只是手寫協定示意。

固定資料的片段與HTML均是手寫；網址僅供人工回查。sha256驗證片段一致性，不證明官方來源、權限、安全完備或搜尋模型品質。沒有任何即時付費後端；既有專題的OpenAI設定仍依教材max_retries=0、timeout=60、支援時store=False，不在此另造無用途的OpenAI請求。

## 6 驗證界線

完整verify與--record-backup均通過，各191項assertion、6個SDK session、6次tools/list、9次tools/call；真實付費API與外網HTTP均0次。啟動時的pydantic_settings IncompleteFieldDefinitionWarning（SDK內部lifespan欄位前向參照）仍保留，本次預設stdio流程及收尾未受影響，未測自訂lifespan。詳細修復與累計次數見[教師導讀](../第15週_教師導讀與驗證紀錄.md)。本示範無模型、無Cloud、無真人瀏覽器驗收；不等於期末App已上線。
