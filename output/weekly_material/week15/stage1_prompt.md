請製作第15週「MCP概念、部署與專題測試」的教材規劃，目前只做規劃，不製作Notebook、App或build／verify。

開工前依AGENTS.md：讀PROJECT_MEMORY.md、skills/course-material-authoring/SKILL.md與references/conventions.md、課綱第15週（含「十二、MCP 教學定位」的建議時間配置、「十六、期末專題最低要求」），以及第14週現行修訂版（week14/第14週_修訂版_教師導讀與修訂紀錄.md與修訂版Notebook）。第8週的Streamlit Community Cloud部署教材也請參考，避免重複。

產出：week15/生成式AI應用開發_第15週_MCP概念、部署與專題測試_教材規劃.md，內容包含：
- 學習目標、與第14週的銜接、往第16週期末發表的鋪路
- 一條課堂主線；替代做法放選讀
- 150分鐘時間表（必做／擇一／選讀分開）
- 學生A（唯一程式TODO）與B（判讀活動）
- 每個活動的真實API請求次數與上限
- App形式、下載紀錄與Notebook的N-1讀回格
- 預計程式規模，並與第14週比較
- 驗證計畫

完成後在PROJECT_MEMORY.md最前面新增一節「第15週教材規劃（日期，Codex）」。

界線：不呼叫真實付費API；不修改其他週的教材與共用模組；不commit、不push。若需要網路查官方文件卻無法連線，請在最後回報中列出沒查到的項目。

本週補充（Claude依課綱整理）：
- 第15週和前幾週不同，一半是MCP概念與示範，一半是期末專題部署、secrets、成本／安全／隱私與錯誤記錄的上線檢查。上面清單中的A、App、下載與N-1讀回格若不適合本週，請在規劃中說明採用或不採用的理由，不要為了湊項目而加。
- MCP示範請盡量沿用第13～14週的官方文件查核工具（例如search_official／read_official_page），讓學生看到同一個工具在Tool Calling、Agent與MCP三種接法下的差異；課綱說明不要求學生從零寫MCP Server。
- 部署部分請沿用第8週已教過的Streamlit Community Cloud流程，只補期末專題需要的新檢查；Render放選讀。

最後回報請列出：新增或修改的檔案、主要設計決策、驗證過的項目、沒驗證的項目。
