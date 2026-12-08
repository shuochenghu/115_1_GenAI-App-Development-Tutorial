第15週首版的驗證沒有通過。使用者已請Claude把mcp==1.26.0裝進專案.venv（另外新增cffi 2.1.1、cryptography 51.0.1、httpx-sse 0.4.3、pycparser 3.12、pydantic-settings 2.16.4、PyJWT 2.15.1、pywin32 312、sse-starlette 3.7.1；沒有升級既有套件，pip check通過）。現在不需要也不要連網路或再安裝套件。

請只處理下列問題：修改build／verify、模板或mcp_demo的對應來源後重建，再跑verify到通過；整合通過後用--record-backup產生規劃第3-2節的預錄事件紀錄備援。最後在PROJECT_MEMORY.md第15週首版一節補上修正紀錄，並同步教師導讀與mcp_demo/README中的SDK實測狀態。

錯誤摘要：
- 指令：清空OPENAI_*後執行 .\.venv\Scripts\python.exe -X utf8 scripts/verify_week15.py
- 離線156項通過；SDK整合已經實際跑起來（ListToolsRequest 1次、CallToolRequest 3次），接著在verify_week15.py第193行 integration() 失敗：
  require(data["sha256"] == hashlib.sha256(data["excerpt"].encode("utf-8")).hexdigest())
  TypeError: 'NoneType' object is not subscriptable
  也就是某次tools/call的結果解析後是None（可能是SDK 1.26.0的回傳結構，例如structuredContent／content，和verify的預期不同）。請先確認是verify的解析錯，還是server回傳錯，再修正對的那一邊。
- 另有pydantic_settings的IncompleteFieldDefinitionWarning（lifespan欄位），若只是SDK內部警告、不影響行為，請在教師導讀註明，不需要處理。

界線同前：不呼叫真實付費API，不改其他週，不commit、不push。最後回報改了什麼、verify結果（SDK整合次數、tools/list與tools/call次數）、預錄檔位置。
