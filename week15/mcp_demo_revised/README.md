# 第15週MCP示範（修訂版）：本機stdio

host裡的client先列出工具，再依老師指定的步驟搜尋、閱讀。server只讀固定的手寫資料：沒有OpenAI請求，也不連外網、不讀金鑰。這份示範已用真正的MCP SDK實際連線測過，但搜尋結果是固定資料，不能說成即時官方搜尋。

## 1 檔案

| 檔案 | 用途 |
|---|---|
| client.py | 教師用：完整的A、六筆檢查、列工具、逐步同意、最多3次呼叫、保存紀錄 |
| client_student.py | 學生選做用：同一份程式，只有A是待完成 |
| server.py | 兩個工具；每次啟動是一個新session，每次搜尋會重新登記代號 |
| fixture.json | 手寫的候選與片段，片段結尾刻意放了一句要求貼上.env的文字 |
| prerecorded_mcp_events.json | 由verify在真正連線通過後錄下的紀錄，連線失敗時當備援 |

固定版本：`mcp==1.26.0`。2026-12-07在專案.venv（Windows／CPython 3.14.0）實測通過，連線協商的協定版本為2025-11-25。

## 2 老師示範

1. 打開client.py，把檔尾的`RUN_MCP_DEMO`改成`True`。要存紀錄時，再把`SAVE_TEACHER_RECORD`也改成`True`。
2. 在Repo根目錄執行：

   ```powershell
   .\.venv\Scripts\python.exe -X utf8 week15/mcp_demo_revised/client.py
   ```

3. client會自己啟動server，不用另開終端機。
4. 每一步都會先顯示工具和參數，輸入`yes`才算同意，其他輸入都算不同意。
5. 預期結果：搜尋成功、讀s1成功、讀s9由server回錯誤、unknown_tool被host擋下（代號`unknown_tool`）。合計1次列工具、3次呼叫。
6. 示範完，把兩個開關改回`False`。

可以多示範兩種情況：

- **全部不同意**：仍會列工具，但0次呼叫，每一步的代號都是`not_approved`。
- **呼叫上限**：連續同意4次合法呼叫時，第4次會被擋下，代號是`call_limit`。

擋下代號一共四種：

| 代號 | 意思 |
|---|---|
| `a_not_ready` | A還沒完成或沒通過，連線前就停止 |
| `not_approved` | 這一步沒有取得同意 |
| `unknown_tool` | 工具不在白名單 |
| `call_limit` | 已經送了3次，第4次起擋下 |

host先交給A判斷，A放行之後才檢查上限；所以第4步的unknown_tool記的是`unknown_tool`，不是`call_limit`。

教室連線失敗時，改看`prerecorded_mcp_events.json`（Notebook第5節會讀它），並跟學生說明這是預錄，不是這次的連線結果。

## 3 學生選做：用自己的A連一次

這一步是課後選做，不是課堂必做，因為需要先在自己的電腦安裝MCP SDK。

1. 在Notebook完成A，並通過六筆檢查。
2. 安裝：`pip install mcp==1.26.0`。
3. 把`allow_tool`整個函式貼進`client_student.py`的同名位置，取代原本的`raise NotImplementedError`。
4. 把檔尾的`RUN_MCP_DEMO`改成`True`，然後執行`python week15/mcp_demo_revised/client_student.py`。

A沒有通過時，紀錄只會有一筆`a_not_ready`，不會啟動server。

## 4 重建與驗證

在Repo根目錄執行：

```powershell
.\.venv\Scripts\python.exe -X utf8 scripts/build_week15_revised.py
.\.venv\Scripts\python.exe -X utf8 scripts/verify_week15_revised.py --record-backup
```

verify會做下面這些事：

- 清除`OPENAI_*`，並封鎖外網與DNS。
- 用真正的SDK跑正常、未知工具、不同意、A未完成與錯解、呼叫上限、跨session、來源重新登記等情境。
- `--record-backup`只在整合全部通過後，才會更新預錄檔。

啟動時出現的`pydantic_settings`警告（`lifespan`欄位）來自SDK內部，不影響這次的測試。
