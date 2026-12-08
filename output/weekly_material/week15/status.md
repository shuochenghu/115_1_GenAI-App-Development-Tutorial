# 第15週流程進度

- 2026-12-07 階段0完成：沒有week15/，從階段1開始。工作區乾淨（HEAD 724f6f3）。
- 2026-12-07 階段1啟動：Codex規劃（stage1_prompt.md）。補充三點由Claude依課綱整理（本週性質、MCP沿用第13～14週工具、部署沿用第8週）。
- 下一步：Codex完成後摘要規劃 → 關卡一。
- 2026-12-07 階段1完成：Codex產出week15/…_教材規劃.md（271行），PROJECT_MEMORY.md最前面加了規劃一節；沒有改到其他檔案。Codex有讀到官方文件，只有Render的Streamlit專用頁讀不到。
- 等待關卡一：使用者同意規劃，或提出修改意見。
- 2026-12-07 關卡一：使用者同意規劃（「進入首版」），沒有提出修改。Claude在關卡一提出的5點風險（教室跑MCP SDK、A要再貼進client、B-2帳目太細、App必須已能跑、文字太密）使用者沒有採用，留到階段3檢視時再確認。
- 2026-12-07 階段2啟動：Codex首版（stage2_prompt.md；範本已依規劃調整：不做App與N-1）。
- 2026-12-07 階段2部分完成：Codex產出19個檔，雙版各21格（14文字、7程式）。因沙箱不能連PyPI，mcp SDK沒裝，verify exit 1（離線156項通過，SDK整合0次）。Claude複驗結果相同；沒有開啟的付費開關、沒有金鑰、git diff --check通過；課綱只加了一行入口。
- 等待使用者：決定如何安裝mcp==1.26.0（Claude裝進.venv後讓Codex離線補完，或讓Codex開網路重跑）。
- 2026-12-07 使用者選「你裝進.venv」：Claude安裝mcp==1.26.0（另新增8個相依套件，無升級，pip check通過；前後清單在venv_before_mcp.txt／venv_after_mcp.txt）。重跑verify：SDK整合跑起來，但第193行結果為None而失敗。啟動Codex修正（stage2fix1，第1次重試）。
- 2026-12-07 第1次修正完成：錯在verify的解析（server把JSON放在content，verify誤以為structuredContent一定有值），已修正。Claude複驗verify exit 0（191項、SDK session 6、tools/list 6、tools/call 9、付費0）；雙版21格、ID唯一、輸出清空；沒有開啟的付費開關、沒有金鑰；git diff --check通過；預錄檔week15/mcp_demo/prerecorded_mcp_events.json。階段2完成，進入階段3。
- 2026-12-07 階段3完成：review.md（必修M1～M3、建議S1～S5、可不改4項）。等待關卡二：使用者選擇修訂項目。
- 2026-12-07 關卡二：使用者選「全部照建議」（M1～M3、S1～S5）。階段4開始。
- 2026-12-07 階段4、5完成：修訂版build／verify通過（223項、SDK session 7、tools/call 12、付費0）；導讀、README、兩份表、課綱連結、兩份MEMORY與自動記憶都已更新。狀態：完成，未commit。
