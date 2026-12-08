請依week15/生成式AI應用開發_第15週_MCP概念、部署與專題測試_教材規劃.md（使用者已於2026-12-07同意，不需修改）製作第15週教材首版。

開工前依AGENTS.md讀PROJECT_MEMORY.md、教材製作技能與慣例，並參考第14週現行修訂版（scripts/build_week14_revised.py、scripts/verify_week14_revised.py、week14/week14_agent_revised/）的build／verify寫法。

產出（依規劃第8、9節的取捨：不新增Streamlit App、不加統一N-1讀回格）：
- scripts/build_week15.py（必要時加scripts/templates/下的檔案）與scripts/verify_week15.py
- 由build產生的學生版／教師版Notebook與同名閱讀版Markdown（穩定ID前綴w15-，清空輸出），只有A答案與B判讀提示不同
- 規劃第3節的教師MCP示範：本機stdio的client／server、固定資料、操作README、requirements（固定已實測的MCP Python SDK版本）、預錄事件紀錄備援
- 規劃第5、7節的上線驗收表／B表（Markdown）
- 手寫的week15/第15週_教師導讀與驗證紀錄.md
- 課綱第15週入口連結

要求：
- 程式格首行寫「# 用途：…；先備：…；N次API」；跨格名稱用scripts/notebook_cell_notes.py產生
- Notebook與MCP client共用的allow_tool函式AST相同，並由verify檢查
- 測試時清空OPENAI_*並禁止對外網路；用真正MCP SDK做本機stdio整合測試（列工具、正常搜尋→閱讀、未知來源被server拒絕、未知工具被host擋下、A未完成或未同意時0次tools/call）
- 所有RUN_*與SAVE_TEACHER_RECORD預設False；max_retries=0、timeout=60、store=False

完成後執行build與verify直到全部通過，並在PROJECT_MEMORY.md最前面新增一節「第15週MCP概念、部署與專題測試首版（日期，Codex）」。

界線：不呼叫真實付費API；不修改其他週的教材與第9～14週共用模組；不commit、不push。安裝MCP SDK只裝進專案.venv或暫存環境，並在回報中寫明版本。

最後回報請列出：新增的檔案、雙版格數、verify結果（模擬或本機測試次數）、真實API次數、沒驗證的項目。
