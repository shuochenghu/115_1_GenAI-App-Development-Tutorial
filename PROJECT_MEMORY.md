# 專案工作記憶

此檔用來保存可隨專案移動的工作狀態，方便在不同電腦或不同 AI 工具中接續處理。請勿在此檔寫入 API key、密碼、信用卡、學生個資或其他機密資料。

## 第15週修訂版改為完整MCP教材（2026-12-26，Claude Code依使用者要求）

- 使用者要求第15週能完整介紹MCP（為什麼需要、原理與架構），像前面各週用ipynb逐格說明、用`app.py`整合；同意規劃`week15/第15週_修訂版_MCP完整教材規劃.md`後，在既有修訂版上改寫。
- **SDK與協定**：改用`mcp==2.4.1`、2026-07-28版協定（`MCPServer`、`Client`；沒有initialize握手）。**需要獨立環境**（建立方式見App的README）；專案`.venv`維持1.26.0給Codex首版。
- Notebook雙版各58格（21格程式），檔名不變：第2節為什麼需要MCP、第3節架構與原理（角色圖、兩層、8步流程、和Tool Calling／Agent的關係）、4～7節server／連線／錯誤／三種能力、8節A＝`get_contact`、9節底層訊息、10節B＝`allow_tool`、11節接模型（一題最多3次Responses）、12節App與讀回。
- 新增App`week15/week15_mcp_revised/`（teacher／student各有`server.py`、`app.py`；教師版app 226行、server 62行；資料為期末範例的虛構青嵐宿舍）。共用函式寫在`scripts/templates/week15_mcp_*_revised.py`，build取出放進Notebook。
- 移除舊修訂版的`mcp_demo_revised/`、B判讀紀錄、專題上線驗收表（可從Git找回）；部署與驗收改看`final_project/`。Codex首版檔案不動。
- 標註工具不認得頂層await，只在`build_week15_revised.py`內處理；共用模組`notebook_cell_notes.py`沒有改，第9～13週不用重建。
- 驗證：`verify_week15_revised.py`五部分同時執行（static、sdk、model、notebook、app），依App的requirements版本全部通過；11種模型情境、19次模擬Responses；內建瀏覽器看過三個分頁並成功呼叫工具。**Codex首版`verify_week15.py`現在會失敗**：它檢查week15不能有`app.py`；首版檔案未變，依「原版不改」沒有改腳本，待使用者決定。
- 真實API（同日，使用者同意並放好App的`.env`）：新增`scripts/live_week15_revised.py`（需`--yes`），跑1題共3次Responses（gpt-5.4-mini）：`search_rules`「漏水」→`get_contact`「緊急報修」→回答，內容都有工具結果支持；剛好用滿上限。紀錄`week15/live_check_record.json`，不含金鑰。
- 未測：真實模型的資料不足／沒同意／範圍外情況、Colab、Streamlit Cloud啟動stdio server、試教。未commit、未push。

## 期末專題SDD做法與製作範例（2026-12-21，Claude Code依使用者要求）

- 決定（使用者）：課程上到第14週；本週公布期末專題做法，學生實作一週，**第16週課堂報告**；第15週（MCP）來不及上，改為自主學習。期末用SDD（規格驅動開發），**允許學生用AI寫程式**，結果**必須部署到Streamlit Community Cloud**。
- 使用者先要規劃（`final_project/期末專題製作範例_規劃.md`），同意後照預設製作：題目「宿舍生活公約問答助手」（不在課綱第十七節建議題目內，避免照抄）、拿掉離線模式、說明書與兩份範本一起做。
- 新增`final_project/`：`期末專題說明書.md`（時程、繳交、最低要求、SDD五步、從第11／13／14週精簡版App改起、RAG與Function Calling的SPEC差異表、AI寫程式三規則、第16週報告流程與評分10／40／20／20／10、第15週自主學習分必讀部署／必做驗收／選讀MCP、費用與金鑰）；`templates/SPEC_範本.md`（9欄：一句話、核心流程、必做≤3與不做、資料、分工、驗收情境、成本上限、給AI的規則、修改紀錄）；`templates/期末驗收表_範本.md`（由第15週修訂版驗收表改成期末版，拿掉B判讀與Notebook第8節引用，加SPEC驗收情境與AI使用說明；第15週原檔未改）。
- 範例`final_project/example_dorm_rag/`（可直接當Repo根目錄部署）：`app.py`237行，起點第11週修訂版教師App（225行）；9個函式＋INSUFFICIENT／INSTRUCTIONS與第11週AST相同。改動4處：①`load_chunks`讀`data/*.txt`、來源＝檔名；②文件向量第一題與問題合成1次Embedding、成功才存`session_state`，之後只算問題；③`MAX_QUESTIONS=10`，送出前先計題（失敗也算），缺金鑰／空白問題不送不計；④住宿生畫面、檢索設定收進expander、下載`dorm_qa_record.json`。每題1次Embedding＋最多1次Responses。`data/`3份虛構「青嵐宿舍」規定共18段；`questions.json`5題（一般×2、改寫、資訊不足、文件外）。另有填好的`SPEC.md`（含給AI的規則8條與2筆修改紀錄）、`AI使用紀錄.md`（標明示意）、`README.md`、`期末驗收表.md`（雲端與真實API欄位照實寫未測）、requirements（同第11週）、`.env.example`、`.streamlit/secrets.example.toml`、`.gitignore`。
- 驗證：新增`scripts/verify_final_project_example.py`（不放學生Repo），清空`OPENAI_*`、真實SDK＋MockTransport＋AppTest：共用AST、資料start/end、5題情境請求數與來源、文件向量重用、rerun不重送、無證據只送Embedding、429／逾時、第11題擋下0請求、第一題失敗不存向量、金鑰不入紀錄、.gitignore與範本、8份Markdown連結與標題。全部通過；`git diff --check`通過。真實付費API 0次。
- 後續（同日，使用者同意跑真實API並放好`final_project/example_dorm_rag/.env`）：新增`scripts/live_final_project_example.py`（需`--yes`，只讀範例`.env`，用app.py同一組函式跑questions.json 5題；`--only N`只重跑第N題；結果存`final_project/live_check_record.json`，不含金鑰與向量）。第一次實跑10次請求（gpt-5.4-mini、text-embedding-3-small）：大門、冷氣報修、住宿費（資訊不足）、明天下雨（文件外）都通過；**情境2改寫題失敗**：第一名證據是訪客段（0.553），模型卻回答資訊不足，原因是資料只寫「8點到10點進入宿舍」，沒寫幾點離開。已把`data/門禁與訪客.txt`改成「8點到10點之間待在宿舍，晚上10點以前必須離開」，**修改後尚未重測**（重測需2次請求，等使用者同意）。門檻觀察：相關問題第一名0.55～0.66，不相關問題最高仍有0.28～0.49，0.2擋不掉，靠模型規則；維持0.2。範例驗收表改填本機真實結果（情境2待修，收尾改成這筆真實問題與門檻觀察），README限制補門檻觀察。verify改成允許本機`.env`存在但必須被git忽略，重跑全部通過。第一次實測紀錄另備份在`output/final_project_checks/live_run1_backup.json`。
- 後續（同日）：使用者問範例有沒有Agent（沒有，只走RAG），問加Agent是否可行，並要求「有Agent也要有RAG」。先寫`final_project/期末專題Agent進階範例_規劃.md`，同意後製作`final_project/example_dorm_agent/`（Agent＋RAG進階範例，RAG版範例只加一行連結）。`app.py`409行：第1節6個RAG函式（read_setting、split_chunks、cosine_similarity、rank_chunks、embed_texts、load_chunks）與RAG版AST相同；工具`search_rules`（RAG檢索：第一次查詢時全部片段＋查詢合成1次Embedding並存入library，之後只算查詢；前3段、門檻0.2；段落登記r1、r2…，再查到沿用原代號）與`draft_repair_form`（location／problem／urgent，產生草稿不送出）；迴圈照第14週精簡版：LIMITS 5輪、查詢3次、報修單1次，`stop_reason`回tool_limit／repeated_action，擋下後只能回答；FINAL_FORMAT（status、answer、source_ids），`check_answer`只准引用查到的代號；紀錄9欄（question、model、steps、sources、form、answer、stop、requests、error）；畫面每session最多40次請求（一題最多8次，超過就擋下）。另有questions.json 6題（一般、多步驟、工具選擇、緊急、資訊不足、範圍外）、SPEC（2筆修改紀錄）、README（含RAG版與Agent版比較表、成本表）、驗收表（真實API與雲端都寫未測）、AI使用紀錄（示意）、資料與設定檔同RAG版。說明書第5節加進階範例連結，並寫成「建議」Agent組至少有一個RAG檢索工具（規劃第9節三項都採預設）。新增`scripts/verify_final_project_agent.py`（MockTransport排定Responses＋關鍵字假向量＋AppTest；21個run_agent情境、模擬Responses 49次、Embedding 19次）與`scripts/live_final_project_agent.py`（需`--yes`，6題最多48次請求，結果存`final_project/live_check_agent_record.json`，尚未執行）。兩個範例的verify都通過；真實API 0次。
- 後續（同日，使用者同意跑真實API，上限約50次）：本輪共37次真實請求（加上先前RAG版10次，本日合計47次）。Agent版6題17次：一般、緊急（分機100）、資訊不足、範圍外通過；**工具選擇**順序正確但把冷氣滴水填成urgent=true；**多步驟**只查1次（只查訪客、沒查記點）。修正與重測：①`draft_repair_form`的urgent說明改成「只有查到的規定列為緊急報修才填true；規定寫明一般報修流程的（例如冷氣不冷或滴水）填false」→ 重測通過（4次）；②INSTRUCTIONS加「問到違規後果要另外查記點或處罰規定」→ 重測仍只查1次（3次），模型說規定沒寫處分；③真正原因在資料：兩個範例的`data/門禁與訪客.txt`（兩份保持相同）補上「訪客指不住在青嵐宿舍的人，包括住宿生的親友」與「訪客違規時由該住宿生負責，並依生活公約的規定記點」，Agent情境2問題改成「我朋友不住宿舍，晚上十點半還在交誼廳，我會被記幾點？」→ 重測查3次、引用兩份檔案（7次）。RAG版情境2：只改「進入」→「離開」後重測仍回答資訊不足（2次）；問題改成「我朋友不住宿舍…」仍不足（2次）；補上訪客定義後通過（2次）。訪客段分數0.617→0.532，晚歸段排第一，但仍在前3。兩個驗收表、兩份SPEC修改紀錄（RAG版3筆、Agent版4筆）、Agent版AI使用紀錄第4節、README行數（412）已同步；兩個verify重跑通過。實測紀錄：`final_project/live_check_record.json`（RAG第一次，舊資料）、`live_check_record_q2_rerun.json`、`live_check_agent_record.json`（Agent第一次）、`live_check_agent_record_q2_rerun.json`、`live_check_agent_record_q3_rerun.json`，皆不含金鑰。
- 後續（同日，使用者說「全部重跑」）：資料定稿後兩個範例全部重跑，共31次真實請求（RAG版5題10次、Agent版6題21次；本日累計78次）。第一次紀錄先備份到`output/final_project_checks/live_run1_backup.json`、`live_agent_run1_backup.json`，主紀錄`live_check_record.json`、`live_check_agent_record.json`改為定稿結果。RAG版5題全通過；Agent版6題全通過（多步驟查3次、冷氣滴水urgent=false、漏水分機100、範圍外不用工具）。新發現：Agent情境5（住宿費）回insufficient時，模型把3段不相關段落填進source_ids，App第397行會在答案下列出它們，看起來像引用（第一次是空的）；驗收表情境5標「畫面待改」，第6節記為未修問題，**尚未修改App**。之後使用者說「Fix it」：App第5段顯示改成只有`status == "answered"`才列出引用段落（app.py 413行），verify的AppTest加「資訊不足但填了source_ids → 不列段落」情境（第二題後、429前，請求數斷言改為4+3+3+1）；驗收表情境5改為通過、第6節記第三筆修正，SPEC修改紀錄5筆，README行數413。未再呼叫真實API。兩份驗收表已更新為定稿結果與累計次數（RAG 26次、Agent 52次）。
- 後續（同日，使用者要求「如果有兩個版本，請整合成1個」並選擇只保留Agent版、RAG版直接刪除）：`.env`從`example_dorm_rag/`移到保留的資料夾，`example_dorm_agent/`改名`final_project/example_dorm/`（App標題改「宿舍規定助理（Agent＋RAG）」）；**已刪除**`example_dorm_rag/`、RAG版verify與live腳本、RAG版實測紀錄與備份。`scripts/verify_final_project_agent.py`→`verify_final_project_example.py`（共用5個RAG函式改與第11週教師版比AST、requirements與第11週比、final_project全部9份Markdown連結與SPEC範本），`live_final_project_agent.py`→`live_final_project_example.py`（只讀`example_dorm/.env`）；實測紀錄改名`final_project/live_check_record.json`、`live_check_record_q2_rerun.json`、`live_check_record_q3_rerun.json`，第一次紀錄備份`output/final_project_checks/live_run1_backup.json`。使用者要求功能說明與使用方式：README重寫為第1節功能說明（使用者可做什麼、RAG與Agent分工表、架構）、第2節使用方式（本機、操作畫面、部署、驗收、改成自己的題目）、第3節成本、第4節限制、第5節驗證。SPEC、AI使用紀錄（第1天改為先做RAG骨架）、驗收表、SPEC範本、說明書連結都改指向`example_dorm/`；兩份規劃文件開頭加整合註記、內文保留當時名稱。verify通過（模擬Responses 51次、Embedding 20次、21情境、9份Markdown），未再呼叫真實API。
- 後續（同日，使用者問SPEC是否足以讓AI生成程式，並同意補強）：範例`example_dorm/SPEC.md`第2節加「2-1 介面」（資料格式、兩個工具的參數限制與回傳、每題上限、最後答案格式與不合格處理、畫面7項、設定變數），第8節加規則10（給模型的規則必含項目）、11（出錯處理）；第9節加一筆，驗收表改為SPEC修改紀錄6筆。`templates/SPEC_範本.md`同步加2-1介面空白表，路線改為RAG／Function Calling／Agent（建議含RAG工具），規則7加例子；說明書第4節第1步與5-1表加2-1介面說明。仍是9個主欄位，verify通過。
- 2026-12-22：使用者要求刪除`final_project/example_dorm/.env`（已刪；金鑰未進過Git）。之後要跑真實API需請使用者重新放金鑰，跑完提醒刪除。
- 未測：改名與標題變更後沒有再用真實API跑；情境5修正後只做離線驗證；Streamlit Cloud部署、真人瀏覽器、Colab不適用、試教。課綱第十二節與第15週教師導讀尚未補註「改為自主學習」。未commit、未push。

## 第14週精簡版：另存新版本（2026-12-19，Claude Code依使用者要求）

- 使用者認為第14週修訂版太瑣碎：看前面格子不知道作用、要讀到後面才懂；record欄位太多，難講難懂。要求另存一個版本、保留原檔。修訂版與Codex原版都沒動。
- 新增檔案：`scripts/templates/week14_agent_core_lite.py`、`scripts/build_week14_lite.py`、`scripts/verify_week14_lite.py`、`scripts/live_week14_lite.py`；產物`week14/生成式AI應用開發_第14週_Agent基礎與工作流程_精簡版_學生版／教師版.ipynb`（＋閱讀版.md）、`week14/week14_agent_lite/`（student／teacher app.py、requirements、.env.example、.gitignore、secrets範例）；手寫`week14_agent_lite/README.md`、`B紀錄表.md`、`week14/第14週_精簡版_教師導讀.md`。
- 設計：每版34格（修訂版50格），ID前綴w14l-。順序改成先看全貌：第4節用手寫的模型選擇跑離線迴圈（①問模型②A檢查③執行工具④交回結果，五情境改case），之後各節標題寫「迴圈第幾步」：第5節A（stop_reason，規格與8筆檢查不變）、第6節兩個工具（比較表＋search_official、read_official_page）、第7節模型規則、check_call／check_answer、new_record＋run_agent；第8節真實一格＋8-1老師實跑紀錄（由real_records.json產生，未實測時寫未測）；第9節App與讀回；第10節B。record只留7欄：question、model、steps、pages、answer、stop、api_calls。刪掉requests分層、usage、web_calls、sha256、讀取時間、search_call_id、引用交叉比對、call_id重複、1MB串流、拒答判斷、HTML短例、工具來回示意、迴圈短例、教師保存、語法短例。閱讀改httpx.get、留3000字元；重複改為完全相同才算。原本預設的turn_limit結束原因永遠走不到，已刪除，stop起始為None。使用者中途要求「每個函式的作用都要說明清楚」：所有函式docstring改成作用／輸入／回傳，定義它的那一節點名函式與作用，App的read_setting、step_rows也補；教師導讀有函式一覽表。
- 驗證：清空`OPENAI_*`後build與verify全部通過（mock_api 81、mock_http 17、30條完整路徑；AppTest雙版＋完成A的學生版；讀回8類竄改；禁止真實連外）。真實API 0次。
- 使用者同意驗證可用真實API，但本機沒有任何`.env`或OPENAI_API_KEY環境變數，無法實跑。`live_week14_lite.py`已寫好：需加`--yes`、只讀`week14_agent_lite/.env`、兩題最多12次Responses＋4次網頁讀取，結果存`sample_data/real_records.json`，重建後顯示在8-1並由verify用full_check檢查。
- 後續（同日）：第4節迴圈全貌格每輪分行印出「①【模型回覆】」「②A」「③【工具回覆】」「④交回」，變數改名`model_replies`、`tool_reply`、`reason`；第4節說明加入三種標籤對照表（本格名稱→第7節run_agent的`response`、`result`、`reason`），7-2與run_agent註解同步標出【模型回覆】【工具回覆】。重建與verify通過，真實API 0次。
- 後續（同日）：record第一次出現在6-1，於6-1開頭加入「先認識record」：7欄位的型別、內容、誰寫入（含steps的turn／tool／arguments／result或blocked、pages的url／text、answer三欄），以及搜尋→閱讀→回答的完整JSON範例與兩點說明；7-2表格前註明細節見6-1。格數不變（34格），重建與verify通過。
- 後續（2026-12-20）：run_agent加參數`log_file=None`：給檔名時，每一輪完整的【模型回覆】、A判斷與【工具回覆】（不截短）只寫進該檔、不印在畫面；第8節真實格用`log_file="agent_log.txt"`，畫面保留原本的逐步摘要（輪次、工具、參數、已執行／擋下）與結果，詳細內容只在檔案；App不給。失敗時不論有沒有log_file都在畫面印出停止原因；check_call、check_answer、未完成等ValueError改成具體訊息（例如「引用了沒有讀到原文的頁面：s2」）。原本試做的verbose（印到畫面、截200字）依使用者改變心意改成寫檔。verify新增：無log_file成功時0輸出、有log_file時畫面0輸出且檔案內容完整、失敗印原因、Notebook真實格在暫存資料夾寫agent_log.txt。重建與verify通過，真實API 0次。
- 未測：真實API、Colab、Streamlit Cloud、真人瀏覽器、試教。未commit、未push。

## 第14週修訂版：第4節兩個工具比較表（2026-12-19，Claude Code依使用者要求）

- 使用者問兩個工具差在哪，同意放進第4節。改`build_week14_revised.py`第4節說明格：原四欄工具表換成一句話（search_official找頁面、read_official_page讀頁面）、圖書館比喻，與八列比較表（模型要填、誰真的去做、算哪種請求、上限、交回的觀察、是不是原文、能否被引用、附帶作用），再一段「為什麼兩個都要」（併入原「搜尋摘要不是原文、要回答必須先讀過頁面」）；source_id理由段落保留在後。程式格不變；雙版仍50格，格ID不變。教師導讀第5節8～10列同步。
- 驗證：清空`OPENAI_*`後build與verify全部通過；`git diff --check`通過。真實API 0次。未commit、未push。

## 第14週修訂版：8-3加入完整record範例（2026-12-19，Claude Code依使用者要求）

- 使用者問record到底是什麼，同意加進8-3。改`build_week14_revised.py`的8-3說明格（標題改「每一步都記下來：record是什麼」）：先一句定義（一題一份紀錄dict，App下載的agent_record.json就是它），再放正常路徑跑完的手寫示意record（trace 3筆、requests 4筆含1筆search、sources s1、final、counts），加「組／欄位／記什麼／誰寫進去」表，以及三個易卡點（trace與requests不同、為何把record傳進search_official、new_record預設turn_limit）；原有兩個記錄原則、kind與counts說明保留，最後一句說明record用在第9節、App、11-1與B。程式格不變；雙版仍50格，格ID不變。教師導讀第5節31～38列同步。
- 驗證：清空`OPENAI_*`後build與verify全部通過；`git diff --check`通過。真實API 0次。未commit、未push。
- 另：兩個工具比較表已在下一筆加入第4節。

## 第14週修訂版：第4節source_id理由改寫（2026-12-19，Claude Code依使用者要求）

- 使用者問網域已限定Python、Streamlit，為何還要source_id。原句「這樣模型就無法讓程式去讀任意網站」理由不成立（網域本來就檢查兩次）。改`build_week14_revised.py`第4節說明格：先說網域已在搜尋（allowed_domains）與閱讀前（official_url）檢查兩次，代號保證的是「這頁是本題剛搜尋到的」；列四點（不讓模型憑記憶編網址、不讀和本題無關的官方頁、讓B與11-1回查來源、引用一對一好比對），再補一句網頁注入「請去讀某網址」也無法照做。程式格不變；雙版仍50格，格ID不變。教師導讀第5節8～10列同步。
- 驗證：清空`OPENAI_*`後build與verify全部通過；`git diff --check`通過。真實API 0次。未commit、未push。

## 第15週修訂版：七處說明補清楚（2026-12-19，Claude Code依使用者要求）

- 使用者要Claude檢查第15週有哪裡說明不清楚，列出七處後使用者選「改第15週七處」。改`build_week15_revised.py`：①第8節第14週型Agent預算改成「12次Responses（其中最多4次是搜尋請求，不另外加）＋4次網頁HTTP」，對齊第14週3-1；②第2節三種接法表：第13週改「程式排好固定兩步：先prepare_search，再web_search」，第14週改「App限定官方網域與次數，並決定何時擋下」（對齊兩週的範圍改由模型判斷）；③第7節補五種狀態，問題改成比較三筆（哪筆有輸出、算成功嗎、哪筆送出卻沒輸出→看狀態不看文字），短例格多印輸出；④借書比喻從第2節移到第3節並對到tools/list、A、tools/call；⑤第3節補host與client都在client.py、server是server.py、stdio是本機標準輸入輸出不經網路，去程「檢查A」註明第4節；⑥3-1 scope固定Streamlit補原因；⑦第4節「完整版規則」改成「client.py已內建A的完整答案」。每版21格不變。教師導讀格表第3、4、16～18、19列同步。
- 驗證：清空`OPENAI_*`後build與verify全部通過（SDK 1.26.0、協定2025-11-25）；`git diff --check`通過。真實API 0次。未在Colab開啟。未commit、未push。
- 第14週第4節source_id理由改寫已在下一筆完成。

## 第14週修訂版：8-2的record["trace"][-1]說明改寫（2026-12-19，Claude Code依使用者要求）

- 使用者反映8-2的`event = record["trace"][-1]`完全看不懂。改`build_week14_revised.py`的8-2說明格：用三點加例子說明trace是list、`[-1]`取最後一筆、run_agent在呼叫search_official前剛append這次搜尋（8-4④）所以最後一筆就是這次搜尋，以及turn、call_id用在搜尋請求紀錄與候選頁的search_call_id（11-1讀回靠它）。核心模板`week14_agent_core_revised.py`該行補註解「run_agent剛記下的這次搜尋；下面用它的turn與call_id」（只加註解，AST不變）。雙版仍50格，格ID不變。教師導讀第5節31～38列同步。
- 驗證：清空`OPENAI_*`後build與verify全部通過；真實API 0次。未commit、未push。
- 第15週七處說明與第14週第4節source_id理由改寫，都已在之後的紀錄完成。

## 第14週修訂版：六處說明補清楚（2026-12-19，Claude Code依使用者要求）

- 使用者要Claude自行檢查第14週還有哪裡說明不清楚；通讀教師版50格後列出六處，使用者選「全部修改」。改`build_week14_revised.py`：①第4節說明格把「和第13週第6節Skill對照相同」改成直接說明工具四部分，並在規格格前加六個名稱（SCOPES、LIMITS、INSTRUCTIONS、TOOLS、FINAL_FORMAT、STOP_LABELS）的「是什麼／後面哪裡用到」表；②4-1寫明「第13週的A（build_search_task）」，「不必靠A停止」改成「不必靠build_search_task擋下」並註明本週的A是stop_reason；③4-3補「不跟轉址是因為可能被帶到官方網域以外」；④7-2改成「這次又要搜尋時，已搜尋1次→放行（第2次）；已搜尋2次→擋下（第3次）」；⑤8-2補說明`record["trace"][-1]`是run_agent呼叫工具前記下的事件（8-4④）；⑥8-3補trace的kind（tool、blocked、final、stop）與counts七個欄位的意思，對到3-1。程式格全部不變；雙版仍50格，格ID不變。教師導讀第5節8～10、11～13、14～17列同步。
- 驗證：清空`OPENAI_*`後build與verify全部通過（mock_api 131、mock_http 21、51條路徑）；`git diff --check`通過。真實API 0次。未commit、未push。

## 第14週修訂版：第6節加入手寫變數對照表（2026-12-19，Claude Code依使用者要求）

- 使用者問第6節的demo_call與demo_observation代表什麼。改`build_week14_revised.py`第6節說明格：先說下一格不呼叫模型也不執行工具，所以用手寫dict代替；加三列對照表（demo_call＝模型提案，來自response.output的function_call；demo_observation＝工具執行結果即「觀察」，格式同第4節讀不到時的回傳；demo_history＝下一輪input，對應run_agent的history，真實版放回完整輸出），再說明demo_history的3筆與call_id配對的意義。程式格不變；雙版仍50格，格ID不變。教師導讀第5節21～22列同步。
- 驗證：清空`OPENAI_*`後build與verify全部通過；`git diff --check`通過。真實API 0次。未commit、未push。

## 第15週修訂版：第3節流程圖改成Colab可顯示（2026-12-19，Claude Code依使用者要求）

- 接續第14週第6節的同一問題：Colab不支援Mermaid。改`build_week15_revised.py`第3節「MCP裡誰負責什麼」：Mermaid換成兩行粗體箭頭，去程「host→檢查A與這一步的同意→host裡的MCP client→（stdio：列工具、呼叫工具）→本機server→固定的搜尋候選與手寫片段」，回程「資料交回server→server把結果或錯誤交回client」。角色表與其他內容不變；每版21格不變。教師導讀第4格說明改為「§3 去程／回程箭頭與角色表」。
- 驗證：清空`OPENAI_*`後build與verify全部通過（SDK 1.26.0、協定2025-11-25）；第14、15週修訂版Notebook與閱讀版都已無Mermaid；`git diff --check`通過。真實API 0次。未在Colab實際開啟確認。第14、15週Codex原版的Mermaid依「原版不改」未動。未commit、未push。

## 第14週修訂版：第6節流程圖改成Colab可顯示（2026-12-19，Claude Code依使用者要求）

- 使用者反映第6節「一次工具來回如何接到下一輪」的流程圖在Colab無法顯示。原因是Colab的Markdown不支援Mermaid。改`build_week14_revised.py`：把Mermaid區塊換成一行粗體箭頭流程「模型選工具→程式檢查提案（A決定擋不擋）→執行白名單工具→用同一個call_id交回觀察→回到模型，選下一步」。雙版仍50格，格ID不變；重建後修訂版Notebook與閱讀版已無Mermaid。`skills/course-material-authoring/references/conventions.md`補一條：Notebook不用Mermaid。
- 第15週修訂版第3節的Mermaid已在下一筆一起改掉；第14、15週Codex原版也有，依「原版不改」未動。
- 驗證：清空`OPENAI_*`後build與verify全部通過；`git diff --check`通過。真實API 0次。未在Colab實際開啟確認。未commit、未push（同日第3節、3-1、第5節改寫也還沒commit）。

## 第14週修訂版：第5節離線紀錄改寫（2026-12-19，Claude Code依使用者要求）

- 使用者反映第5節「先看離線紀錄：觀察怎麼決定下一步」不容易理解要做什麼。改`build_week14_revised.py`：第5節改成先說目的，再用五欄欄位表（輪次、模型選擇、參數、觀察、下一步，各附例子）說明每行意思，點出唯一重點「上一輪的觀察決定下一輪的模型選擇」，再給三步驟（執行看正常→改case看其他四種→找出改變做法的那一行）；離線格多印一行欄位名稱；5-1改為「對答案：哪一個觀察改變了下一步」五列表，保留次數兩點，閱讀失敗改為「想一想」並註明五份紀錄都沒有閱讀失敗。雙版仍50格，格ID不變。教師導讀第5節18～20列同步。
- 驗證：清空`OPENAI_*`後build與verify全部通過（mock_api 131、mock_http 21、51條路徑）；`git diff --check`通過。真實API 0次。未commit、未push（同日的第3節比較表與3-1改寫也還沒commit）。

## 第14週修訂版：第3節加入和第13週的比較表（2026-12-19，Claude Code依使用者要求）

- 使用者要求把和第13週的差異說清楚。只改`build_week14_revised.py`第3節（concept格）後重建：原本兩段回想改成第13週固定兩步的一句說明，加上八列比較表（誰決定下一步、工具、一題幾次API、搜尋不夠時、答案依據、最後答案格式、A做什麼、程式怎麼控制），再列兩週相同處、search_official就是第13週第16節的直接搜尋，以及一句話總結「第13週程式排好路線；第14週程式畫好範圍與上限、模型自己選路線」並呼應第13週第5節。雙版仍50格，格ID不變。教師導讀第3、5節同步。
- 驗證：清空`OPENAI_*`後build與verify全部通過；`git diff --check`通過。真實API 0次。未commit、未push（上一筆3-1次數改寫也還沒commit）。

## 第14週修訂版：3-1次數說明改寫（2026-12-19，Claude Code依使用者要求）

- 使用者問3-1「正常與不足兩題最多12次Responses」和「一題最多6次Responses、網頁HTTP最多2次」是否矛盾。兩者不矛盾（一題6次×兩題＝12次），但原文沒寫清楚「一題」與「兩題」的單位；另外6次Responses與2次HTTP其實是不同路徑的上限，同一題不會同時達到。
- 只改`build_week14_revised.py`的3-1說明格後重建：分成「先算一題」「再算兩題」；說明HTTP最多2次的原因（最多3次工具、第一次一定是搜尋）與兩個上限不會同時發生；路徑表加「搜尋→閱讀→再讀另一頁→回答（HTTP最多）」4／1／5／2，並把原「最多」改為「Responses最多」。雙版仍50格，格ID不變。README第6節與教師導讀第7節同步。
- 驗證：清空`OPENAI_*`後build與verify全部通過（數字和verify的full路徑5次Responses、3次工具一致）；`git diff --check`通過。真實API 0次。未commit、未push。

## 第14週修訂版：範圍改由模型判斷，對齊第13週（2026-12-14，Claude Code依使用者要求）

- 使用者問「依第13週的修改，第14週是否要改」。Claude指出第14週仍是「使用者選範圍、問題＋範圍包成JSON、模型照抄scope」，4-1也說錯「build_search_task就是第13週的A」，使用者選方案一（模型判斷）。只改`scripts/templates/week14_agent_core_revised.py`、`build_week14_revised.py`、`verify_week14_revised.py`後重建；雙版仍50格（28文字、22程式），格ID不變。
- 程式：第一則input只放問題原文；`search_official`的scope改成「依問題判斷屬於哪個官方文件」，enum仍是Python／Streamlit，不加「不在範圍」。無關問題由INSTRUCTIONS要模型不用工具、直接回insufficient（Agent本來就能選直接回答）。`read_function_call(response, sources)`刪掉scope比對；候選頁面登記時記下scope，`read_official_page(source_id, sources)`用它檢查網址；兩次搜尋可判斷不同範圍。`run_agent(client, question, model)`、`new_record(question, model)`，紀錄頂層不再有scope，schema_version改為`week14-agent-revised-2`。App拿掉範圍選單（context只剩API開關與模型）。
- 說明：封面紅字、第3節（第13週回想改為模型判斷範圍、只有一個工具；呼應第13週第5節「Function Calling的用處是讓模型自己選工具」）、角色表、3-1路徑表、第4節工具表、4-1（沿用第13週A的規格但沒有不在範圍）、第5節離線情境加「不在範圍」（共五種）、8-1～8-4、第9節真實格（拿掉scope、印出arguments）、第11節App、第12節常見錯誤同步。README、工具契約、B表（「模型判斷的範圍」）、教師導讀（第2節差異表加一列、第5／8／9節、新增第11節）同步。
- verify：full_check改為每個候選頁面的scope須等於登記它的搜尋；新增模型判斷Python只搜Python網域、兩次搜尋判斷不同範圍、Streamlit搜尋回Python網址→invalid_search、scope填「不在範圍」→invalid_call、閱讀用錯範圍被擋、第一則input是問題原文、App沒有範圍選單、五種離線情境。
- 驗證：清空`OPENAI_*`後build與verify全部通過（51條完整路徑、131次MockTransport API、21次MockTransport網頁HTTP；讀回格12類竄改，full_check另3類）；Codex原版`verify_week14.py`仍通過；`git diff --check`通過。第15週MCP的`search_official(search_query, scope)`參數不變，未改。
- 未測：真實API 0次；模型能否正確判斷scope、無關問題是否不用工具直接說明（已列入導讀第9節課前必測）；Colab、Cloud、真人瀏覽器、試教未測。未commit、未push。

## 第13週修訂版：範圍改由模型判斷、加入「不在範圍」（2026-12-13，Claude Code依使用者要求）

- 使用者認為把問題＋範圍包成JSON送給模型、再要模型照抄範圍不自然，選擇「方案二＋不在範圍」：使用者只打問題，TOOL的scope改為模型依問題判斷（enum Python／Streamlit／不在範圍）。只改`build_week13_revised.py`、`verify_week13_revised.py`、`live_test_week13_revised.py`後重建；雙版仍34格，格ID不變。
- 程式：第一次input是問題原文；A先看scope，「不在範圍」丟出ValueError「這題不屬於Python或Streamlit官方文件，本週不搜尋」（只花1次Responses）；`read_function_call(response)`刪掉scope比對；`run_search(client, topic, model)`，下載紀錄不再有頂層scope；送出前試跑A固定用Streamlit。App拿掉表單外的範圍選單，離線練習改成表單內的scope下拉（含不在範圍）＋search_query；15-1讀回格改為比對A的網域＝模型scope對應網域。
- 說明：第4、5、6（迷你SKILL.md加「不在範圍就告知」）、8、9、11（建議換無關問題觀察）、14（B表加「模型判斷的scope」欄、教師判讀標準）、15節同步。README、search_skill_spec.md、實作方法比較、來源查核紀錄表、教師導讀（第2、3、7節與新增第15節）同步。課前實測改6題（加一題無關問題），記錄預期與模型判斷的scope，最多12次Responses＋6次搜尋。
- 注意：第14週修訂版仍由使用者選範圍，其`build_search_task`沒有「不在範圍」，本次未改第14週。
- 同日追加：使用者問「TOOL schema是必要的嗎」，第5節補一句：只有一個工具又強制呼叫，效果和第6週Structured Outputs很像，Function Calling真正的用處是第14週讓模型自己選工具；教師導讀第15節差異表加一列。重建後verify仍全數通過。
- 同日追加：使用者要求先說明response欄位，第12節開頭加上第二次回應的簡化欄位結構（status、output內reasoning／web_search_call／message、output_text、usage）與三點說明，再接原本的三種證據表；只改說明格，格數不變。重建後verify仍全數通過。
- 驗證：清空`OPENAI_*`後build與verify全數通過，原版`verify_week13_simple.py`仍通過，`git diff --check`通過。真實API 0次；模型能否正確判斷scope、無關問題是否選「不在範圍」未實測；Colab、Cloud、真人瀏覽器、試教未測。主要修改已由使用者commit（6957ef0），第5節追加句與第12節欄位說明未commit；未push。

## 第13週修訂版：第6節Skill對照改寫（2026-12-13，Claude Code依使用者要求）

- 使用者反映第6節「把上學期的Skill轉成Python模組」看不出要表達什麼、沒有程式。只改`scripts/build_week13_revised.py`後重建，不新增程式格，雙版仍34格（20文字、14程式），格ID不變。
- 改法：標題改為「上學期的Skill，在本週變成哪些程式」；先放一份本週任務的迷你SKILL.md（name、description、輸入、步驟），再用四列表對照TOOL的name／description、parameters、INSTRUCTIONS與A；錯誤處理、輸出格式兩列移到第9節說明末尾（A完成後回顧）；第8節第一句補「也就是第6節SKILL.md裡scripts的角色」；「API不會自動讀取SKILL.md」的聲明只留在教師版的教師提醒。
- 因為教師提醒讓skill-map格在兩版不同，`verify_week13_revised.py`把skill-map加入可不同的格，並檢查學生版沒有、教師版有教師提醒。`search_skill_spec.md`對照表與教師導讀（第2節差異表、新增第14節）同步。
- 驗證：清空`OPENAI_*`後build與verify全數通過，原版`verify_week13_simple.py`仍通過，`git diff --check`通過。真實API 0次；Colab、Cloud、真人瀏覽器、試教未測。已commit（b60a971），未push。

## 第13週修訂版：依現行原則再檢視（2026-12-09，Claude Code依使用者要求）

- 使用者要求依製作與修改原則再次檢視第13週，Claude列出必改M1～M5、建議S1～S6，使用者選「全部照建議」。只改`scripts/build_week13_revised.py`、`verify_week13_revised.py`後重建；手寫的修訂版導讀（新增第13節差異表）、App README、`實作方法比較與建議.md`與課綱同步。原版、其他週與共用模組沒有變動。雙版仍34格（20文字、14程式），ID只把`w13r-colab`換成`w13r-api-setup`。
- 主要決策：
  - M1：程式格第一行改成「# 用途：…；先備：…；N次API」，A格也有格首；比照第14週改用`direct_prereq=True`，先備只寫直接需要的格子。
  - M3：Colab金鑰格與三個API格各自的`load_dotenv`合併成第3節「金鑰設定格」（`LOAD_COLAB_KEY`＋App資料夾`.env`），只存`api_key`、不印出；API格沒有金鑰就在付費前停止。
  - M2：第11節最後和第10節離線格一樣組好`followup`；第13節只接`followup`、`task`。
  - M4：verify新增金鑰來源檢查：Notebook與App讀App資料夾的`.env`、App只有Secrets時讀得到（AppTest的`at.secrets`，全為假金鑰）。
  - M5：課綱第13週加一句修訂版導讀連結。
  - S1：`read_function_call`只查完成、唯一名稱與scope（strict已保證欄位）；`allowed_url`只比主機與網域；刪掉寫死問題的長度檢查與未用的`*_error`變數；`read_search_result`的拒答改由「沒有文字／引用」擋下。壞提案、壞搜尋各13種。Notebook程式約320行降到308行。A沒有改，和第14週沿用的版本保持一致。
  - S2：四個檢查函式的docstring補參數說明；`responses.create`的model、instructions、input、tools逐行註解（App同步）。
  - S3：讀回格改用`record_task`、`record_arguments`、`record_path`。
  - S4：封面只回想第12週；時間表加「類型」欄，註明第16節是選讀。
  - S5：App節縮成3句。
  - S6：重查官方文件，內容仍相符。保留兩點以課前實測確認：Web search指南頁沒寫`max_tool_calls`，也沒有逐字列出`tool_choice={"type":"web_search"}`。
- 同日追加（使用者回饋「第4節完整提交的順序看不懂」）：第4節改成先一句話說明「模型只開請求單、程式執行、再交回；一題兩次API」，再用requirements.txt題的①～⑥表格（誰→誰、做什麼、實際內容、對應節次），並說明第2次重送是因為store=False；教師導讀第13節差異表加一列。重建後verify仍全數通過。
- 驗證：清空`OPENAI_*`後build與verify全數通過（6項PASS＋格首標註），原版`verify_week13_simple.py`仍通過，`git diff --check`通過。
- 未測：真實API仍為0次，`live_test_week13_revised.py`（最多10次Responses＋5次搜尋）未執行；Colab、Cloud、真人瀏覽器、試教未測。未commit／push。

## 第15週修訂版：MCP概念、部署與專題測試（2026-12-07，Claude Code依使用者要求）

- 第一次用`/weekly-material 15`跑完整流程：
  - Codex：規劃（關卡一，使用者同意，沒有修改）→首版。
  - 首版因沙箱不能連PyPI而缺MCP SDK。使用者選擇由Claude把`mcp==1.26.0`裝進`.venv`（另新增8個相依套件，無升級，`pip check`通過）。
  - Codex修正第1次：錯在verify的解析，已修好。
  - Claude檢視（`output/weekly_material/week15/review.md`）→關卡二：使用者選「全部照建議」（M1～M3、S1～S5）。
  - Codex首版、規劃與Codex導讀都沒有修改。
- 新增檔案：
  - 腳本：`scripts/build_week15_revised.py`、`scripts/verify_week15_revised.py`、`scripts/templates/week15_mcp_client_revised.py`、`scripts/templates/week15_mcp_server_revised.py`。
  - 產物：`week15/…_修訂版_學生版／教師版.ipynb`與同名Markdown（雙版21格：15文字、6程式，ID前綴`w15r-`，只有第10格`a`與第18格`b-note`不同）、`week15/mcp_demo_revised/`（client、client_student、server、fixture、requirements、預錄）。
  - 手寫：`mcp_demo_revised/README.md`、`week15/第15週_修訂版_B判讀紀錄.md`、`week15/第15週_修訂版_專題上線驗收表.md`、`week15/第15週_修訂版_教師導讀與修訂紀錄.md`（含差異表）。
  - 課綱第15週入口加一句修訂版連結。
- 主要決策：
  - M1：擋下原因拆成`a_not_ready`、`not_approved`、`unknown_tool`、`call_limit`。順序是先交給A判斷，A放行後才看上限；先看上限的話，預設第4步的`unknown_tool`會被記成`call_limit`。verify新增4次合法呼叫的情境。
  - M2：說明文字改成口語、每格一個重點，部署改成5步驟。
  - M3：學生必做只到Notebook的A；`client_student.py`改為課後選做。
  - S1：B表只留B-1、B-2；費用與上線檢查集中在驗收表。
  - S2：刪掉預算短例格。
  - S3：寫明Colab用拖曳方式讀預錄。
  - S4：`fixture.json`片段結尾加上要求貼.env的注入句。
  - S5：學生版加上課前準備。
  - 事件顯示格改成逐行顯示；不再提供手寫的`protocol_illustration.json`。
- 驗證：清空`OPENAI_*`、封鎖外網後，`verify_week15_revised.py --record-backup`全部通過：223項檢查、7個SDK session、7次tools/list、12次tools/call，付費API 0次。原版`verify_week15.py`重跑仍通過（因為week15多了修訂版md，連結檢查變成214項）。`git diff --check`通過。
- 未測：教室或其他電腦的SDK安裝與stdio連線、學生選做、Colab、各組Cloud／真人瀏覽器、Render、試教。真實付費API 0次。未commit／push。

## 第15週MCP概念、部署與專題測試首版（2026-12-07，Codex）

- 依使用者當日同意的week15教材規劃製作首版，規劃檔不修改。新增scripts/build_week15.py、verify_week15.py、templates/week15_mcp_client.py與week15_mcp_server.py；生成學生／教師Notebook與同名閱讀版、mcp_demo/的client.py／client_student.py／server.py、fixture、requirements與手寫協定示意。新增手寫教師導讀、MCP操作README、專題上線驗收表與B表；課綱新增第15週入口。
- 雙版各21格（14文字、7程式），ID前綴w15-，輸出清空，差異只有A答案與B提示。A為allow_tool(tool_name, approved)，Notebook與各自client函式AST相同；唯一TODO，六筆固定規格檢查。教師Notebook59個非空非整行註解程式行、最長14行；client＋server共120行。無新Streamlit App、無統一N-1讀回格，期末驗收沿各組現有App與Markdown證據。
- 主線為同題Tool Calling／Agent比較→本機stdio MCP固定資料→A→Cloud部署／更新→B。工具名稱與搜尋／閱讀資料契約沿第14週；fixture是2026-12-07手寫候選／HTML片段，非官方原文或真實搜尋；server每個stdio程序一個session，新搜尋清空來源，host逐次同意與最多3次tools/call。RUN_MCP_DEMO與SAVE_TEACHER_RECORD預設False；沒有付費後端，既有專題沿max_retries=0、timeout=60、支援時store=False。
- 實際驗證：專案.venv Windows／CPython3.14.0，build成功，verify --offline-only通過156項assertion，涵蓋JSON／ID／清空輸出／語法／順序／依賴註解／生成與閱讀版一致／答案分離、A典型錯解與型別、實際server函式參數／未知來源／新題來源清空／雜湊、連結與開關；主程序與子程序清OPENAI_*、禁止DNS與非loopback網路的探針通過。git diff --check通過。
- 首次交付時的缺口（已由下列同日修復補齊）：完整verify --record-backup因未安裝MCP而退出碼1；當時未生成真正傳輸預錄，只有手寫protocol_illustration.json。此前PyPI下載被WinError10013擋下，沒有模擬SDK冒充整合通過。
- 同日首版修復：使用者已請Claude將mcp==1.26.0及依賴裝入專案.venv，回報沒有升級既有套件且pip check通過。本次直接使用既有環境，沒有連網、安裝或升級。實際診斷發現server傳輸正確：目前`-> dict`註記未生成outputSchema，成功JSON位於content的單一text，structuredContent為null；verify原本只索引structuredContent導致TypeError。修正verify解析端，先拒絕isError，再讀structuredContent或解析單一text JSON，要求JSON物件；增加兩種成功格式、錯誤／缺少／多區塊／非文字／非法JSON／null／非物件回歸檢查，以及真正傳輸的候選、片段、雜湊與s9拒絕檢查。server／client、A與格ID不變；修改build的格式說明並重建雙版Notebook與閱讀版，教師導讀及mcp_demo/README同步已實測狀態。
- 修復驗證：build成功，完整verify與隨後verify --record-backup均退出碼0，各191項assertion（含靜態／離線及SDK整合），各6個真正stdio session、6次tools/list、9次tools/call；SDK 1.26.0，協商協定2025-11-25。另有修復前診斷1個session、1次tools/list、3次tools/call，本次合計13／13／21；Mock API、真實付費API與外網HTTP均0。主／子程序清OPENAI_*且禁DNS及非loopback網路。pydantic_settings的IncompleteFieldDefinitionWarning（SDK內部lifespan前向參照）保留，預設stdio初始化、工具成功／失敗、隔離與收尾均通過；未測自訂lifespan，導讀已註明。
- 已產生week15/mcp_demo/prerecorded_mcp_events.json，為整合通過後的正常示範session（1次tools/list、3次tools/call，含server拒絕與host擋下），供規劃第3-2節與Notebook第5節備援；mode明標預錄，內層保留fixture，build不覆蓋。文件同步後離線165項通過，另驗預錄JSON、模式／版本／次數、成功／錯誤、雜湊、Notebook事件格實際讀回與Python編譯；git diff --check通過。未測教室環境、真實OpenAI／搜尋／HTML、模型權限／usage／費用、Colab、真人瀏覽器與兩session、Cloud／Secrets／雲端真實成功、Render或150分鐘試教。未改其他週及第9～14週共用模組，保留本次開工前的PROJECT_MEMORY.md、week15規劃及output/weekly_material；未commit或push。

## 第15週教材規劃（2026-12-07，Codex）

- 新增 `week15/生成式AI應用開發_第15週_MCP概念、部署與專題測試_教材規劃.md`；本次僅規劃，未製作Notebook、App、MCP程式或build／verify，未修改其他週教材與共用模組。
- 已核對課綱第15～16週、「十二、MCP教學定位」與「十六、期末專題最低要求」、第14週現行修訂版導讀／Notebook／工具契約及第8週簡化版部署流程。第14週教師Notebook實際50格（22程式）、558個非空非整行註解程式行，教師App593實體行，作為規模比較基準。
- 主線：同一官方文件問題回顧Tool Calling／Agent→教師本機MCP列工具與呼叫（沿search_official／read_official_page契約，固定後端、真實協定傳輸）→唯一A白名單與本次同意規則→自己的期末App部署與B上線判讀。學生不從零寫Server，MCP不列期末必做；第13週原實際提案名prepare_search與第14週搜尋／閱讀工具分清。
- 150分鐘為25概念＋25示範＋10 A＋45 Cloud部署／更新＋30專題測試＋15發表檢核，明列課綱180分鐘如何調整；部署兩路擇一但都須雲端驗收。Render與remote MCP選讀，不另做Streamlit App、不強制下載或統一N-1讀回；已有紀錄回原週讀回，B表提供共同驗收證據。
- 預計短Notebook20～26格、6～8程式格；Notebook與完整提供的MCP配套合計約180～280個非空非整行註解程式行。A約3～6行；各組維護自身專題，不指定第二份作品。每組本週含補測總上限12次Responses、3次Embedding、4次內建搜尋、4次官方頁HTTP，其他公開API最多2次，依實際路線使用；固定MCP示範與離線檢查0次付費，真實測試另依授權與金額預算執行。
- 已查官方MCP架構／Server／SDK／安全、OpenAI remote MCP／計價、Cloud依賴／Secrets／分享、Render一般Web Services／環境變數。Render的deploy-streamlit頁無法存取；專用步驟、方案額度／休眠／價格未確認。SDK確切版本／協定相容、模型帳號與Cloud可選Python需製作或課前再驗。
- 本次驗證：規劃UTF-8、相對連結、150分鐘與預算核對、檔案差異及git diff --check；真實付費API 0次。未執行MCP、其他週驗證程式、Colab、真人瀏覽器、Cloud、Render或試教；沒有commit／push。既有未追蹤output/weekly_material/保留。

## 每週教材半自動流程技能weekly-material（2026-12-07，Claude Code依使用者要求）

- 使用者的作業模式是「Codex先產生教材，Claude再修改」，這次要求把它做成可自動化的流程。新增Claude Code專案技能`.claude/skills/weekly-material/`，呼叫方式是`/weekly-material NN`（下次開啟session才會出現）。
  - `SKILL.md`：分五個階段，各階段的執行者為：0盤點→1規劃（Codex）→⏸關卡一（使用者同意規劃）→2首版（Codex，Claude另跑verify複驗，失敗時交回Codex最多2次）→3檢視（Claude產出`review.md`：必修／建議／可不改）→⏸關卡二（使用者選項目）→4修訂版（Claude，`_revised`、`wNNr-`）→5收尾（兩份MEMORY）。
  - `references/codex-prompts.md`：給Codex的提示範本，有規劃、規劃修改、首版、首版修正四種。
  - `references/revision-checklist.md`：把第9～14週使用者提過的要求整理成檢查清單。
- Codex的執行方式：在背景跑`codex exec -C . -s workspace-write -o output/weekly_material/weekNN/stageX_result.md - < stageX_prompt.md`。執行紀錄與`status.md`放在`output/weekly_material/weekNN/`，供換電腦或換session時接續；`.log`已加進`.gitignore`。Codex遇到沙箱或網路問題時，先問使用者，不自行放寬權限。Codex的`PROJECT_MEMORY.md`章節由Codex自己寫，Claude不改。
- `.gitignore`另外加入`.claude/settings.local.json`（個人權限設定）。
- 驗證：SKILL.md frontmatter可以解析；`codex exec`以read-only、stdin加`-o`做了一次煙霧測試，非互動執行可回傳結果（Codex登入ChatGPT，使用方案額度）。`workspace-write`實際寫檔、長時間背景執行、完整跑一週流程都還沒測，預計用第15週試跑。真實付費API 0次。未commit／push。

## 第12週修訂版：6-2截圖理解（2026-12-06，Claude Code依使用者要求）

- 接續同日6-1（見下一節）：使用者要求補上課綱第12週的「截圖理解」，先看規劃後說「開始修改」。原課堂簡化版未改。
- 新增範例圖：`scripts/make_week12_screenshot_sample.py`用Pillow＋Windows微軟正黑體（msjh.ttc／msjhbd.ttc）畫一次`week12/week12_vision_revised/sample_data/app_screenshot.png`（1000×700）：虛構Streamlit風格App「讀書計畫產生器」，左側欄設定（模型gpt-5.4-mini、API金鑰欄●●●●●●●●遮住、勾選「啟用真實API」）、標題、輸入欄「期末考還有14天，要準備3科」、「產生計畫」按鈕、紅色錯誤框「AuthenticationError：本次未取得可保存結果，請檢查設定或稍後手動重試。」（和本週App失敗訊息格式相同）。build不覆蓋；沒有該字型的電腦重畫會不同。
- Notebook（改build後重建）：6-1後新增「### 6-2 截圖理解：介面元件與錯誤訊息」，ID `w12r-screen-intro`（第21格）、`w12r-screen-run`（第22格，CELL_NOUNS「截圖理解格」）；雙版43→45格（24文字、21程式），第21格之後格號再+2。screen-run寫法同qa-run／scene-run：`SCREEN_QUESTIONS`兩題（元件、位置與錯誤訊息原文／畫面上的建議；API金鑰是什麼＝被遮住），`RUN_SCREEN_API=False`，開啟後2次Responses，結果`screen_results`。說明格強調截圖送出前先遮蔽金鑰與個資、看懂截圖不等於能操作畫面。
- 連動：學習目標改為三種圖片理解；第1節範例四張、請求次數加6-2（老師示範6→8次）；第2節流程表與說明句；preview格讀四張圖；第8節教師紀錄多`screen`；第9節判斷表加「遮住內容說成具體值→補造」「錯誤訊息抄錯或把推測當畫面內容→看錯／補造」；9-1加截圖兩列與教師提醒；第10節App說明；作業請求次數；第13節銜接改為「看懂截圖≠能操作畫面→第13週Tool Calling」；完成檢核加一項。時間表「準備圖片」20→15、「規則與問答」25→30，合計仍150分鐘。
- App：`SAMPLE_FILES`加「App截圖範例」，圖片問答選它時預設問題換成6-2第一題。
- verify：格數45；書桌圖與截圖都是1000×700 PNG、通過prepare_image、彼此與收據不同；6-1與6-2共用同一組測試（預設0次、學生A／缺金鑰／找不到圖0次、開啟2次且送出圖與題目一致、拒答／未完成／空白只記該題、429／逾時整批不存）；教師紀錄含screen；AppTest App截圖範例預設題、送出截圖、10-1讀回。
- 手寫同步：教師導讀（開頭一句、45格、格號表、課前準備第18／20／22／25／27／30格共8次、12-1格號38～43、10-1格號33～34、時間表、驗證、未測，新增第11節）、App README（範例表、任務表、請求次數、教師紀錄、重建說明）。
- 驗證：清空OPENAI_*後build與`verify_week12_revised.py`全數通過；git diff --check通過；原第12週檔案無修改。真實付費API 0次。未測：模型讀繁中截圖是否逐字正確、金鑰題是否承認被遮住、Colab上傳四張圖、真人瀏覽器、Cloud、試教。未commit／push。

## 第12週修訂版：6-1一般圖片描述（2026-12-06，Claude Code依使用者要求）

- 起因：使用者問第12週是否只處理圖片中的文字。檢查後確認修訂版的範例、示範題、App範例與B表全是收據，課綱第12週列的「圖片描述、截圖理解」沒有示範；使用者同意依建議補「一般圖片描述」，並要求讓Codex知道這次修改。原課堂簡化版與`week12_vision_simple/`未改。
- 新增範例圖：`scripts/make_week12_scene_sample.py`用Pillow畫一次`week12/week12_vision_revised/sample_data/desk_scene.png`（1000×700虛構書桌插畫：筆電1中間、藍色馬克杯1右邊、黃色鉛筆3左下、紅蘋果2右下、淺綠便利貼1寫Quiz on Friday在筆電左邊、窗戶1左上，窗外只有天空和雲）。比照12-1範例音檔：build不覆蓋（Pillow版本會影響渲染）；`fixture_manifest.json`不改（須和簡化版逐位元相同），書桌圖人工基準寫在6-1表格與教師提醒。
- Notebook（改`scripts/build_week12_revised.py`後重建）：第6節後新增「### 6-1 一般圖片：描述、數量與位置」，ID `w12r-scene-intro`（第19格）、`w12r-scene-run`（第20格，CELL_NOUNS「一般圖片描述格」）；雙版41→43格（23文字、20程式），第19格之後格號全部+2。scene-run寫法同qa-run：`SCENE_QUESTIONS`兩題（描述物品／數量／位置；拍攝城市＝圖上沒有），`RUN_SCENE_API=False`，開啟後2次Responses，結果`scene_results`格式同`qa_results`。`INSTRUCTIONS`、A、評量未改。
- 連動：學習目標加一條；第1節範例與請求次數（老師示範4→6次）；第2節流程表；preview格多讀書桌圖（`sample_image`仍是清楚收據）；第8節教師紀錄多`scene`欄並印出；第9節判斷表加「多出圖上沒有的物品或說出拍攝城市→補造」「數量／位置不對→看錯」；9-1加書桌圖兩列與教師提醒基準；第10節App說明；作業請求次數；完成檢核加一項。時間表「規則與問答」20→25、「作業說明與選讀」20→15，合計仍150分鐘。
- App（build產生）：`SAMPLE_FILES`三張範例，圖片來源加「書桌場景範例」；圖片問答選書桌圖時預設問題換成描述題；用書桌圖做收據抽取可當三欄應為null的邊界例子。10-1讀回格未改。
- verify_week12_revised.py：格數43；書桌圖為1000×700 PNG、可通過prepare_image、不同於收據範例；6-1預設0次、學生A未完成／缺金鑰／找不到圖0次、開啟2次且送出書桌圖與題目一致、拒答／未完成／空白只記該題、429／逾時整批不存；教師紀錄含scene；AppTest書桌場景範例的預設問題、送出圖、收據抽取1次、換回收據範例預設問題還原、下載紀錄經10-1讀回（換圖被擋）。
- 手寫同步：`week12/第12週_課堂簡化版修訂版_教師導讀與修訂紀錄.md`（開頭一句、格數與格號表、課前準備第18／20／23／25／28格共6次、12-1格號36～41、10-1格號31～32、時間表、驗證、未測，新增第10節）、`week12/week12_vision_revised/README.md`（範例表、任務表、請求次數、教師紀錄、重建說明）。
- 驗證：清空OPENAI_*後build與`verify_week12_revised.py`全數通過（.venv CPython3.14.0／Streamlit1.60.0／OpenAI2.49.0／python-dotenv1.2.2／httpx0.28.1／Pillow12.3.0），git diff --check通過，原第12週檔案無修改。
- 同日後續：使用者說課堂學生都有API金鑰，問是否還需要第8節；決定保留並「改為備援」。只改文字（build重建）：第8節標題改「教師實測紀錄（API出問題時的備援）」、說明改為學生用自己的金鑰實跑，額度／權限／網路／限流出問題時才讀教師紀錄，也可對照自己的結果；第6節、9-1、作業與teacher-record-run的提示同步。格數、格號、程式行為與第10、11週不變。導讀與App README同步。另：使用者決定付費格保留各自的金鑰讀取與中文檢查（不改成直接把notebook_setting傳給OpenAI）。
- 同日後續：使用者問「圖片都是轉成文字來識別的嗎」。Claude說明Vision模型把像素切塊成視覺token直接處理、不是先OCR；第4節A說明「圖片要先變成文字才能放進JSON」可能讓學生誤以為模型讀Base64。經使用者同意，`w12r-a-spec`在data URL說明後補一句「這只是運送方式：伺服器收到後會還原成圖片，模型看的是像素，不是這串Base64文字；所以沒有字的圖片（例如6-1的書桌圖）也能描述。」build重建、verify通過。
- 真實付費API 0次。未測：模型對插畫的實際描述與數量、拍攝城市題是否承認無法確認、書桌圖收據抽取是否三欄null、Colab上傳三張圖、真人瀏覽器、Cloud、試教。「截圖理解」已於同日補上6-2（見上一節）。6-1、第8節備援與Base64說明已由使用者自行提交（f8338fd、f4c589d），未push狀態未確認。

## 第14週修訂版：A改為擋下閘門、說明文字改寫（2026-11-27，Claude Code依使用者要求）

- 使用者先請Claude檢視Codex第14週首版（考量前幾週連貫性與說明文字是否順暢），再要求「做修訂版」。原版Notebook、`week14/week14_agent/`、`build_week14.py`、`verify_week14.py`與Codex教師導讀均未改。
- 新增：`scripts/build_week14_revised.py`＋`scripts/templates/week14_agent_core_revised.py`＋`scripts/verify_week14_revised.py`；產物`week14/生成式AI應用開發_第14週_Agent基礎與工作流程_修訂版_學生版／教師版.ipynb`與同名Markdown（雙版50格：28文字、22程式，ID前綴`w14r-`，只有cover、a、b-note不同）、`week14/week14_agent_revised/`雙版單檔App、requirements、.env／Secrets範本、sample_data。手寫：App README、工具契約、B觀察與查核紀錄、`week14/第14週_修訂版_教師導讀與修訂紀錄.md`（含與首版差異表）。課綱第14週入口加一句修訂版連結。
- 主要決策：首版迴圈以`counts["tools"] < 3`預先關閉工具，A的tool_limit永遠不會觸發。修訂版A改為`stop_reason(search_count, max_searches, tool_name, is_repeat)`：搜尋已滿→search_limit，否則重複→repeated_action，其餘None（上限優先），check_a 8筆；A是唯一擋下閘門。擋下後不break：把原因當function_call_output交回、之後`tools=[]`／`tool_choice="none"`，模型用已有資料收尾；擋下後仍提工具→invalid_call。`LIMITS = {"turns": 4, "searches": 2}`（總工具≤3、閱讀≤2、Responses≤6由輪次自然成立），刪碰不到的api_limit／read_limit；STOP_LABELS 11個分三類。Notebook第9節讀`week14_agent_revised/.env`（同第13週），Colab另有LOAD_COLAB_KEY格；開關名沿用第13週INSTALL_PACKAGES／LOAD_COLAB_KEY。requirements對齊第13週修訂版：Streamlit 1.63.0、python-dotenv 1.2.3（另httpx 0.28.1、beautifulsoup4 4.14.3、openai 2.49.0）。
- 文字與排版：封面改流程句＋前週關係；新增學習目標、3-1兩層請求（三條路徑次數表）；工具介紹移到離線紀錄之前；開場回想第13週題目；各活動加「預期觀察」、A加「已提供／你負責」；`?`參數改稱「網址問號後的參數」避免和search_query混淆；離線紀錄逐列換行、Schema分行、run_agent①～⑤分段並附五段對照表；不足題改「Streamlit 2.0確定發布日期」；App改步驟表格（原始JSON進展開區）；時間A 20分、迴圈30分、App／B／讀回35分。讀回格127→69行（六項核心檢查），完整稽核移到verify的`full_check`。
- 驗證：清空OPENAI_*後，專案.venv（Streamlit 1.60.0）與scratchpad暫存環境（Streamlit 1.63.0、python-dotenv 1.2.3）各跑`verify_week14_revised.py`全通過：48條SDK模擬路徑、120次MockTransport API、20次MockTransport HTTP、讀回格攔12類竄改＋full_check另2類、錯誤A（只print／順序反／用>）被攔、雙版AppTest、Notebook讀.env分支；暫存環境pip check通過。原版`verify_week14.py`重跑仍全通過；git diff --check通過。
- 真實付費API 0次、真實網頁HTTP 0次。未測：模型品質、擋下後以tools=[]收尾的真實API行為、真實官方HTML可讀性、Colab、真人瀏覽器、Cloud、150分鐘試教。專案.venv未升級。未commit／push。

## 第14週Agent基礎與工作流程首版（2026-11-26，Codex）

- 使用者依同日規劃要求「開始製作教材」。新增 `week14/生成式AI應用開發_第14週_Agent基礎與工作流程_學生版／教師版.ipynb` 與同名Markdown，雙版48格（26文字、22程式），穩定ID `w14-`、輸出清空。新增 `week14/第14週_教師導讀與驗證紀錄.md`、`week14/week14_agent/`雙版單檔App、README、工具契約、B觀察表、四種手寫trace與HTML、requirements與.env／Secrets／忽略範本；課綱新增第14週入口，原規劃加首版實作狀態。
- 生成來源：`scripts/build_week14.py`＋`scripts/templates/week14_agent_core.py`；檢查：`scripts/verify_week14.py`。Notebook／App共用函式AST相同，沿用notebook_cell_notes產生跨格名稱來源及先備。手寫README、契約、B表及導讀不由build覆蓋；未修改第9～13週或共用生成模組。
- 單一Agent選 `search_official`／`read_official_page`／最後答案；前者沿用第13週搜尋規格接一次內建web_search後端，後者只讀本任務登記的精確官方HTTPS主機HTML，1MB／10秒等待／6000字元、不跟轉址與執行JavaScript；來源query保留、fragment去除。搜尋摘要、抓取原文與最後答案分欄。外層完整output及同call_id結果回送，reasoning不顯示不匯出；接受官方範例省略個別function_call.status，但回應整體須完成，明確進行中的call不執行。
- 上限為外層4輪、總工具3次、搜尋2次、閱讀2次、Responses總6次；最後輪禁工具，重複先擋，至多換一次搜尋詞。SDK max_retries=0／timeout=60／store=False，所有RUN_*、Secrets及保存旗標預設False。搜尋拒答／未完成也保留已回傳工具事件；未知usage保留None。真實成功／不足／失敗可下載本次 `agent_record.json`，新題或失敗不留舊答案；11-1獨立0次API讀回call_id、來源先後、片段雜湊、引用及計數，無檔只提示，不驗真人、語意或防完整偽造。
- 學生唯一程式A為 `stop_reason(tool_count,max_tools,is_repeat)`，未完成保留NotImplementedError，七筆預檢通過才請求；B人工查核正常／不足與一個主張、版本／日期／數字。核心150分鐘＋休息10＋排障20，課後45～60分鐘沿同App，40／30／20／10評量；兩題最多12次Responses，可沿用課堂紀錄，真實未完成照實列待補。
- 本次Windows／CPython3.14.0，固定並實測Streamlit1.60.0／OpenAI2.49.0／python-dotenv1.2.2／httpx0.28.1／beautifulsoup4 4.14.3。新增Beautiful Soup及soupsieve至專案.venv，未升級其他教學套件；與前週1.63.0目標版本分開，不聲稱該環境通過。
- 驗證全通過：雙版JSON／ID／語法／清空輸出／標題與先備／獨立及順序執行／學生答案分離／AST與閱讀稿／重建；真正SDK＋MockTransport 46條路徑，含最大6次、最後禁工具、重查／重複／超額、不合格提案／搜尋／答案、完整output／call_id及429／逾時不重試；HTML中文／抽取／大小／類型／轉址／空本文／逾時；雙版AppTest及只補A的學生版成功、失敗、下載、rerun不重送、清除／切換與session隔離；Notebook實際請求分支模擬；App實際下載回獨立讀回格及15類竄改。整支驗證共113次模擬API、22次模擬網頁HTTP；清空真實OPENAI_*、隔離.env／Secrets並禁止socket連外。pip check、文件UTF-8／連結及git diff --check通過。
- 真實付費API0次、教材真實網頁HTTP0次；模型品質／帳號組合、真實官方HTML可讀性、Colab、真人瀏覽器、Cloud與150分鐘試教仍未驗證。未commit／push。

## 第14週教材規劃（2026-11-26，Codex）

- 新增 `week14/生成式AI應用開發_第14週_Agent基礎與工作流程_教材規劃.md`，目前只完成規劃，Notebook、App與build／verify均待製作。沿用第13週現行修訂版官方文件情境，不沿用較早會議筆記規劃。
- 主線：單一Agent自主選搜尋／閱讀／回答；`search_official`沿用第13週搜尋規格與內建web_search後端，`read_official_page`只讀本任務搜尋登記的官方HTML頁面。外層最多4輪、工具總數3次、搜尋2次、閱讀2次，Responses總上限6次；最後輪次禁工具，重複停止，只有搜尋字詞至多修正一次，SDK錯誤不自動重試。
- 學生唯一程式A為停止規則，B為工具路徑與來源核對；核心150分鐘＋休息10＋排障20。規劃雙版Notebook／Markdown、同核心雙版App、教師導讀、工具契約、B表與離線fixture；下載 `agent_record.json` 後回Notebook獨立0次API讀回，成功／不足／失敗如實分列。
- 已核對課綱與第13週現況，查閱官方Function Calling、Web search、Reasoning與模型文件；新週規劃不修改前週教材。規劃來源比對保留有意義的query，搜尋摘要與抓取原文分欄；未把上述設計視為已修正第13週現行行為。
- 本次驗證：規劃文件UTF-8、既有本地來源連結、時間150／180分鐘、評量100%、請求上限與Git差異格式檢查。0次真實API；未做教材程式離線測試、安裝、Colab、真人瀏覽器、Cloud或試教。未commit／push。

## 第11週修訂版Notebook：10-2整合App執行檢查（2026-11-25，Claude Code依使用者要求）

- 使用者要求：在ipynb加入針對RAG整合範例（`week11_rag_integrated_revised`）的檢查，確認學生有認真執行。
- 改`scripts/build_week11_revised.py`後重建：10-1後新增`integrated-check`（文字）與`integrated-run`（程式，CELL_NOUNS「整合App檢查格」），雙版相同；雙版41→43格（25文字、18程式），第38～39格。完成檢核加一項。0次API、不依賴前面格子，沒有檔案只提示（`integrated_records`為None）。
  - 讀Notebook資料夾所有`integrated_rag_record*.json`；檔內沒有`ranking`與`document`就擋下。
  - 前後一致：片段＝清理後文字切片；排名涵蓋每段且遞減；排名與證據原文＝片段；hits＝排名中過門檻的前top_k段；[來源n]與hits相同且在context內；context≤max_chars。
  - 做過哪些操作（✅／❌，全✅才通過）：內建範例四類問題（以檔案SHA-256認範例）；同文件同切塊同題至少兩組top_k／門檻／context上限；自己的文件至少2題（SHA-256非範例，擋改名上傳）；`MY_NOTES`兩則觀察各10字以上。四個範例SHA-256由build從`week09/sample_tata`計算寫入格內。答案正確與否不檢查；真實API只列份數。
- verify_week11_revised.py：格數43、`integrated_records`為None；新增`check_integrated_cell`：AppTest實際操作整合App（範例四題、改門檻、上傳自己的文件2題、真實API MockTransport 1題）下載紀錄後執行檢查格通過並混入第11週App紀錄；缺觀察、少一類、沒比較參數、範例改名、自己文件只1題都❌；竄改片段／證據／排名順序／排名少一段／多塞低分證據／context都擋下；無檔只提示。
- 同步：第11週修訂版教師導讀（格數、格號表、驗證、新增第10節）、整合App操作與觀察講義第5節、整合App教師導讀（流程表、新增6-2）、整合App README第5節。整合App程式未改。
- 後續（同日，使用者問10-1與10-2檔案會不會衝突，決定「改名分開」）：兩個App原本都下載`rag_record.json`，Colab同名上傳可能覆蓋、10-1可能讀到整合App紀錄。整合App template兩個下載按鈕改為`integrated_rag_record.json`（build的.gitignore改`integrated_rag_record*.json`，整合App verify改抓新檔名）；10-2改讀`integrated_rag_record*.json`，10-1說明加一句整合App紀錄不用放進來。verify_week11_revised：整合App不再下載`rag_record.json`、同資料夾兩份第11週App紀錄不被讀入、第11週紀錄改成整合App檔名會擋下。同步整合App README、操作講義、整合App教師導讀6-2、第11週修訂版教師導讀第4、10節。
- 後續（同日，使用者：「必須規定學生使用真實API」，並要求把通過檢查的指引放在README.md）：10-2只計`mode`為「真實API」的紀錄（離線紀錄可並存不計入），項目名稱加「真實API：」；真實紀錄另檢查`recorded_at_utc`、向量模型不是人工關鍵字、回答非空、`used_labels`都在sources內、有sources才有`answer_model`（離線紀錄只改模式冒充會擋下；逐欄偽造擋不住）。10-2說明加請求次數（最多約15次）並連到整合App README。整合App README新增第6節「怎麼通過Notebook 10-2檢查（必須用真實API）」：開始前、7步驟表（最少7份紀錄）、注意事項、❌與錯誤訊息修正表；原第6、7節改為7、8；順手修正第2節步驟5被說明段落隔開。verify改為照README兩輪實際操作（真實MockTransport與離線），真實輪11次Embedding＋6次Responses，新增只有離線、只用離線補題、清空回答、引用不存在來源、改回答模型、離線冒充真實等負例。同步操作講義（真實回答列改必做、四題表去掉未測）、整合App教師導讀第4節與結尾、第11週修訂版教師導讀第10節。
- 驗證：清空OPENAI_*後verify_week11_revised.py與verify_week11_integrated_rag_revised.py全數通過；git diff --check通過。0次真實API；未在Colab實測多檔上傳與執行、真人瀏覽器下載命名、試教。未commit／push。

## 第11週整合RAG App：併入切塊選項與向量簡要顯示、刪除Claude版（2026-11-18，Claude Code依使用者要求）

- 背景：同一天Claude Code與Codex各做了一套第9～11週整合App（Claude版`week11_rag_pipeline_revised`、Codex版`week11_rag_integrated_revised`）。Claude比較兩套後，使用者決定「Codex版併入兩項再刪我的」。
- 併入Codex版（改生成來源後重建，App不手改）：
  - 切塊方式：`scripts/templates/week11_integrated_rag.py`新增radio「空白行分段（第10、11週）／固定字元（第9週）」（key `split`，預設空白行分段），列入`input_id`。`prepare_document`加參數`by_paragraph=False`：True時用`split_chunks`、每段最多1000字元、`chunk_size`／`overlap`記為None；文件紀錄多`split`欄。`build_week11_integrated_rag_revised.py`多取第11週build的`SPLIT`。內建sample.txt預設3段，離線4題`[[0], [], [2], []]`與第10、11週一致；固定字元120／20仍為2段、`[[0], [], [1, 0], []]`。
  - 向量顯示：文件向量改表格只列每筆前5個數字；問題向量只列維度與前5個數字。
  - verify：共用函式10個（加split_chunks）；空白行分段四範例切片／來源、sample.txt等於第11週split_chunks結果、單段超過1000字元擋下；AppTest預設3段與離線4題、切換固定字元清舊文件；App不整串印向量。
  - 同步：App README（第2節切塊與向量說明、限制）、學生操作與觀察講義（準備文件列、第4節切塊比較）、整合App教師導讀（第1節表、第2節預期結果、新增6-1）。
- 刪除Claude版：`week11/week11_rag_pipeline_revised/`、`scripts/build_week11_pipeline_app.py`、`scripts/verify_week11_pipeline_app.py`、`output/week11_pipeline_checks/`（皆未追蹤，刪除後無法由git復原）；移除第11週修訂版教師導讀中Claude版的入口與第10節、`week11_rag_revised/README.md`中Claude版的連結。Codex版的入口與Notebook第10節文字保留。
- 驗證：清空OPENAI_*後build_week11_integrated_rag_revised.py重建，verify_week11_integrated_rag_revised.py與verify_week11_revised.py全數通過；git diff --check通過。0次真實API；未測真實檢索／回答品質、真人瀏覽器選檔、Cloud與試教。未commit／push。

## 第11週新增第9～11週完整整合RAG App（2026-11-18，Codex）

- 使用者先要求規劃並確認「開始製作」。新增`week11/week11_rag_integrated_revised/`完整App、README、四格式範例與問題清單、套件需求、.env／Secrets範本與.gitignore；新增`第11週_第09至11週整合RAG_App_操作與觀察講義_修訂版.md`及配對教師導讀與驗證紀錄。完整示範約40分鐘，原學生TODO與A作業保留，不新增必做程式作業。
- 單一文件自行上傳（TXT／MD／CSV／PDF／DOCX）或內建範例，逐步顯示抽取／清理／切塊、文件與問題向量、完整排名與門檻／top_k／context實際採用、送出前規則與input、答案與引用回查。1MB／清理後20000字元／100段；沿用第9週文字型PDF與CSV限制；位置指向清理後文字。
- 生成來源`scripts/build_week11_integrated_rag_revised.py`＋`scripts/templates/week11_integrated_rag.py`；直接沿用三週build的9個函式與規則，生成App不跨週import。原第11週`build_week11_revised.py`只在app文字格加入入口，重建雙版41格Notebook與Markdown，格ID、程式與TODO未改；原README與教師導讀同步連結。沒有修改共用生成模組或第9、10週教材。
- 文件向量與最近一題向量保存在各使用者session_state，不用跨使用者快取；換檔／切法清所有成果，模式或模型改動清向量與問答，問題變更清問題向量與答案，改檢索參數需按鈕重排且不另送Embedding。真實模式文件合批1次，新問題1次Embedding＋最多1次Responses；三題最多7次，四題最多9次，主動重建／重答另計；無sources不送Responses。離線為活動關鍵字計數，無模型答案。
- 已通過新`verify_week11_integrated_rag_revised.py`與原`verify_week11_revised.py`：重建／AST／UTF-8與連結、實際各格式與來源切片／讀檔邊界、真實SDK＋MockTransport的index順序／壞向量／失敗與請求數、AppTest向量重用／失敗清舊答案／單段／替代上傳／同名新內容／session隔離、下載透過原10-1讀回與竄改攔截。隔離OPENAI_*與.env並禁止socket連外。靜態語法與原Notebook規格／TODO通過。
- 實測環境Windows／Python3.14.0／Streamlit1.60.0／OpenAI2.49.0／pypdf6.18.1／python-docx1.2.0／python-dotenv1.2.2／httpx0.28.1；requirements保留課程目標1.63.0／1.2.3，未另安裝或升級。真實付費API0次；未測真實語意／回答品質、模型權限、瀏覽器選檔／畫面、Colab、Cloud、其他平台或試教。未commit／push。工作期間另出現`.claude/`與`week11_rag_pipeline_revised`及其build／verify等其他工作，均未修改或刪除；本紀錄只描述integrated版。

## 第12週修訂版：12-1語音提問選讀（2026-11-18，Claude Code依使用者要求）

- 使用者問語音要不要加入教材；Claude建議只在第12週修訂版加選讀，先寫規劃（`week12/生成式AI應用開發_第12週_語音提問選讀_教材規劃.md`），使用者再要求「照建議的四項決定開始製作」：放12-1、App不改只改README、範例音檔用Windows本機合成、課綱同步。
- Notebook（改build／verify後重建）：第12節後新增「### 12-1 選讀：用說的問收據」，第34～39格（雙版41格：22文字、19程式），ID `voice-intro`／`voice-transcribe`／`voice-confirm-note`／`voice-confirm`／`voice-ask`／`voice-tts-note`；CELL_NOUNS加語音轉文字格、確認問題格、語音提問格。
  - voice-transcribe：讀`sample_data/question_total.wav`，`RUN_TRANSCRIBE=False`時用離線示意文字「這張收據的日期和總鵝是多少？」（刻意同音錯字，transcript_source標「離線示意文字」）；True時`client.audio.transcriptions.create(model="gpt-transcribe", file=..., prompt="收據、日期、總額")`，不送language／languages。
  - voice-confirm：`FIXES = {"總鵝": "總額"}`修正表，原辨識文字與確認後問題並排印出。
  - voice-ask：`RUN_VOICE_QA=False`；True時用question_confirmed＋清楚收據，沿用build_image_content／ask_vision，1次Responses；紀錄留transcript_source、原辨識文字、確認後問題，不含音檔／圖片／金鑰。
  - voice-tts-note：不寫語音合成程式（tts-1／tts-1-hd／gpt-4o-mini-tts 2027-01-06停用，替代只有Realtime），提醒AI生成語音揭露；Realtime列第17週自主學習。
  - 另改：第0節加一句12-1選讀說明（排障時段示範約10分鐘，課後選做不列必交）、第1節範例音檔說明與請求次數表一列、完成檢核一項。
- 範例音檔：`scripts/make_week12_voice_sample.ps1`（UTF-8 BOM，PowerShell 5.1才讀得懂中文）用Microsoft Hanhan Desktop（zh-TW）合成，16 kHz單聲道、4.2秒、約134 KB；build不覆蓋。`fixture_manifest.json`必須和簡化版逐位元相同，所以沒改。App資料夾`.gitignore`（由build產生）加`*.wav`、`*.m4a`、`*.mp3`與`!sample_data/question_total.wav`。
- App：student／teacher `app.py`沒有變動；README加範例音檔列、「選讀：用說的問收據」一節、請求次數一列與音檔產生方式。教師導讀更新格數與格號表、課前準備、驗證內容、未測項目、官方依據，新增第9節。課綱第12週列加「選讀：語音提問」，進階加分加「語音輸入」。第1週語音增補版未改（仍寫「實作教材尚待製作」，語音合成部分本來就沒做）。
- 官方查核（2026-11-18）：轉文字建議`gpt-transcribe`（約US$0.0045／分鐘，支援prompt、keywords、languages；SDK2.49.0無後兩者，要extra_body）；whisper-1、gpt-4o(-mini)-transcribe 2027-02-26停用。Responses API文件只列文字與圖片輸入；Chat Completions的gpt-audio-1.5可直接聽音檔但看不到中間文字，不採用。
- 驗證：清空OPENAI_*後build與verify_week12_revised.py全數通過（.venv CPython3.14.0／Streamlit1.60.0／OpenAI2.49.0／httpx0.28.1／Pillow12.3.0）。新增檢查：音檔格式與大小；預設離線示意＋修正表結果；真實SDK＋MockTransport的multipart（音檔bytes、model、prompt，不送language）、缺金鑰0次、空白／429／逾時不保存；語音提問送出確認後問題、缺辨識文字不送出、429／逾時／拒答不保存；.gitignore。git diff --check通過，app.py無變動。
- 未測：0次真實API；gpt-transcribe實際辨識（合成語音、口音、雜音、繁簡體）、usage內容、Colab上傳音檔、試教。未commit／push。

## 第10～13週修訂版：App下載後回Notebook讀回（2026-11-16，Claude Code依使用者要求）

- 使用者要求：第10週起的教材比照第9週「6-2 下載後重新讀回與回查」，學生跑完Streamlit App後，把App下載的檔案放回Colab／Notebook，用一個程式格檢查。之後第14～16週新教材也要有這一格。
- 做法（只改build／verify，產物重建）：每週在App節後加一個文字格＋一個程式格（ID `download-check`／`download-run`，CELL_NOUNS「下載回查格」）。讀回格0次API、不依賴前面任何格子；沒有檔案只印提示，不用示意檔；檢查失敗用中文`AssertionError`訊息。文字格說明Colab拖進左側「檔案」窗格，以及第二份下載可能叫`xxx (1).json`要改path。作業與完成檢核各加一句「用N-1讀回」。
  - 第10週9-1（第30～31格，雙版34格）：`search_record.json`，檢查hit的text＝source[start:end]、分數遞減、不低於min_score、筆數≤top_k。
  - 第11週10-1（第36～37格，雙版41格）：`rag_record.json`，數context裡A放了幾個`[來源n]`，每段都要等於「[來源n] 來源／chunk_id＋換行＋取回證據原文」；回答與核對只印出（A可能因長度上限少放，只查放進去的）。
  - 第12週10-1（第29～30格，雙版35格）：`vision_record.json`＋原圖，原圖在就重算SHA-256比對`image.original_sha256`，找不到原圖只讀紀錄；收據抽取確認五欄並逐欄印出，問答印出回答。
  - 第13週15-1（第29～30格，雙版34格）：`web_search_record.json`，檢查模型scope＝使用者範圍、A的query＝模型search_query、引用在allowed_domains且是consulted_urls中的同一頁。第13週格首沿用「# 先備：…；0次API。…」寫法。
- verify：四週都新增check_download_cell，把AppTest實際下載（第13週為session record）的紀錄寫入暫存資料夾執行讀回格，確認通過；再竄改（第10週start、第11週證據原文、第12週同檔名換圖、第13週scope／query／未查閱頁／假網域）必須被擋下。Notebook順序執行檢查讀回變數為None。格數斷言與輸出訊息同步更新。
- 同步：四份修訂版教師導讀（格數、格號表、驗證內容、新增「下載後重新讀回與回查」一節）與四個App README（下載說明後加一句讀回）。App程式沒有變動。
- 驗證：.venv CPython3.14.0／Streamlit1.60.0／OpenAI2.49.0／python-dotenv1.2.2／httpx0.28.1（第12週Pillow12.3.0），清空OPENAI_*後四週build與verify全數通過，git diff --check通過；後面格子的格首標註未受新格影響。
- 未測：0次真實API；未在Colab實測上傳與執行讀回格、真人瀏覽器下載檔名、Cloud與試教。未commit／push。

## 專案CLAUDE.md（2026-11-11，Claude Code依使用者要求建立）

- Repo根目錄新增`CLAUDE.md`：Claude Code每次對話自動讀取的精簡規則，涵蓋開工先讀PROJECT_MEMORY.md與skill、Codex為主線、原版不改另存修訂版、不主動commit／push、不寫金鑰、測試清空OPENAI_*與真實API先問、付費開關預設False、第9～13週build／verify與notebook_cell_notes規則、教學程式精簡與選讀、改完更新兩份PROJECT_MEMORY。詳細內容仍以本檔為準；規則變動時同步更新CLAUDE.md。未commit。

## 第9～13週修訂版：程式格標註前面變數出處（2026-11-10，Claude Code依使用者要求）

- 使用者要求：code cell 若用到前面的變數或函式，要在該 cell 標註清楚；先在第10週做，再「一起套用」到第9、11、12、13週。
- 共用模組：新增 scripts/notebook_cell_notes.py。
  - annotate_dependencies 用 symtable 找出每格用到、但沒有自己定義的名稱（函式內用到的全域名稱也算），對應到前面最後定義它的格子。
  - 在格首列出「名稱 ← 第N節○○格」；匯入的模組另列「模組：」一行。
  - 「先備」由內部代號改成格名，並包含間接需要的格子；requires 自動補齊。
  - 前面找不到定義時，重建會停止。
  - check_dependency_notes 供 verify 使用。
- 各週套用：
  - 五個 build 都有 CELL_NOUNS 與 TAG_ALIASES，在 cells_for 最後呼叫 annotate_dependencies。
  - 五個 verify 都有 check_dependency_notes。
  - 第1節（第13週為第3節）加一句說明註解讀法，五份教師導讀加「格首標註」小節。
- 標題編號：使用者發現Colab目錄不顯示「## 2. 標題」的「2.」（推測被當成有序清單編號），「### 4-1」則正常。notebook_cell_notes.normalize_headings（在annotate_dependencies開頭執行）把主節標題改成「## 2 標題」；check_dependency_notes也檢查不再出現「N.」。五週重建與verify通過，五份導讀已補一句。
- 第11、12週 verify 的原檔保留檢查改用 core.quotepath=false，並忽略修訂版與 _revised/ 檔案。原因：使用者已提交修訂版（commit 37fda88、7d6b825、d7c5b91），重建後修訂版顯示 M 屬正常。
- 結果：五週 verify 全數通過；原版檔案沒有變動；目前尚未 commit 這批修改。

## 第12週課堂簡化版修訂版（2026-11-10，Claude Code依使用者要求另存）

- 使用者說「接著修改第12周」，Claude依相同原則另存修訂版。原版雙版Notebook／Markdown、week12_vision_simple、導讀與build／verify_week12_simple.py未改（git確認week12只新增檔案）。
- 新增：week12/生成式AI應用開發_第12週_圖片理解與Vision_課堂簡化版_修訂版_學生版／教師版.ipynb與.md（各33格：18文字、15程式；ID前綴w12r-）、week12/第12週_課堂簡化版修訂版_教師導讀與修訂紀錄.md、week12/week12_vision_revised/（student／teacher app.py、README、sample_data三檔由simple逐位元複製、.env.example、Secrets範本、requirements與入口同層requirements、.gitignore），以及scripts/build_week12_revised.py、verify_week12_revised.py。
- 修訂內容：
  - 開場：第2節「從文字到圖片」接第11週並以五步驟表說明流程；方法比較移到第12節選讀。
  - 範例圖：find_sample先找week12_vision_revised/sample_data再找目前資料夾（原版從week12開啟找不到圖）。
  - 說明格式：圖片處理說明與A規格表格化，A附content範例。
  - 送出前預覽：summarize_content讓Notebook與App都能看content結構（Base64只留開頭）。
  - 送出：共用ask_vision（有schema時加strict Schema，仍1次請求）。
  - Notebook示範：問答2題（日期與總額／老闆姓名）＋抽取2張（清楚／缺總額）；單題ValueError只記該題，API錯誤整批不存；錯誤印類型＋訊息。
  - 教師紀錄：第8節SAVE_TEACHER_RECORD存teacher_vision_record.json（不附）。
  - B：判斷表（看錯／補造／格式失敗／合理看不到）、b-compare對照fixture_manifest逐欄、預填5列。
  - App：收據抽取不顯示問題欄；預設模式顯示送出前預覽。
  - 金鑰：依本機.env／Cloud Secrets／Colab規範（App資料夾與入口資料夾.env、Notebook讀App資料夾.env）。
  - 請求次數集中一張表；學生版移除維護紀錄。
  - 不變：prepare_image、read_answer、read_receipt、Schema、規則文字、A與評量。
- 驗證：.venv CPython3.14.0／Streamlit1.60.0／OpenAI2.49.0／python-dotenv1.2.2／httpx0.28.1／Pillow12.3.0，verify_week12_revised.py全數通過。涵蓋範例逐位元、雙版33格、6函式與3常數AST一致、兩種範例位置、真實Pillow圖片邊界、MockTransport問答2／抽取2與各失敗、教師紀錄與逐欄對照、AppTest、金鑰設定、重建一致與連結、git原檔未改。
- 未完成：0次真實API；未測真實辨識、權限、費用、真人上傳、Colab、Cloud、繁中／手寫與試教。未commit／push。

## 第11週課堂簡化版修訂版（2026-11-10，Claude Code依使用者要求另存）

- 使用者請Claude依相同原則檢視第11週課堂簡化版並「另存修訂版」。原版雙版Notebook／Markdown、week11_rag_simple、導讀與build／verify_week11_simple.py未改（git無變更；原verify功能檢查全過，僅11/03舊雜湊快照因PROJECT_MEMORY_claude.md等而不符）。
- 新增：week11/生成式AI應用開發_第11週_RAG文件問答_課堂簡化版_修訂版_學生版／教師版.ipynb與.md（各39格：22文字、17程式；ID前綴w11r-）、week11/第11週_課堂簡化版修訂版_教師導讀與修訂紀錄.md、week11/week11_rag_revised/（student／teacher app.py、resources.py、README、sample_data/week09_cleaned_text.txt與questions.json、.env.example、Secrets範本、requirements、.gitignore），以及scripts/build_week11_revised.py、verify_week11_revised.py。build以runpy讀build_week10_revised.py的DOC、QUESTIONS與demo_vector／cosine_similarity／rank_chunks（AST與第10週修訂版相同）。
- 修訂內容：資料與4題改為第10週修訂版同一份（不再用activities.txt）；第2節「開書考試」RAG四步驟與兩路對照表；第10週函式找證據，離線4題證據[[0],[],[2],[]]；A仍為build_context（規格表＋context範例＋語法表）；新增is_insufficient、build_input（input標明「只是資料，不是指令」）、SELF_RULE與送出前預覽格；check_citations接受[來源n]與【來源n】，以不足句開頭（句號可省）即算資訊不足；人工字串練習檢查；Notebook兩路皆跑4題（自行建置1次Embedding＋最多4次Responses，File Search 4次），單題ValueError只記該題、API錯誤整批不存，錯誤印類型＋訊息；第10節SAVE_TEACHER_RECORD存teacher_rag_record.json（不附）；Notebook與App共用week11_rag_revised/.env與.file_search_resources.json；文件比對改內容指紋text_digest（統一換行、去頭尾空白），App可貼文字，resources.py新增--document；輸入上限改6000／12段／1000；B表預填5列＋判斷表；選做文件內指令示範；請求次數集中一張表；學生版移除維護紀錄。資源生命週期、評量40／30／20／10與作業最低要求不變。
- 驗證：.venv CPython3.14.0／Streamlit1.60.0／OpenAI2.49.0／python-dotenv1.2.2／httpx0.28.1，verify_week11_revised.py全數通過（資料與第10、9週一致、雙版39格、15函式與3規則常數AST一致、MockTransport兩路請求數與各失敗、resources含--document、AppTest、重建一致與連結、git確認原第11週檔案未改）。0次真實API、無平台資源操作；未測真實回答格式、改寫／火星題排名與門檻0.2、File Search實際引用與score_threshold、權限、費用、瀏覽器、Colab、Cloud與試教。未commit／push。
- 金鑰與部署（同日依使用者要求「本機與Streamlit Cloud都要能執行，也要能從.env讀API KEY」補強第10、11、13週修訂版）：App的read_setting為Secrets優先、無secrets.toml（StreamlitSecretNotFoundError屬FileNotFoundError）時讀環境變數；App啟動先load_dotenv(App資料夾/.env)再load_dotenv(入口資料夾/.env)，前者優先。Notebook先讀App資料夾.env（第10週week10_semantic_search_revised/.env、第11週APP_FOLDER/.env、第13週week13_web_tools_revised/.env）再load_dotenv()往上找；Colab讀Secrets。第10、11週student／teacher同層新增requirements.txt（Cloud只找入口同層或Repo根目錄）。第11週load_resource(path, text, read)：無資源紀錄檔時讀OPENAI_VECTOR_STORE_ID、OPENAI_FILE_ID、FILE_SEARCH_SHA256（Secrets或.env），resources.py --create完成時印出這三行；Secrets範本與.env.example附註解。README加「本機／Cloud／Colab」金鑰表與部署步驟。verify第10、11週新增check_settings（含AppTest實際從.env讀到金鑰、模擬Cloud只用Secrets跑File Search），三週verify全數通過。第9週App無API，未改。
- 降低程式格相依（同日，已被下一條「重新規劃」取代；使用者反映「教師版ipynb的code cell間相互關係太緊密，看一格要回顧太多之前的資訊」）：修訂版改為雙版各45格（26文字、19程式）。第4節證據存成offline_evidence（每題type／query／hits），預覽只用它；A是否通過統一看context_result（取代API格用假資料呼叫build_context）；金鑰設定格新增open_client()（讀金鑰、缺就停、max_retries=0／timeout=60）；自行建置拆成8-1 self-retrieve（RUN_SELF_RAG，1次Embedding，產生real_evidence，寫法同第4節）與8-2 self-answer（只接real_evidence，最多4次Responses）；File Search拆成9-1 fs-check（0次API，產生fs_resource）與9-2 fs-run；save-record用globals().get取兩路結果，跑一條也能存；第8節開頭加「步驟／本節格子／和前面哪裡一樣」對照表，8-1、8-2、9-1、9-2各有短說明。共用模組notebook_cell_notes.py新增glossary（名稱後加短說明）與direct_prereq（先備只寫直接需要的格子，間接仍在requires）兩個選項，只有第11週啟用（GLOSSARY、DIRECT_PREREQ=True）；第9、10、12、13週重建後位元組不變。App與共用函式未改。verify改45格、offline_evidence、8-1／8-2與9-1／9-2的請求與阻擋、只存一路的教師紀錄；第9～13週verify全數通過，0次真實API，未commit。
- 重新規劃（同日，使用者：「教材內容太過複雜，學生難以吸收，請重新規劃」；決定只留離線與自行建置，並「簡化程式，不需要太多防呆機制」）：修訂版改為雙版各39格（23文字、16程式），程式約240行、11個函式（重規劃前45格／406行／17函式）；學生App 387→219行。主線只教自行建置RAG：§3資料＋第10週函式＋離線找證據（offline_evidence）、§4 A（去掉第一段超限與空白報錯，放不下就停）、§5規則＋送出前預覽、§6 check_answer四種判斷（有標來源／承認資訊不足／不合格／沒有標來源，接受全形）、§7真實示範（open_client、CHAT_MODEL／EMBED_MODEL常數、7-1 real-retrieve的RUN_REAL_RAG、7-2 real-answer）、§8教師紀錄（teacher_rag_record.json：note、recorded_at_utc、model、items）、§9 B、§10 App、§11作業（三題最多6次）、§12選讀File Search概念比較（無程式）。移除File Search程式、resources.py（git rm）、read_answer、is_insufficient、SELF_RULE、embed_texts的檢查、App輸入上限與清除按鈕。保留：開關預設關、context_result未通過不送、缺金鑰停下、無證據不呼叫、max_retries=0／timeout=60／store=False、.env與Secrets。verify重寫（約470行）全過；README與導讀重寫；第12週build刪「read_answer和第11週相同」、第13週build改File Search列描述。0次真實API，未commit。

## 第10週課堂簡化版修訂版（2026-11-10，Claude Code依使用者要求另存）

- 後續補充（同日，使用者要求「若某個code cell使用前面的變數或函式，要在該cell標註清楚」）：
  - build_week10_revised.py新增cell_names（symtable分析，函式內用到的全域名稱也算）、cell_labels與annotate_dependencies。
  - 每個程式格首行的「先備：data、A」改為看得懂的格名，例如「先備：第2節資料格、第5節A格」。
  - 第二行起逐行列出「用到前面格子定義的變數／函式 ← 出處」，例如`chunks、questions ← 第2節資料格`。
  - 前面找不到定義時，重建會直接停止。
  - 第1節加一句說明註解的讀法；ranking表的執行順序改用格名。
  - verify新增check_dependency_notes：每個用到的名稱都要標出處，出處（含間接）都要在requires與先備內。全數通過。
  - 其他週尚未套用。

- 使用者請Claude依相同原則檢視第10週課堂簡化版並「另存修訂版」。原版雙版Notebook／Markdown、week10_semantic_search_simple、導讀與build／verify_week10_simple.py未改（git無變更；原verify功能檢查全過，僅11/03舊雜湊快照因之後的記憶檔與第8、9週提交而不符）。
- 新增：week10/…_課堂簡化版_修訂版_學生版／教師版.ipynb與.md（各32格；ID前綴w10r-）、week10/第10週_課堂簡化版修訂版_教師導讀與修訂紀錄.md、week10/week10_semantic_search_revised/（student／teacher app.py、README、sample_data/week09_cleaned_text.txt與questions.json、.env.example、Secrets範本、requirements、.gitignore），以及scripts/build_week10_revised.py、verify_week10_revised.py。
- 修訂內容：資料改為第9週sample.txt以第9週clean_text規則清理後的3段（build直接讀week09/sample_tata/sample.txt產生），Notebook與App共用4題（原句「活動地點在哪裡？」、改寫「這場讀書交流辦在哪個空間？」、資訊未提供「參加費用是多少？」、文件外「火星的平均氣溫是多少？」）。第3節補「意思相近→向量方向接近」，手寫2維向量標明地點／費用維度並在第4節計算；離線規則4題對照（改寫題全零找不到）；新增7-2教師實測紀錄（SAVE_TEACHER_RECORD存teacher_ranking_record.json，不含向量，不隨教材附）；B表預填5列加模式欄；語法改表格；A規格表格化並加門檻assert；每格首行用途＋先備；真實API錯誤顯示訊息；.env改放App資料夾一層。cosine／rank邏輯、上限、請求次數與40／30／20／10不變；demo_vector僅加討論室、每組、網址關鍵字。
- 驗證：.venv CPython3.14.0／Streamlit1.60.0／OpenAI2.49.0／python-dotenv1.2.2／httpx0.28.1，verify_week10_revised.py全數通過（預設文字等於第9週修訂版clean_text結果、雙版32格、AST一致、離線結果[[0],[],[2],[]]、MockTransport 7筆合批與各失敗、教師紀錄存讀、AppTest、重建與連結）。0次真實API；未測真實排名、權限、費用、瀏覽器、Colab、Cloud與試教。未commit／push。

## 第9週課堂簡化版修訂版（2026-11-10，Claude Code依使用者要求另存）

- 後續補充（同日，使用者問作業第2項「人工回查」怎麼完成後要求補進教材）：作業後新增7-1「作業第2項怎麼做：人工回查範例」（五步驟＋sample.txt、chunk_size=60的兩組對照：overlap=0時截止日期切在chunk 0、1之間，overlap=20時chunk 1（40–100）含完整日期）。範例數字由build的homework_example()以實際函式計算並assert敘述成立。紀錄表改為7-2，該列附格式提示。雙版改為50格（33文字、17程式），verify_week09_revised.py全數通過。

- 使用者請Claude依第13週同樣原則檢視第9週課堂簡化版並「另存修訂版」。原版雙版Notebook／Markdown、week09_document_simple、sample_tata、導讀與build／verify_week09_simple.py全部未改（原verify通過，23份原檔SHA-256不變）。
- 新增：week09/…_課堂簡化版_修訂版_學生版／教師版.ipynb與.md（各49格：32文字、17程式；ID前綴w09r-）、week09/第09週_課堂簡化版修訂版_教師導讀與修訂紀錄.md、week09/week09_document_revised/（student／teacher app.py、README、sample_data四範例與README、requirements、requirements-api、.gitignore），以及scripts/build_week09_revised.py、verify_week09_revised.py。四個範例檔由build從sample_tata逐位元複製。
- 修訂內容：第10、11週銜接改為現況（第10週App把清理後文字貼進文字框、空白行分段最多12段；第11週已有RAG與File Search簡化版），作業加交清理後文字並提醒CSV列間加空白行；App改為「資料來源：內建範例／上傳檔案」＋四範例下拉選單，新增「下載清理後文字」；Notebook與App共用sample_data。練習A不再直接寫出
{3,}，改加4-1 re.sub小示範（-{2,}與印出空白行的
）；A自我檢查加多空白行assert。四個讀檔格缺檔只提示；PDF／Word標示教師示範，extract_text分支註解標節次。切塊概念拆成檢索單位與參數兩格，File Search移到銜接節；B新增觀察表；每個程式格首行「# 用途：…；先備：…；0次API」；選做API改with並加max_output_tokens=1200；整合格寫出由函式計算的預期（121字元、2片段）；常見問題改表格；學生版移除維護紀錄、用語改完整句。三個核心函式邏輯、評量40／30／20／10與作業最低要求不變。
- 驗證：.venv CPython3.14.0／Streamlit1.60.0／pypdf6.18.1／python-docx1.2.0／OpenAI2.49.0，verify_week09_revised.py全數通過（雙版49格、可見用途與先備、有／缺範例檔兩情境、三函式AST一致、學生A不含答案正規表示式、四格式與App一致、整合預期數字、函式邊界、範例檔一致、AppTest內建四範例與兩種下載及錯誤清舊結果、學生只移入A即成功、假SDK選做API、重建一致與連結）。0次真實API；未測真人瀏覽器、Colab、第10週實際貼入效果、Cloud與試教。未commit／push。

## 第13週課堂簡化版修訂版（2026-11-10，Claude Code依使用者要求另存）

- 使用者請Claude檢視Codex第13週課堂簡化版並「依建議連設計一起改，但先保持原本檔案」。原版雙版Notebook／Markdown、week13_web_tools_simple、導讀與build／verify_week13_simple.py全部未改（原verify仍全數通過、重建雜湊不變）。
- 新增：week13/…_課堂簡化版_修訂版_學生版／教師版.ipynb與.md（各32格：19文字、13程式；ID前綴w13r-）、week13/第13週_課堂簡化版修訂版_教師導讀與修訂紀錄.md、week13/week13_web_tools_revised/（student／teacher app.py、README、search_skill_spec.md、來源查核紀錄.md、實作方法比較與建議.md、requirements、.env.example、Secrets範本、.gitignore），以及scripts/build_week13_revised.py、verify_week13_revised.py。
- 設計變更：prepare_search參數改為search_query（模型把中文問題改寫成英文關鍵字）＋scope（須等於使用者所選），不再要求模型照抄原問題；A改為build_search_task(search_query, scope)，檢查1～80字元、不含網址／換行，回傳query與allowed_domains。送出前以「self test」試跑A。read_function_call檢查欄位集合與scope；read_search_result改為比對主機＋路徑（忽略#與?參數）、重複引用合併、空標題以網址顯示、接受多個web_search_call並記錄search_queries，移除正文引用位置替換。App新增「離線練習」欄讓學生扮演模型填search_query（0次API），共7個函式。
- 教學呈現：新增Tool Calling來回流程圖與角色表、Skill組成→Python對照表、手寫function_call與離線組第二次input兩格；每個程式格首行可見「# 先備：…；請求：…」；a-check檢查值與不合格輸入；API參數逐行並註解；選讀直接搜尋加try/except且不需A；時間改表格；教師版B加判讀標準（雙版只在cover／a／b不同）；用語統一並改成完整句。固定兩階段、gpt-5.4-mini、max_retries=0、timeout60、store=False、reasoning.encrypted_content回傳、max_tool_calls=1、評量40／30／20／10不變。
- 驗證：.venv CPython3.14.0／Streamlit1.60.0／OpenAI2.49.0／python-dotenv1.2.2／httpx0.28.1，verify_week13_revised.py全數通過（32格結構、可見先備、Notebook／App五函式AST一致、MockTransport兩階段與input順序、17種壞提案1次、14種壞搜尋2次、6種原版會誤判情況可通過、逾時／429不重試、Notebook請求分支、學生A未完成0次、雙版AppTest、重建一致與連結）。真實API 0次；未測真實搜尋／引用格式、模型產生search_query品質、權限、費用、瀏覽器、Colab、Cloud與試教。導讀第8節列5題課前實測清單。未commit／push。

## 第13週Tool Calling、Skill-like模組與網路搜尋課堂簡化版（2026-11-04）

- 依使用者「依照建議先生成第13周教材」，新增week13雙版Notebook／Markdown、教師導讀、week13_web_tools_simple學生起點／教師完整單檔App、README、方法比較、模組規格、B來源查核表、requirements／環境及Secrets範本，以及scripts/build_week13_simple.py、verify_week13_simple.py。雙版各26格（15文字、11程式），輸出清空、固定ID；唯一程式TODO A為build_search_task的官方網域對應與query／allowed_domains回傳，驗證骨架提供，B為正常／不足兩筆真實來源判讀。
- 主線案例為官方文件查核助手：使用者選Python或Streamlit官方範圍→本機規格→第一次Responses以strict／強制prepare_search提出函式→程式驗名稱、唯一call、call_id與參數完全符合本次輸入→白名單執行A→整份first.output及相同call_id的function_call_output回傳→第二次Responses內建web_search。第一階段include reasoning.encrypted_content，store=False流程保留需要回傳的reasoning項目；不eval、不動態執行模型字串，不宣稱本機規格文件會被API自動載入。
- 主線採內建搜尋，限制指定官方網域；同時比較直接web_search、自接搜尋服務、指定URL讀取、File Search／RAG與MCP。直接搜尋只在Notebook預設關閉選讀，不要求另一App／第三方搜尋帳號。檢查completed搜尋事件、實際sources、引用網域／網址與非空答案；依url_citation位置呈現可點擊正文引用，不猜來源。查詢UTC時間與網頁日期分開，publication_date保留null供B人工查原頁，不代表頁面沒有日期。
- 所有安裝、Colab讀Secrets與API旗標預設False；有效提交最多2次Responses＋1次內建工具，max_tool_calls=1不等於一條query／一頁／固定價。max_retries=0、每次timeout=60、max_output_tokens第一階段1200／第二階段1800、store=False；第一階段失敗最多1次，第二階段失敗最多2次。A未完成／輸入不合／缺key不請求；新提交、範圍／API切換、清除與任何失敗清舊結果，rerun／下載不重送，不提供假離線搜尋答案。
- 核心150分鐘＋休息10＋排障20；課後45～60分鐘同App自選官方主題，交Notebook、App、兩筆真實查核或失敗說明、B與README，核對一個引用主張與版本／日期／數字、一個錯誤／邊界修正。40／30／20／10評量，課堂作業證據可合用，兩次有效提交最多4次Responses＋2次工具，額外重測另計。無API如實記未測，由教師安排共看；本週不新增部署要求，不改第8週專題部署。同步課綱第13／14週與Skill定位；第14週僅銜接有限Agent循環，尚未生成教材。
- 本機CPython3.14.0／Streamlit1.60.0／OpenAI2.49.0／python-dotenv1.2.2／httpx0.28.1通過：雙版JSON／ID／輸出／AST、先備獨立與順序、TODO答案分離、Notebook／App函式一致、可重建與連結；實際SDK＋MockTransport驗兩階段及選讀真請求分支、reasoning／call_id、來源與引用、錯誤／拒答／未完成／逾時／429不重試，雙版AppTest及完成A後學生版狀態驗證；pip check通過。requirements目標Streamlit1.63.0／dotenv1.2.3不能稱為本次實測。官方API／模型／搜尋文件當日核對；0次真實API，未測搜尋品質、帳號權限／費用、真人瀏覽器、Cloud、Colab或試教，未安裝套件、commit／push。保留其他週與既有week09/sample_tata/~$sample.docx刪除狀態。
## 第9～12週課堂簡化版 Notebook 補上跨格依賴（2026-11-09）

- 第9週雙版各補3格，標明清理自測、切塊比較與整合所需的函式定義。沿用同一規則檢查第10～12週雙版，每版分別補5、3、6格。補記第10週排序函式對 cosine 的依賴，以及第12週圖片內容組裝與收據驗證使用的前格匯入；第12週組裝自測自行匯入 base64，只須先跑A定義格。
- 同步各週同名 Markdown、重建來源與適用的 teaching.requires。保留學生 TODO、程式邏輯、文字格、格 ID、執行輸出與 API 開關。已逐格比對 Python AST 與重建內容，並通過第10週排序與離線流程、第11週自測與雙路預設關閉流程、第12週組裝自測及 skill 格式檢查。本次未執行完整 AppTest、呼叫真實 API 或實測 Colab。
- 通用做法寫入下方「教學程式註解與排版原則」，並同步專案內既有的 course-material-authoring skill。

## 第8週指定期中繳交資料夾並移除三小時安排（2026-11-04）

- 依使用者兩項要求，更新現行 `week08/生成式AI應用開發_第08週_期中個人小專題_課堂簡化版_專題說明書.md`：學生在自己的GitHub學期Repo根目錄建立 `Midterm Mini-Project`，集中放程式、requirements、自己的README、設計與驗收紀錄、設定範本與必要素材；保留精確大小寫／空格／連字號，不必另建Repo，也不要求兩條路線都繳交。明訂Commit／Push後到GitHub確認、老師從已登記Repo查看、實際金鑰與虛擬環境不提交。
- 說明書補資料夾結構與完成前自查；學生入口若為app.py，Cloud Main file path改用 `Midterm Mini-Project/app.py`，區分教材來源路徑與學生繳交路徑。部署必做、至少一筆雲端成功、真實測試與原rubric比例維持。
- 刪除原「9. 三小時安排」整節（含時間表與課堂安排文字），後續繳交、完成前自查、參考文件依序改為9／10／11節；繳交章保留期限與Demo時段依老師公告。較早150分鐘安排為歷史，不再列於學生說明書。
- 本次只修改現行說明書與本檔，未改原始比較教材、其他配套或App程式。已核對章節連號、繳交名稱／部署路徑、Markdown／UTF-8／本機連結、評分100%與git diff --check；未操作學生Repo、部署或API，未commit／push。

## 第8週教師摘要器紀錄改為完整虛構填寫示例（2026-11-03同日後續）

- 使用者明確要求在教師摘要器參考紀錄中填入虛構範例與虛構部署網址，減少大量未測欄位。更新既有 `week08/第08週_課堂簡化版_專題設計與驗收紀錄_教師摘要器參考範例.md`，保留四區塊、教師原任務與三欄，填妥假想測試日期、正常／不足JSON、狀態／故障測試、版本、Repo／分支／入口、部署驗收、請求數及反思；同步教師導讀入口與版本說明。
- 全篇起首及表內清楚標示虛構，網址為 `https://week08-notes-demo.example.com`，不是實際Cloud App。假想Repo名稱course-demo/115_1_GenAI-APP-Development、入口week08-notes/app.py；假想2026-11-03兩筆雲端案例各1次共2次，部署驗收沿用，追加0次。實際本次仍是0次API、沒有部署／帳號操作；不能把此份示例當學生實測證據。
- 此為使用者授權的教學虛構紀錄，取代本文件原先大量未測的呈現方式；不改空白表真實填寫規則、不降低Cloud必做要求，也不修改App／套件／其他週。較早未測與0次記錄仍是歷史，與本次虛構內容區分。
- 已核對JSON與原check_result契約、欄位標籤、四區塊、測試與請求數一致、相對連結／UTF-8／圍欄與git diff --check；其他既有檔案雜湊保留。未重新執行AppTest、真實API或部署，未commit／push。

## 第8週Streamlit Community Cloud部署改為必做（2026-11-03）

- 依使用者明確要求，現行第8週課堂簡化版JSON Schema／Pydantic兩條路線都必須部署到Streamlit Community Cloud。同步目前授課專題說明書、四個簡化專案README、設計與驗收紀錄、教師摘要器參考範例、選版對照、教師導讀、第7／8週環境指南，以及課綱第8週與期中交付列。原始比較教材、Claude參考與第7週通用指南保留；當週要求以新版說明書為準。
- 必做完成條件為老師可開啟App網址、雲端介面可操作、至少一筆雲端真實API成功且可核對原文；README／驗收表記網址、驗收日期與結果、Repo／分支／入口、Cloud實際Python版本與觀看權限。未部署／未測如實列待補，依老師公告期限完成，本機或模擬不能取代。參考範例仍誠實標示未部署與0次真實API，不杜撰網址或成果。
- 正常／資訊不足兩筆可直接於Cloud完成，不要求本機重做，仍規劃2次；若已只有本機紀錄，須補至少一筆雲端成功，追加次數另計。部署規範含Push後確認、requirements入口同層／Repo根目錄、平台Secrets及Python選項、分享權限與雲端實測，依當日Streamlit官方文件查核；不把本機Windows快照當Cloud驗證。
- 150分鐘核心重新分配為15／20／15／50／20／20／10分鐘，保留20分鐘部署與驗收；rubric百分比不變，功能完整度與README／Demo證據加入部署要求。上傳、串流、聊天等延伸仍選做；不強制改用Pydantic，也不要求完成兩版。
- 本次僅修改文件要求，不修改App、驗證腳本、套件／環境或已在進行的第9週工作。完成UTF-8、Markdown結構／連結、150分鐘合計、評分100%、兩條路線一致、無現行部署選做矛盾、原檔SHA-256保留與git diff --check；未執行實際部署、帳號操作、真人瀏覽器或API，未安裝套件、commit／push。

## 第8週設計與驗收紀錄新增教師摘要器參考範例（2026-11-03）

- 依使用者指定，以week08/week08_midterm_simple_teacher/現有JSON Schema摘要器為依據，另存 `week08/第08週_課堂簡化版_專題設計與驗收紀錄_教師摘要器參考範例.md`；沿用空白表的設計、欄位契約、測試紀錄、環境交付反思四區塊，補title／summary／key_points三欄用途、限制與查原文方式。原空白表與所有App均保留，新增教師導讀入口；既有第9週未提交工作保留。
- 正常／資訊不足各一筆完整虛構原文與手寫JSON供填寫參考，明標非模型輸出；真實日期／模型／輸出與請求欄保持未測、真實API0次，補測規劃共2次與額外重測分開。明說本例直接使用教師版，沒有個人改造，不杜撰作者、Repo或部署網址；學生須填自己的設計與實測，不能交教師範例。
- 使用既有Windows／Python3.14.0、Streamlit1.60.0／OpenAI2.49.0／python-dotenv1.2.2，兩筆JSON透過原check_result驗證；AppTest確認空白、6001字元、離線提示、缺key與手動放入record後的rerun保存、失敗清除、清除按鈕及模式切換，client建立0次、真實API0次。範例區分實際本機版本與requirements的1.63.0／1.2.3固定目標，不稱為重測固定環境。
- 已核對文件結構、JSON、UTF-8、連結、原檔雜湊保留與git diff --check。未測服務失敗、真實API輸出、真人瀏覽器、Cloud、Colab或試教；未安裝套件、修改教學程式、commit／push。

## 第9週Notebook分步對齊app.py的讀取與前處理（2026-11-03）

- 使用者確認本週ipynb應分步驟說明app.py，核心方法、資料型態與流程保持一致，授權修改Notebook。在現有課堂簡化版雙版接續，不改原教材、App功能、範例資料或其他週。
- TXT改用Path("sample.txt").read_bytes()→data.decode("utf-8-sig")；CSV改用read_bytes→decode→StringIO→DictReader，沿用App欄名／欄數／列數檢查並組成帶欄名文字；PDF／Word改用read_bytes→BytesIO→reader，沿用相同頁碼／空頁／本文順序與空白列處理。範例仍只寫檔名，sample_tata檔案先複製到Notebook目前工作目錄，Colab直接上傳。
- 新增第3-4節將展開的分支整理為App同一extract_text，完整提供、不新增TODO；雙版現在各46格（30文字、16程式），保留原43個ID與相對順序。第35格實際讀sample.txt，按App順序經extract_text、clean_text、chunk_text，檢查1MB、清理後1～20000字元及有效片段，全成功才保存同欄位JSON；size=120、overlap=20沿用App預設。App內建資料仍為course_notes.txt，若要比同份文件，需上傳sample.txt。
- Notebook用普通變數／print呈現步驟，App再加表單、session_state與網頁顯示；不能因此換一套核心讀取方法。獨立選做API仍只在Notebook，不宣稱為App內建功能。A清理TODO、完整B與學生觀察紀錄保留；完整reader只是對照與整合來源，不增加另一套主練習或作業負擔。
- 同步雙版Markdown、重建／驗證腳本、教師導讀格號與兩個README。公司既有Python3.14環境通過雙版JSON／ID／清空輸出／AST／章節／獨立先備與順序／答案分離／Markdown、重建與連結；四格式實際範例的分步raw_text與App一致，三函式AST與App一致，整合紀錄與App同資料／參數流程相同，文件reader邊界及損壞檔重跑通過。App程式與範例資料雜湊保留，不重測未修改的UI或API；0次真實API，未測瀏覽器、Colab、Cloud或試教，未安裝套件、commit／push。

## 歷史：第9週Notebook補讀取TXT與sample.txt（2026-11-03，同日較早版本）

- 依使用者指定，在現行課堂簡化版學生／教師Notebook編碼示範後新增「2-1 實際讀取文字檔案」、讀檔程式與結果判讀三格。雙版現為43格（28文字、15程式），原40格內容／ID／相對順序保留；目前學生A清理、B完整切塊與觀察的分工維持，不恢復舊版B程式TODO。
- 文字檔依使用者最新更正，將simple.txt改名並移到`week09/sample_tata/sample.txt`，移除原simple_tata空資料夾，移動前後SHA-256相同；與既有CSV／PDF／Word集中存放。UTF-8三段虛構活動說明，含2026年11月11日、每組4人、總名額32人及未提供報名網址／費用。Notebook第9格只用`open("sample.txt", encoding="utf-8-sig")`、file.read保存raw_text、顯示字元數與原文，不含資料夾路徑。教材提醒先複製到Notebook目前工作目錄，Colab直接上傳。
- 同步雙版Markdown、scripts/build_week09_simple.py、verify_week09_simple.py、App README與教師導讀格號；重建會直接提供TXT，學生不需先跑產檔程式。本次App程式、原第9週教材、既有CSV／PDF／Word與其他週未改。
- 現有Python3.14環境以實際TXT執行雙版新增格、全本順序及依先備獨立執行成功，保存文字與檔案完全一致；43格JSON／ID／清空輸出／AST／章節／答案分離／Markdown、重建與本機連結通過。未重測App或API，0次真實API，未測真人瀏覽器、Colab、Cloud或試教，未commit／push。

## 教材生成前先盤點實作方法與跨週安排（2026-11-03，後續製作通用原則）

- 使用者要求：製作教材前，先檢查每個主題目前有哪些主要且可實作的方法，比較不同方法的差異，再給予實作建議。不得只沿用既有程式或單一路線而漏掉有教學價值的替代方案；此原則適用後續各主題，不限RAG。
- 先讀課綱、既有教材與前後週能力，盤點直接API／平台代管、自行建置、必要時的套件或框架等合理路線；只列與學習目標有關且確實可行的方法，不為湊數擴充。涉及服務能力、API、模型、支援格式或成本時，以當時官方文件查核，區分現行可用、需權限、限制與未驗證部分。
- 在生成前的規畫／建議中，提供簡明比較：運作原理與誰負責哪些步驟、學生先備、程式與維護負擔、可控制／可觀察程度、資料與部署限制、費用與資源生命週期、成果與失敗如何驗證，以及適用情境。避免把方便、程式較短或較新直接當成適合授課的理由。
- 明確推薦課堂主線、教師對照示範、學生擇一或選做，以及暫不納入的方案與理由；連同課時、作業份量及跨週安排一起判斷。多路線盡量使用同一資料、問題、輸出與驗收，保留學生選擇，不要求每種方法都做一份作品。使用者已授權生成時，完成必要查核與方案判斷後繼續執行，不因此額外要求確認。
- 第9～11週為具體例子：自行建置RAG需理解資料處理、片段、Embedding、檢索與context；OpenAI File Search由平台承接部分流程，仍須理解資料品質、實際證據、引用、不足情境、成本與清理。應先比較並安排各週的共同基礎及路線差異，避免重演原教材漏掉File Search的情況。這是方法盤點與選擇原則，不表示所有主題都必須套用這兩種工具。
- 交付前再核對：主要可行方法是否遺漏、取捨理由是否明確、前後週是否銜接、不同路線的評量是否公平、官方查核與實測範圍是否如實標示。

## 第12週新增圖片理解與Vision課堂簡化版（2026-11-03）

- 依使用者要求另製第12週學生／教師Notebook與同名Markdown，各26格（15文字、11程式），標題各自起始文字格、最長程式格45行；新增week12/week12_vision_simple/雙版單檔App、README、實作方法比較與建議、固定需求與設定範本、兩張虛構英文收據／人工manifest，以及教師導讀、scripts/build_week12_simple.py、scripts/verify_week12_simple.py。原正式第12週、Claude參考與第9～11週未提交成果均保留。
- 先實踐新方法盤點原則：區分圖片傳輸（Base64／URL／Files ID）與任務處理（直接Vision／OCR／PDF／辨識後RAG／影像檢索），依官方文件比較先備、責任、成本、限制及跨週銜接。課堂主線為單張圖片Base64直接Vision；URL／file ID有不請求的完整content形狀，說明Files上傳、重用與清理，不混同第11週Vector Store。OCR、PDF、多模態RAG及其他平台只比較與延伸，不要求多套App或資源實作。
- 圖片→檢查→A的文字＋圖片content→問答或收據抽取→回應檢查→原圖核對。學生唯一程式TODO為build_image_content，B為正常與不足兩筆證據判讀；完整提供prepare_image、read_answer、Schema與read_receipt。雙版App各五函式、單檔約230行，只需移入同一A。抽取保留merchant／date／total的null與warnings、visible_text供回查，未知不補0或推算總額；格式通過及模型自產文字不能替代原圖證據。
- 本機驗證實際PNG／JPEG／WEBP／單張GIF、原檔2 MB／每邊2048像素；EXIF轉正、透明白底與新PNG不沿用原metadata，轉換後4 MB上限，不自動縮圖或裁切。預覽與API使用同一PNG，下載分開記原始與傳送SHA，不含圖片bytes／Base64／key；metadata移除不等於畫面匿名。正常圖日期2026-11-11、總額300；缺總額圖不得用品項反推，人工manifest不是模型成果。
- 沿用gpt-5.4-mini；官方現行detail有original，主線auto並提供high／low選擇，original僅說明適用情境。強調low不保證更省，記錄實際usage／當時計價。兩任務各一次有效提交最多1次Responses，API／安裝／Colab讀Secrets均預設關閉，max_retries=0／timeout=60／max_output_tokens=1200／store=False；無Files上傳、索引或第二次隱藏請求。A／輸入／缺key在付費前阻擋，拒答／未完成／空白／JSON／欄位失敗清舊答案；切任務／來源／API模式、清除、新提交也清舊結果，rerun與下載0次。
- 核心150分鐘＋休息10＋排障20；課後45～60分鐘沿同App選問答或收據抽取、換自製／合法無敏感圖，交Notebook、App、原圖、正常與不足兩筆紀錄、日期／數字與證據位置核對、一個錯誤／邊界的修正重測及README。最低要求固定、題目與設計開放，40／30／20／10評量一致；課堂B與作業兩筆可合用，不重複要求付費，換圖／detail選做／重跑按實際計次。無API先交功能與預期，真實欄明記未測，由教師安排共看。
- 公司既有Windows／CPython3.14.0、Streamlit1.60.0／OpenAI2.49.0／python-dotenv1.2.2／Pillow12.3.0／httpx0.28.1離線驗證通過：雙版JSON／ID／輸出／AST／先備獨立與順序／答案分離／App及Markdown對齊；真實四格式／動畫／EXIF／metadata／白底／損壞／超限、A還原與Schema型別缺值；真實SDK＋MockTransport三種傳輸形狀、0／1次請求、拒答／未完成／缺status／空白／JSON／欄位／429／逾時不重試；雙版AppTest預設關閉、移入A成功、兩任務與缺值、真正傳送圖與預覽SHA、替代上傳／狀態／清除舊下載。重建、連結、語法、TOML、原有339份檔案雜湊保留及git diff --check通過。
- requirements沿用課程1.63.0／2.49.0／1.2.3／12.3.0直接依賴，未另建固定版本環境；不將本機1.60.0結果稱為1.63.0、Cloud或Colab驗證。0次真實API，未上傳／建立／刪除平台資源，未測真實辨識／URL可取用／Files重用／OCR／PDF／影像檢索／繁中手寫／真人瀏覽器／試教，未安裝／升級套件、commit／push。課前須確認帳號、正常與不足圖片、usage與課時；第13週接Function Calling與Skill-like任務，本週無語音、圖片生成或自動操作截圖。

## 第11週新增RAG與File Search課堂簡化版（2026-11-03）

- 依使用者前述規畫另製第11週學生／教師Notebook與同名Markdown，各27格（18文字、9程式），標題各自起始文字格；新增week11/week11_rag_simple/雙版單檔App、README、設定範本、同第10週的活動TXT與問題、resources.py、教師導讀，以及scripts/build_week11_simple.py與scripts/verify_week11_simple.py。原第11週ChromaDB教材及Claude參考、第9、10週現有未提交成果均保留。
- 主線為檢索片段→context→生成→來源查核。自行建置沿用第10週普通list、同批Embedding與cosine；平台路線實作Responses的File Search，使用同一文件／問題作對照。學生只選一路、做同一個App，使用相同驗收與40／30／20／10評量；A只實作build_context，B查核同題證據與不足情境，API／工具結果檢查完整提供，不增加第二套專題或向量資料庫安裝。File Search中的A整理實際取回證據供人查，不控制平台內部context。
- 雙版App各五個函式；學生只移入Notebook同一A。預設真實API關閉，離線僅人工選前兩段作context預覽、不產生假答案。自行建置每題1次Embedding＋最多1次Responses，無證據本機回不足且標記未生成；File Search使用既有索引，每題1次Responses＋最多1次工具，以include取得實際結果，檢查completed、file_id、引用與非空答案。兩路不跨比相似度分數，肯定答案缺引用或來源不符不保存。
- File Search資源生命週期獨立於App：resources.py無參數0請求，--create建立專用store、上傳同TXT、附加後最多10次輪詢；逐步保存收到的ID、記錄來源SHA與狀態、阻擋重複建立、store設最後活動後1日過期。--cleanup只刪本機紀錄中的store與原始file，部分失敗保留待清理ID供重試，404視已不存在；不列舉帳號。過期、清畫面與store=False不等於刪原始檔；逾時未收到ID需平台核對。上傳／索引／輪詢／儲存與清理另計次數及費用。
- 輸入文件3000字元／8段／每段1000，問題300上限，超限拒絕；新提交、模式／API開關變更、清除與失敗清舊答案，rerun與下載0新請求。下載包含路線、模型、問題、文件SHA、參數、實際hits／context／sources／引用及答案，不存key或向量。App只讀completed且SHA一致的索引紀錄，不在rerun上傳文件或建索引。
- 核心150分鐘＋休息10＋排障20，課後45～60分鐘沿用同App換合法小文件，選一路完成三類問題、日期／數字與引用原文查核、一個錯誤或邊界的修正重測與README反思；File Search另記建立／清理結果，不交金鑰或真實資源ID。無API可交功能與限制，模型品質明記未測，由教師另安排實測。
- 公司既有Windows／CPython3.14.0、Streamlit1.60.0／OpenAI2.49.0／python-dotenv1.2.2／httpx0.28.1離線驗證通過：雙版結構／語法／先備獨立與順序／答案分離／Markdown與App對齊／同文件；A完整片段與來源；真實SDK＋MockTransport兩路0／1／2請求、拒答／未完成／空答案／錯來源與引用／429／逾時；資源逐步保存、輪詢上限、失敗與清理重試；雙版AppTest預設關閉、只移入A成功、預覽／狀態／SHA／工具結果與來源檢查、rerun0請求與失敗清舊結果。重建一致、連結及原有檔案SHA-256保留通過。
- requirements沿用課程1.63.0／2.49.0／1.2.3固定直接依賴，新目錄尚未另建固定環境驗證；不將本機1.60.0結果混稱1.63.0、Cloud或Colab。0次真實API，未上傳／建立索引／刪除平台資源、未測真實檢索及模型品質、真人瀏覽器或試教；未安裝／升級套件、commit／push。課前須核對模型權限、真實引用與不足題表現、索引完成及清理結果。

## 第10週補強函式參數說明（2026-11-09）

- 以第10週課堂簡化版為授課主線，同步學生／教師 Notebook、Markdown、雙版 App 註解、教師導讀及重建腳本。分別解釋向量參數、片段與向量的索引對應、必填與預設值、筆數上限與含等號的分數門檻、SDK 設定與批次 API 引數、滑桿初始值與步長。
- 雙版 Notebook 各29格，格 ID、輸出與 metadata 對照一致。兩份 Notebook 和兩支 App 的 Python AST 與修改前相同。Notebook 離線順序與先備、自測、排名邊界、重建一致、相對連結通過。既有環境的 Streamlit 安裝無法匯入完整 AppTest，本次未重跑 AppTest、HTTP 模擬、真實 API 或 Colab。

## 第10週新增Embedding與語意搜尋課堂簡化版（2026-11-03）

- 依使用者前述規畫另製第10週學生／教師Notebook與同名Markdown，各29格（18文字、11程式），標題各自起始文字格；新增week10/week10_semantic_search_simple/雙版App、README、需求與安全設定範本、活動文字／問題清單，以及教師導讀、scripts/build_week10_simple.py與scripts/verify_week10_simple.py。原第10週及Claude參考、先前第9週未提交成果、第11週保留。
- 主線為已確認片段→同模型文件／問題向量→cosine→附來源排名→原文證據。只保留A計分／來源複製／門檻／排序／top_k實作，B為同資料原句／改寫／文件外問題與兩組參數觀察；cosine與人工規則完整提供。App四函式、學生只移入同一A，不重寫reader、切塊或第二個App；貼第9週文字以空白行分段，不宣稱匯入第9週JSON。
- 離線為人工4組關鍵字計數，明說非語意Embedding；不混用或跨模式比較分數。真實使用embeddings.create，預設關閉；Notebook教師固定3段＋3問題合批1次，學生App三種新問題各1次規畫共3次，重跑另計；滑桿只對已存向量重排0次。為課堂直線流程，App每次新提交重算文件＋問題，明說正式服務應保存文件向量。本週無Responses生成、無File Search或向量資料庫安裝；第11週尚待另製simplified兩路對照。
- 本機6000字元／12段／每段1000、問題300上限，超限拒絕；start/end回查標準化換行後貼入文字。A未完成／缺key／輸入失敗0請求；max_retries=0、timeout=60，同批同模型依index還原順序，檢查筆數／維度／有限數字／非零後才保存；模式切換／清除／失敗清舊結果。下載保留模式、模型、問題、原文、參數與hits，不含key或整批向量。
- 核心150分鐘＋休息10＋排障20，課後45～60分鐘沿用同App換合法小文件、三類問題與兩組參數、兩份搜尋紀錄、一個不足情境與一個錯誤／邊界、日期或數字核對與README反思；最低要求固定、題目自由，不加第二套作品。無API先交功能與限制，真語意欄未測，教師另安排共看實測，不用假結果補齊。
- 公司既有Windows／CPython3.14.0、Streamlit1.60.0／OpenAI2.49.0／python-dotenv1.2.2／httpx0.28.1完整離線驗證通過：雙版JSON／ID／輸出／AST／章節／先備獨立與順序／答案分離／Markdown與App對齊，排名邊界與來源保留，真實SDK＋MockTransport的0或1次合批、index重排、回應檢查／缺key／429／逾時不重試；AppTest只移入A成功、滑桿／rerun無新請求、輸入限制、來源位置與失敗清舊結果；重建、連結及原有已追蹤檔案SHA-256保留通過。
- requirements沿用課程1.63.0／2.49.0／1.2.3固定直接依賴，新目錄尚未另建固定環境驗證；不將本機1.60.0結果混稱1.63.0、Cloud或Colab。0次真實API，未測真實語意品質、真人瀏覽器、伺服器、Colab、Cloud、其他平台或試教；未安裝／升級套件、commit／push。課前須驗證模型權限、實際排名與時間。

## 第9週調整為RAG前處理準備：A清理與B片段觀察（2026-11-03）

- 依使用者確認的第9～11週規畫，先修訂第9週現有課堂簡化版，保留原版與Claude參考。學生A仍完成清理；B改為完整提供chunk_text與固定中文比較格，不再要求手寫切塊迴圈。學生記兩組參數的片段數、交界、重複內容與支持答案的原文；教師判讀只放教師版。雙版仍各40格（26文字、14程式），原ID與順序保留。
- 新主線為資料品質、檢索單位、片段與來源；說明CSV整列可作為單位，固定字元切塊是觀察示範。補自行建置與OpenAI File Search兩條流程，依官方文件確認平台可自動切塊／向量化／索引；本週不建立平台資源、不做向量搜尋，也不保證CSV可直接上傳。第10、11週尚無simple／File Search教材，本次不修改，後續規畫不寫成已完成。
- 同步兩份Notebook／Markdown、學生與教師App、README、範例操作說明、教師導讀、build_week09_simple.py與verify_week09_simple.py。學生App只需移入A清理；完整reader／切塊／UI已提供。保留sample.csv的6筆5欄與sample.xxx直接開檔方式，並把昨日僅改Notebook的路徑決定同步回重建來源，避免覆蓋。
- 核心150分鐘＋休息10＋排障20；課後45～60分鐘沿用同一App換文件、固定size比較兩個overlap、兩份JSON、一個問題的來源證據、日期／數字核對及一個錯誤／邊界。不加第二套App、第三套切法、API或部署；40／30／20／10改對應讀取清理、比較來源、錯誤修正、可重現反思。
- 公司現有Windows／CPython3.14.0、Streamlit1.60.0／pypdf6.18.1／python-docx1.2.0／OpenAI2.49.0／python-dotenv1.2.2完成完整離線驗證：雙版JSON／ID／輸出／AST／獨立先備與順序、A答案分離／共同完整B、實際CSV／PDF／DOCX讀取、固定比較與來源切片、App只移入A成功、reader邊界、AppTest狀態與失敗清舊下載、假SDK分流、重建一致與相對連結通過。原第9週23份檔案保留；不將此舊環境的結果稱為1.63.0環境驗證。
- 0次真實API，未測真人瀏覽器、Colab、Cloud、其他平台、真實檢索品質或試教，未安裝／升級套件、commit或push。使用者既有修改與Word暫存鎖定檔保留。後續第10、11週應另製simple版，不直接覆蓋原正式教材。

## 第9週CSV短例改為直接讀檔（2026-11-02，公司，歷史快照；現行開檔方式以上節為準）

- 依使用者澄清，第9週課堂簡化版學生／教師Notebook第10格只用open＋csv.DictReader讀取`sample_tata/sample.csv`並逐列顯示，使用utf-8-sig與newline=""；移除exists分支與assert。CSV已直接提供，不在教材或重建腳本產檔；以week09為目前工作目錄，Colab需上傳對應檔案。
- 依追加要求，CSV擴充為6筆虛構活動，含活動／日期／時間／地點／名額5欄，保留引號內逗號的觀察。同步雙版Markdown、重建來源、範例README、教師導讀及驗證腳本暫存工作目錄的CSV準備。雙版仍各40格，ID／順序不變，僅CSV相關3格改動；學生A/B、原版及App保留。
- 公司既有Windows／Python3.14.0環境執行CSV實際讀檔與雙版Notebook／重建檢查；0次真實API，未測真人瀏覽器、Colab、Cloud或試教；未commit／push。

## 第8週Pydantic串流對照範例（2026-11-01，在家）

- 依使用者要求新增 `week08/week08_midterm_simple_pydantic_streaming_teacher/` 完整教師範例與設定範本、README，原非串流版及學生起點保留。沿用相同任務、instructions、ProjectResult三欄及標籤；只將parse流程改為responses.stream(text_format=ProjectResult)與get_final_response。
- 生成時以st.empty/code逐段更新原始JSON預覽，完成後移除預覽、驗證並以原畫面逐欄呈現；未加入部分JSON解析器，個別欄位並非各自逐字更新。預設API關閉、有效提交最多1次、6000字元、無重試、60秒網路等待、store=False與失敗清舊結果保留。此為選讀，不改最低要求。
- `scripts/verify_week08_streaming.py` 使用假SDK與真實Pydantic／Streamlit AppTest驗證：離線0請求、成功、rerun、清除、拒答、未完成、中斷、空白、型別失敗與串流收尾通過。使用本機暫存隔離Python3.13.7／Streamlit1.63.0／OpenAI2.49.0／Pydantic2.14.1／python-dotenv1.2.3；非原課程Python3.14環境，不混稱。未使用真實金鑰或API，未驗證真實SSE、真人瀏覽器、Cloud、Colab或試教，未commit／push。

## 第9週課堂簡化版與學生練習／作業（2026-10-28）

- 依使用者「依照先前原則修改第9週，留意學生練習或回家作業」要求，另存 `week09/生成式AI應用開發_第09週_文件處理與資料前處理_課堂簡化版_學生版.ipynb`／教師版及同名Markdown、`week09/week09_document_simple/`學生／教師App與README、固定需求、TXT／CSV範例及`第09週_課堂簡化版_教師導讀與修訂紀錄.md`。原第9週23份檔案（原36格雙版、原App與Claude比較參考）SHA-256與工作前一致。後續授課修訂在簡化版接續，不自動改第10週。
- 雙版各40格（26文字、14程式），標題各自起始文字格。採bytes→str與各格式獨立短例，再以A引導清理、B獨立固定長度切塊→JSON與App整合；每格明列必要先備。PDF／DOCX短例沒有實際檔案時只提示未測，不能以示意文字冒充抽取成果。App只有三個函式與直接UI流程，學生沿用Notebook同一A/B實作，不再重寫reader或第二套App；教師答案標記對應TODO。
- 核心150分鐘＋休息10分鐘＋排障20分鐘。A／B必做，段落優先與AI摘要選做。回家作業45～60分鐘沿用課堂App換一份合法無敏感資料文件，固定size比較兩個overlap、兩份可回查JSON、一個錯誤／邊界與處理、一個日期／數字原文核對及README反思；題目與文件開放，最低驗收固定，不再增加第三個主實作、API或部署要求。沿用學生整學期Repo及既有Google表單登記，不另交每週資料夾連結。
- 新版chunk保留切片原樣，保證text對應cleaned_text[start:end]；Word依本文段落與表格交錯順序讀取。CSV用內建csv、保留欄名與引號，拒絕空／重複欄名與多缺欄；UTF-8-SIG／CP950由使用者選擇，不忽略錯誤。App限制1MB、PDF50頁、CSV200列、清理後20000字元，超限拒絕不暗截斷；表單提交先清舊結果，全部成功才保存與下載。App全程離線0次API；選做Notebook摘要預設False、有效執行最多1次，max_retries=0／timeout=60／store=False、6000字元上限，先拒答／完成／非空檢查再保存；每次執行先清舊摘要。
- 第10週現有App仍重新讀原文件，沒有匯入本週JSON的功能；保留原文件，本週JSON只提供可回查資料及Notebook手動銜接，不將下載視為Embedding／搜尋完成。本次未修改第8週或第10週教學內容，保留開始前及工作期間其他工作的變動。
- 重建來源`scripts/build_week09_simple.py`，驗證`scripts/verify_week09_simple.py`。獨立Windows CPython3.14.0環境安裝Streamlit1.63.0／pypdf6.18.1／python-docx1.2.0與選做OpenAI2.49.0／python-dotenv1.2.3，pip check通過。雙版JSON／ID／清空輸出／AST／章節分格／先備獨立與順序執行／配對／學生答案分離、App與Notebook A/B、Markdown原碼、重建及本機連結通過；真實reader套件的文字PDF／空白頁／加密／超頁／損壞、交錯DOCX與CSV／編碼邊界、AppTest替代上傳／下載／狀態／失敗清舊結果、移入A/B成功與假SDK分流通過。既有1.60.0環境亦做過主要離線檢查；不混稱兩環境的套件版本。
- 未呼叫真實API、啟動伺服器、真人瀏覽器操作、實際掃描OCR／繁中複雜PDF版面、Colab、Cloud、macOS／Linux或150分鐘試教；英文文字PDF與空白PDF測試資料不能冒充上述證據。未commit／push。課前依導讀以合法實際文件確認抽取品質、畫面與課堂／作業時間。

## 第8週新增Pydantic學生起點與教師範例（2026-10-28）

- 依使用者明確要求保留現有JSON Schema版，新增 `week08/week08_midterm_simple_pydantic_starter/` 與 `week08/week08_midterm_simple_pydantic_teacher/`，各含app.py、README、requirements、.env.example、.gitignore及Secrets範例。原兩個JSON Schema簡化專案、原版教材、Claude參考與verify_week08_simple.py均保留原檔。
- 新增 `week08/第08週_課堂簡化版_JSON_Schema與Pydantic對照.md`；同步目前授課說明書、設計與驗收紀錄、教師導讀及第7／8週Python3.14指南。第8週現在提供兩種等價起點，學生擇一或自行實作，沿用相同最低成果、測試紀錄與rubric，不要求完成兩版、不因選版增減分。僅調整第8週與共用環境補充，未修改第9週以後。
- 兩份教師摘要器使用相同APP_TITLE／instructions／原文輸入／title、summary、key_points／標籤。Pydantic採ProjectResult＋ConfigDict(extra="forbid",strict=True)、responses.parse(text_format=ProjectResult)、output_parsed與model_dump；SDK產生strict JSON Schema及驗證型別，短check_result只補查非空文字。全部欄位必填、空清單合法；SDK可能在parse內先拋ValidationError，取得回應後仍查拒答／completed／非空／解析物件，成功才保存原文＋dict。
- 新學生版A／B／C保留個人設計自由，ProjectResult未填教師欄位，未完成在請求前停止；教師完成答案附對應提醒。皆維持兩個短函式與一個規格類別，沒有共用執行模組或額外API。保留6000字元、預設關閉、每次有效提交最多1次、max_retries=0／timeout=60／store=False、rerun保存及失敗／切換／清除時清舊結果。教師選一版示範1次；學生正常與資訊不足各1次共2次，額外重測另計。
- 新requirements直接明列Pydantic2.14.1，與原Windows完整快照一致，其他固定直接依賴不變。沿用既有Windows／CPython3.14.0獨立環境，確認Streamlit1.63.0／OpenAI2.49.0／Pydantic2.14.1／python-dotenv1.2.3與pip check通過；本次沒有重新安裝、升級或修改任何原環境／快照。
- 新增scripts/verify_week08_pydantic.py，真實SDK＋httpx.MockTransport測試完全離線：四份App使用相同成功／失敗資料，驗證契約與畫面一致、strict Schema序列化／Pydantic解析、零請求啟動與設計阻擋、缺金鑰、拒答／未完成／failed／缺status／空回應／JSON／欄位／型別／空白、空清單、rerun／清除／模式／失敗清舊結果、逾時／429不重試；另查缺解析物件、學生自訂兩欄與模型設計限制。新舊兩支驗證全部通過，使用可寫暫存目錄；原驗證先載入Streamlit設定以避開其清空環境後的使用者目錄問題，原腳本未改。
- Python語法、UTF-8、TOML、文件連結、原檔SHA-256保留與git diff --check通過。未執行真實API、真人瀏覽器、Cloud、Colab、其他平台安裝或課堂試教；沒有commit／push／遠端寫入。離線驗證不代表模型品質或已部署。

## Git通用教材補強部署與缺少套件排查（2026-10-28）

- 使用者在Cloud遇到ModuleNotFoundError／dotenv匯入失敗後要求修改Git教材部署部分。更新既有 `week07/生成式AI應用開發_第07週_Git實作教材_學期共用Repo版.md` 第9節、常見問題及部署確認項目，保留第7週起通用定位、Google表單登記自己的Repo及每週不另交資料夾連結的規則；原Git教材與教學程式未改。
- 9-1新增套件清單位置圖，說明入口同層優先、否則Repo根目錄，不逐層搜尋中間資料夾；保留將當週清單複製到根目錄的路徑範例，明訂已有清單先比較，不逐週覆蓋。清單版本沿用當週教材，不新增全學期固定版本。補上本機安裝不會替Cloud安裝，以及匯入dotenv對應安裝python-dotenv。
- 9-2補部署分支上入口與清單已Push的網頁確認；9-4補首次部署Advanced settings→Secrets與已部署Settings→Secrets、TOML英文直雙引號、OPENAI_API_KEY正確名稱、頂層設定及os.getenv可沿用，真實設定不提交。9-5分開說明Push後查看安裝／執行log與必要時Reboot，重新啟動不能代替修正清單。
- 9-6以完整log的No module named 'dotenv'作為排障例子，依序查Repo／分支／入口、實際採用的清單、python-dotenv、清單位置、Commit／Push與重新安裝結果；區分缺套件與Secrets設定錯誤，不解說特定當週App功能。
- 已查核官方套件、Secrets、App設定及管理文件；通用定位／表單規則、UTF-8、10組圍欄、12個連結、45組色彩標記、2段PowerShell語法與TOML解析檢查通過，git diff --check通過。259份非目標檔案SHA-256與工作前一致。本次僅改新版Git講義及本檔，未修改Repo根目錄套件清單、遠端Repo或Cloud設定，未安裝套件、呼叫API、真人預覽、實際部署或試教，未commit／push。

## Git教材改採Google表單登記Repo（2026-10-28）

- 使用者將另外提供Google表單讓學生填GitHub Repo連結，不要求每週繳交資料夾連結。更新 `week07/生成式AI應用開發_第07週_Git實作教材_學期共用Repo版.md`：首次建立後透過老師表單登記自己的Repo首頁網址，整學期沿用；網址變更時依公告更新登記。表單連結由老師另外公告，未杜撰網址，也未建立或操作Google表單。
- 同步導言、流程圖、Repo用途、前置確認、3-4登記步驟、6-3 README與進度說明、部署網址提供方式及每週確認清單。移除每週資料夾繳交URL與要求，改為老師由表單登記的Repo查各週資料夾與提交紀錄；每週仍依公告進度／期限完成實作、更新README、Commit／Push並到GitHub確認。根目錄作業索引保留為方便檢視，不是另交連結。
- 保留第7週起通用定位、來源Repo下載與自己的Repo實作分工、紅藍綠配色、當週README規格及部署共通操作。文件UTF-8、8組圍欄、38組配色標記、登記規則與舊繳交要求移除檢查通過；前後比對PowerShell／TOML／gitignore區塊完全相同，git diff --check通過。258份非目標檔案SHA-256與工作前一致。本次只改新版Git教材及本檔，未操作遠端Repo、表單、API、部署或試教，未commit／push。

## Git教材改為第7週起通用指南（2026-10-28）

- 使用者要求Git教材供第7週以後通用，第7週僅作例子，不講特定當週教材細節。重整既有 `week07/生成式AI應用開發_第07週_Git實作教材_學期共用Repo版.md`，標題改為「Git 與 GitHub 實作教材｜第 7 週起通用」，沿用檔名以保留既有引用；原始Git教材與所有教學程式未改。
- 主線改為整學期共用Repo、首次建立／Clone、每次Fetch／Pull、每週下載教材ZIP與複製、忽略規則、教材起點與自己的實作Commit、README與繳交、跨電腦同步、補發更新、通用部署及繳交清單。移除第7週A／B／C驗收、七份範例功能、固定Python／套件版本、API請求次數及第8週專題細節，改由當週README與老師公告提供要求。
- 第7週僅示範來源week07→自己Repo的week07-streamlit-app、提交訊息、繳交連結與入口 `student/01_inputs.py`；明訂後續週次替換資料夾與入口，不要求所有週次使用相同檔名或student結構。部署保留入口／requirements查找、根目錄啟動、Secrets與更新等共通操作，不解說範例的應用功能。
- 唯讀核對來源 `shuochenghu/115_1_GenAI-App-Development-Student` 已為Public、預設分支main；講義同步採公開下載流程，移除學生須先取得教材Repo權限的前置要求，未變更遠端內容或權限。保留學生自己作業Repo若為Private時需讓老師可檢視的說明。
- 保留紅／藍／綠色彩規則與預覽提示；35組色彩標記、8組圍欄、9個連結、2段PowerShell語法、範例入口存在與忽略規則保留檢查通過，git diff --check通過。258份非目標檔案SHA-256與工作前一致。本次只改新版Git講義與本檔，未安裝套件、呼叫API、操作學生帳號、真人預覽、部署或試教，未commit／push；前次未提交的來源／配色修改已整合保留。

## 第7週Git教材來源Repo與文字配色（2026-10-28）

- 使用者指定學生教材改由 `https://github.com/shuochenghu/115_1_GenAI-App-Development-Student.git` 下載，並要求Git教材文字加上顏色。更新既有 `week07/生成式AI應用開發_第07週_Git實作教材_學期共用Repo版.md`，原Git教材與程式均保留。
- 經GitHub連接工具唯讀核對：來源預設分支main，實際教材位於 `week07/`，含七份 `student/` 程式、requirements、.env.example、sample_data與.streamlit資料夾。5-2改為老師教材來源Repo下載ZIP→解壓縮於作業Repo外→只複製week07到自己的 `115_1_GenAI-APP-Development` →將複製後的資料夾命名為 `week07-streamlit-app/`。自己的作業Repo仍用Clone／Pull、Commit／Push與部署；不向老師來源Push，也不整包覆蓋學生Repo根目錄。
- 同步流程圖、前置確認、4-2的Clone／ZIP區分、5-1路徑、後續週次、404排查及教師發放檢核。核對當時來源Repo為Private；教材以條件式提醒學生先取得存取權限，未變更遠端內容、可見性或學生權限。未實際下載ZIP或使用學生帳號演練。
- 沿用第6／7週配色：紅色粗體#C62828標重要觀念與限制、藍色#1565C0標操作提示、綠色#2E7D32標預期觀察與完成證據。首頁加色彩圖例與VS Code預覽提示；部分平台可能移除HTML顏色，仍保留粗體與文字標籤。
- 已核對39組色彩標記配對、UTF-8、3個本機相對連結與PowerShell語法；與上色前逐項比較，程式圍欄／行內程式碼／標題／網址與原文字（除新增圖例與閱讀提示）一致。258份非目標檔案SHA-256與工作前一致，git diff --check通過。本次僅修改新版Git講義與本檔，未執行真實API、真人預覽、部署或試教，未commit／push。

## 第7週初學者Streamlit用途註解（2026-10-28）

- 使用者說明第7週是第一次教Streamlit，要求在程式中用到st.xxx之處註解用途。於目前授課的 `week07/week07_streamlit_simple/student/` 與 `teacher/` 各7份範例補上繁體中文說明，涵蓋st別名、20種函式的顯示／回傳／提交／串流行為，以及sidebar容器與session_state保存空間；134處直接st函式呼叫均有就近用途註解。重複使用時依當下顯示的原文、歷史、問題或回答說明，整併既有重複註解。
- 就近說明按鈕只在點擊當次為True、表單批次送出、輸入框回傳值、提示本身不停止流程、JSON顯示不等於Schema驗證、聊天容器不自動保存前文、全為文字的write_stream回傳串接字串，以及分頁預設各區程式皆執行。學生A／B／C TODO與教師答案分工保留，沒有提供新的學生答案、函式、跨檔依賴或API行為。
- 同步兩份40-cell Notebook與Markdown、README、教師導讀及 `scripts/build_week07_simple.py`。14份App AST逐一與本次修改前相同；將Notebook程式來源換成AST摘要後整份比對相同，文字格／色彩／標題分格／ID／metadata與輸出狀態均未改。
- 既有專案環境Streamlit1.60.0／OpenAI2.49.0／python-dotenv1.2.2通過完整verify_week07_simple.py：JSON／ID／來源與Markdown對齊、14份離線AppTest、假SDK成功／失敗／狀態／串流與替代上傳物件檢查；另檢查134處函式註解覆蓋與git diff --check。238份非本次目標檔案SHA-256與工作前一致，包括原教材、其他週次與上個請求新增的Git學期共用Repo講義。
- 未安裝或升級套件，未重測固定1.63.0獨立環境、真實API、真人瀏覽器、Cloud、Colab或試教，未commit／push。前一請求尚未提交的Git教材與專案紀錄保留；這次未製作學生發放包，也未改原整合App或其他週次。

## 第7週Git實作教材：學期共用Repo新版（2026-10-28）

- 依使用者確認的流程，另存 `week07/生成式AI應用開發_第07週_Git實作教材_學期共用Repo版.md`；原Git教材保留。每位學生在自己的GitHub建立 `115_1_GenAI-APP-Development`，教室先Clone自己的Repo（既有副本先Fetch／Pull），再複製老師發放的 `week07-streamlit-app/`，保存教材起點後進行Streamlit講解與student的A／B／C TODO，完成後Commit／Push並繳交當週資料夾連結。
- 新版補上根目錄.gitignore（涵蓋各週金鑰／虛擬環境且保留範例設定）、每週本機環境、TODO完成條件、README實測紀錄、跨電腦同步、補發教材避免覆蓋作業、共用電腦帳號與本機私密設定處理；未另寫Chat Completions App，未提供學生TODO答案。
- 部署列為延伸，沿用第8週簡化版部署選做。以 `week07-streamlit-app/student/03_form_ai.py` 為入口，明訂Cloud查找入口同層或Repo根目錄套件清單，中間一層requirements不會自動採用；初期複製第7週清單至學生Repo根目錄，已有檔案先比較，不逐週覆蓋。補上從Repo根目錄啟動、Python版本另驗、平台Secrets、Private Repo授權、Push後實際確認及公開App API開關不等於存取控制。
- 附教師發放前檢核，明確區分備課來源 `week07/week07_streamlit_simple/` 與學生端發放名稱。本次僅新增Git講義與同步本檔；學生教材包尚未產出，既有README／Notebook／程式檔頭／重建腳本與其他週次未改。正式發放前仍須整理學生端路徑、相對連結與不含教師答案的教材包。
- 已核對官方GitHub Desktop與Streamlit部署文件；新版UTF-8／9組命令與資料圍欄／4個本機連結／7份範例路徑／第7、8週套件版本一致，4段PowerShell語法檢查通過。暫存Repo實測14個應忽略路徑與8個應保留路徑通過；原Git教材SHA-256與修改前一致，檔案空白與git diff --check通過。未安裝套件、呼叫真實API、操作學生帳號、真人瀏覽器、Community Cloud或課堂試教，未commit／push。

## 第8週詳細註解與教學格式長期規則（2026-10-27）

- 依使用者要求，第8週課堂簡化版學生起點與教師摘要器app.py沿用第7週格式：檔頭用途／教學重點／啟動／模式與請求數、編號分段、適當空行與長參數／Schema拆行；說明設計→設定與驗證函式→狀態→表單→檢查與API→成功保存→顯示。學生A／B／C保持個人設計自由，教師答案旁標記學生TODO對應提醒。
- 兩版AST逐一與本次修改前對照完全相同，仍各兩個函式；字串、Schema、API參數、預設關閉與狀態行為不變。同步兩個README與第8週教師導讀；原第8週教材與第7週剛完成註解版保留。既有verify_week08_simple.py僅調整教師TODO判定，允許已完成答案的對應提醒，不接受未完成骨架。
- 使用者明確要求將原則加入記憶與skill：本檔「講義製作原則」下新增「教學程式註解與排版原則（2026-10-27）」供後續教材預設沿用；skills/course-material-authoring/SKILL.md加入精簡執行指引與第7／8週範例連結，skill名稱、觸發與其他設定不變。同步保存使用者長期記憶註記，範圍為本課程後續教學程式。
- 既有Python3.14.0／Streamlit1.60.0／OpenAI2.49.0／python-dotenv1.2.2通過AST／兩函式／答案分離、完整AppTest與假SDK、UTF-8／相對連結及git diff --check；system Python執行skill-creator quick_validate通過。AppTest使用工作區內可寫暫存目錄重跑，排除沙箱系統暫存權限錯誤。未安裝套件、未重測1.63.0獨立環境、真實API、瀏覽器、部署或試教，未commit或push。

## 第7週範例詳細註解與排版（2026-10-27）

- 依使用者提供的 `D:/test/115_GAI_APP/week07/week07_streamlit_simple/teacher/06_file.py` 作為格式參考，在本專案 `week07/week07_streamlit_simple/teacher/` 與 `student/` 共14份範例加入檔頭教學重點、各自啟動命令、模式／請求數、編號分段與適當空行；較長API參數、Schema與事件清單拆行。只讀取參考檔，未修改D槽版本。
- 註解說明輸入／觸發／狀態／處理／檢查／保存／顯示的關係，尤其是rerun、前文送入API、離線成果界線、完成才保存、失敗不沿用舊結果，以及檔案的大小／編碼／字元檢查與換檔比對。學生A／B／C TODO保留；教師版B／C有對應提醒，沒有增加函式、跨檔依賴或新功能。
- 同步雙版Notebook／Markdown、教師導讀及 `scripts/build_week07_simple.py`。14份App與工作前AST完全相同（含原字串與API參數）；雙版仍各40格，原文字格、色彩、cell IDs、標題分格與metadata完全相同。既有驗證腳本改以AST判斷真正答案差異，排除檔頭teacher／student啟動命令與教師提醒，語意差異仍只有01／02／03。
- 使用既有專案環境Streamlit1.60.0／OpenAI2.49.0／python-dotenv1.2.2通過語法、Notebook／Markdown／配套原碼對齊、完整14份AppTest及假SDK驗證與git diff --check。未安裝／升級套件，未重測10月23日獨立1.63.0固定環境、真實API、真人瀏覽器、上傳選檔、Cloud或試教。
- 開始時既有第7／8週Python3.14環境同步與第8週簡化版等未提交工作均保留；逐檔SHA-256核對確認其他檔案、README／requirements與第8週新增教材均未改。本次未commit、push或操作遠端。

## 第7、8週Python3.14本機基準同步（2026-10-23）

- 依使用者要求更新目前授課的第7／8週課堂簡化版；原第7週整合教材／App、原第8週說明書／starter／教師App、Claude參考及原3.12環境指南／快照保留。沒有修改其他週次或全課程版本基準。
- Windows x86_64新建CPython3.14.0獨立環境，實際安裝原固定組合Streamlit1.63.0／OpenAI2.49.0／python-dotenv1.2.3，pip check通過；新增environments/week07-week08-windows-py314.txt完整50套件快照與docs/第07_08週_Python314環境指南.md。不升級使用者原系統或專案.venv（既有1.60.0／1.2.2仍保留）。
- 同步第7週雙版Notebook／Markdown、README、requirements註解、教師導讀與build_week07_simple.py；第8週新版說明書、兩個README／requirements註解與教師導讀。新增3.14建立命令、VS Code解譯器／終端機路徑核對、舊.venv另建原則、完整快照constraints用法；雲端版本與部署實測分開，不全域替換舊Cloud3.12要求。
- 在新固定組合通過第7週完整靜態／重建一致、14份AppTest與假SDK；第8週學生／教師AppTest與假SDK完整驗證。教學App程式、學生TODO、所有第7週code cells與cell IDs逐一對照未變；只修改環境文件與驗證輸出的範圍文字。
- 已檢查UTF-8、相對文件連結、程式語法與原教材保留。未測真實API、真人瀏覽器、網路串流、Cloud、Colab、macOS／Linux或課堂時長；未commit／push，沒有假稱已部署。

## 第8週課堂簡化版：固定最低要求、開放題目與設計（2026-10-23）

- 依使用者明確要求另存第8週修訂教材，原專題說明書、內容規劃、starter、教師摘要器及Claude參考保留比較。新增課堂簡化版專題說明書、設計與驗收紀錄、教師導讀，配套為 week08/week08_midterm_simple_starter/ 與 week08/week08_midterm_simple_teacher/；另有 scripts/verify_week08_simple.py。
- 明訂個人專題採「最低成果固定、題目與設計開放」；starter可選、自行實作同標準驗收，不強制函式或欄位名稱。學生A/B/C為任務定位、自己的Schema與介面設計，不能只改教師摘要器名稱繳交。保留真Structured Outputs、GitHub／README／3～5分鐘Demo與原rubric比例；增加正常／資訊不足實際輸出、逐欄人工核對與簡短AI協助紀錄。
- 學生程式142行、教師程式151行，各2個短函式；主線直接展開輸入→規格→API→檢查→保存→顯示。本起點僅支援string／array of string，其他型別可自訂但須同步驗證。檔案與串流移為選做，回查第7週完整範例。課堂150分鐘核心＋10分鐘休息＋20分鐘彈性排障。
- API預設關閉、每次有效提交最多1次、max_retries=0、timeout=60、store=False；教師示範規劃1次，學生正常與資訊不足各1次共2次，額外重測另計。離線只檢查輸入與基本設計，不產生假摘要冒充成果。成功需completed／非空／JSON／欄位型別通過；保存原文與結果，錯誤獨立，模式切換或新提交失敗清舊結果。
- 已用既有Python3.14.0／Streamlit1.60.0／OpenAI2.49.0／python-dotenv1.2.2通過AST／版本分工、AppTest零請求啟動、離線／缺金鑰／未完成設計阻擋、假SDK參數、拒答／未完成／failed／缺status／空回應／JSON與欄位失敗、空清單、rerun保存、清除／模式切換與失敗清舊結果、Schema前置阻擋。原第6～9週與skill檔案109份SHA-256對照工作前相同。目標requirements沿用Python3.12／Streamlit1.63.0／OpenAI2.49.0／python-dotenv1.2.3，未重新安裝。
- 未執行真實API、真人瀏覽器、Cloud部署、Colab、目標環境安裝或150分鐘試教；沿用模型名稱不代表帳號可用。課前須驗證模型／網路、實際輸出與時間。未commit／push／遠端同步。已在授權範圍核對Git狀態：只有本次16份新檔與PROJECT_MEMORY.md修改，git diff --check通過；原檔保存另以109份SHA-256比較確認。

## 第7週簡化版文字格上色（2026-10-21）

- 依使用者要求，第7週課堂簡化版學生／教師Notebook的text cells沿用第6週配色：重要觀念、必須說明的限制與易錯處固定紅色粗體；前置需求／操作提示標籤用藍色，預期觀察標籤用綠色；首頁附色彩提示。以行內HTML font標示rerun／狀態、畫面歷史與模型前文、完成才保存、離線／真實成果及API觸發等重點。
- 同步同名Markdown、教師導讀與 `scripts/build_week07_simple.py`。雙版仍各40格（33文字、7程式），標題層級與分格、cell IDs、全部code cells與學生TODO逐一比對不變；去除色彩標記與首頁新增提示後，原文字內容一致。第5／6週、原第7週教材及配套App／設定／README等檔案SHA-256均與本次修改前相同。
- 已通過雙版JSON／重建來源一致、唯一ID／標題分格、HTML標記配對、命令圍欄與行內程式碼未混入色彩標記、Python AST／清空輸出、Notebook／Markdown／配套原碼對齊及git diff --check。因程式完全相同，本次未重跑AppTest／假SDK；未執行真實API、Colab／真人瀏覽器顯色、目標環境安裝、部署或試教。未commit或push。

## 第6週簡化版教師TODO對應提醒（2026-10-21）

- 依使用者要求，只在教師版code cells加入註解提示：G1／G2、A1、A2、B1、C1參考答案旁標明「教師提醒（學生TODO…）」及學生要完成的內容；A5學生版原有TODO預檢註解，教師版補充此格沒有新增填空、執行前三題須確認A1／A2完成。共六格註解調整，雙版仍各90格，教師版程式含註解541行。
- 同步教師版Notebook／Markdown、教師導讀、重建來源與既有驗證腳本的雙版差異清單。學生版Notebook與Markdown逐檔SHA-256對照本次修改前完全相同；教師版只有上述code cells註解不同，文字格、cell IDs與程式執行語法樹不變。
- 既有靜態／本機Pydantic／假SDK完整檢查與git diff --check通過。未執行安裝格、真實API、Colab／瀏覽器或試教；沒有commit或push。前次上色修改保留。

## 第6週簡化版文字格上色（2026-10-21）

- 依使用者要求，學生／教師課堂簡化版Notebook的text cells同步上色：重要觀念、須特別說明的限制與易錯處固定紅色粗體；前置需求／操作提示標籤用藍色，預期結果標籤用綠色。首頁新增色彩提示。包含required／nullable、格式與事實正確性、Pydantic Optional與strict、離線與真實成果界線等重點。
- 同步同名Markdown、教師導讀與 `scripts/build_week06_simple.py`，使用行內HTML font標記；標題保持原Markdown層級並各自起始文字格。雙版仍各90格（64文字、26程式），對照修改前的cell IDs、所有code cells（含metadata／TODO）、標題與去除色彩標記後的原文均完全相同，僅多首頁色彩提示。原150分鐘版與其他週次未改。
- 已通過HTML標記配對／行內程式碼未混入色彩標記、既有完整離線／本機Pydantic／假SDK檢查、Markdown與Notebook對齊及git diff --check。未執行真實API、安裝格、Colab／真人瀏覽器色彩檢查或試教；閱讀器的HTML支援可能不同，不將靜態檢查當作實際顯示驗證。
- 本次開始基準main／HEAD `a09c542`，工作目錄原為乾淨；未commit、push或操作遠端。

## 第7週課堂簡化版（2026-10-19，另存教材）

- 依使用者「另外製作簡化版教材，保留原教材」，新增 `week07/生成式AI應用開發_第07週_Streamlit_Web_App_課堂簡化版_學生版.ipynb`／教師版與同名Markdown、`第07週_課堂簡化版_教師導讀與修訂紀錄.md`，配套為 `week07/week07_streamlit_simple/`。原第7週雙版、Git補充、原App及Claude參考檔案保留。
- 雙版各40格（33 Markdown、7 code），所有標題各自起始文字格；Notebook是閱讀講義，App不在Colab／Notebook直接執行。配套student／teacher各7份完整獨立.py，不互相import，不需剪貼code cells：01輸入／按鈕、02rerun／state、03表單活動Structured Outputs、04非串流聊天、05完整串流對照、06文字檔預覽／選用摘要、07側欄／分頁。教師版各11–72行，只有串流版有一個generator，不先建立通用helper呼叫鏈。
- A/B/C只修改標題、歸零、活動名稱／未知負責人顯示，其他API／驗證／history／串流／檔案處理完整提供；學生與教師只有這三個程式格不同。03沿用第6週五欄event Schema，04／05只送最近五輪已完成訊息、成功後保存配對，模式切換會清空離線紀錄，避免送出固定假回答。06先驗UTF-8／64KB／6000字元，換檔清舊結果；07設定有直接畫面效果。
- API預設關閉，離線模式逐處標明固定卡／固定回覆／原文片段不代表抽取、摘要或模型記憶。啟用後每次有效提交／問題／摘要按鈕最多1次，SDK max_retries=0、timeout=60；規劃教師真實示範03一筆＋04兩輪＋05一輪＝4次，06選讀另1次，額外操作另計。第8週真Structured Outputs要求保留，離線卡不能充當成果。配套有requirements、.env.example、忽略規則、Secrets範例、虛構文字檔與README；本次未建立真實金鑰檔。
- 重建 `scripts/build_week07_simple.py`，驗證 `scripts/verify_week07_simple.py`。本次既有Python3.14.0／Streamlit1.60.0／OpenAI2.49.0／python-dotenv1.2.2做離線檢查，未安裝套件；requirements沿用原目標Python3.12／Streamlit1.63.0／OpenAI2.49.0／python-dotenv1.2.3，目標環境未新驗證。
- 已通過：雙版JSON／唯一ID／標題分格／AST／清空輸出／Markdown與配套原碼對齊／三處答案分離／重建一致；AppTest 14份App初啟動0請求、輸入與歸零、表單提交與結果保存、兩輪／五輪聊天視窗／清空／模式隔離、串流完成與失敗不保存／關閉連線；假SDK請求格式、history、store=False、重試／timeout、拒答／未完成／空回應／JSON與欄位失敗、缺金鑰與空輸入；替代上傳物件的編碼／空檔／大小／長度／離線與假摘要分支。UTF-8、Markdown本機連結與git diff --check通過。AppTest使用可寫忽略暫存目錄重跑，排除系統沙箱暫存清理權限錯誤。
- 未執行：真實API／網路串流、真人瀏覽器（含檔案選擇與實際Ctrl+C）、目標套件安裝、Cloud部署或150分鐘試教；不把AppTest或假回答當作這些驗證。接續先依教師導讀在課堂環境實測，再記錄實際內容與時間。
- 本次基準main／HEAD `643b80a`，開始時既有工作目錄乾淨；本次只新增第7週簡化版檔案與腳本、更新本檔。未commit／push／fetch／pull或啟動對外伺服器。原第7週檔案以工作前雜湊逐檔核對；第6週與專案skill本次未改。

## 2026-10-19工作重點與後續教材預設

使用者明確要求記住今天工作，並確認：**後續程式教材的設計與修改，以今天第6週課堂簡化版原則為預設；授課容易理解、學生掌握單元重點優先。** 下方「講義製作原則」已加入此長期要求。此要求適用之後的工作，不代表現在自動改寫其他週次。

同日同步更新 `skills/course-material-authoring/SKILL.md`：入口明確要求讀取「程式教材簡化原則」，補上短小獨立範例、直接資料流、減少框架與跨格依賴、同資料對照及標題分格等設計要求，並連結本檔與第6週教師導讀。完整規則以本檔為準，skill只保留關鍵執行指引；沒有變更skill名稱、觸發範圍或其他週教材。系統Python執行skill-creator的quick_validate通過（專案venv缺PyYAML，未另裝套件），本機參照連結、UTF-8與git diff --check通過。

今天交付第6週課堂簡化版學生／教師Notebook與Markdown、教師導讀、重建／驗證腳本；保留原150分鐘版與原逐格講稿。現行雙版各90格（64文字、26程式），N1放在事件Schema單元，以兩筆活動說明array/items；M1/M2後的N2使用相同資料做Pydantic完整對照，18行、獨立執行、無TODO與API。所有標題各自起始text cell；前例結果與下一節標題分格。主線G/A必做、B/C擇一，固定7次API，付費開關預設False。

本機／靜態／假回應驗證已通過，未測真實API、Colab目錄與操作、瀏覽器或150分鐘試教。分支main／HEAD `6c7ec6b`，今天成果仍未提交或推送；後續先讀簡化版導讀與本檔，再按指定範圍工作。詳細檔案、驗證與歷次調整見下一節。

## 第6週課堂簡化版（2026-10-19，另存授課教材）

- 同日依使用者確認在M1、M2後新增N2「用Pydantic表示同一份活動清單」：完整18行code cell，含EventItem／EventList、與N1相同的兩筆活動、自帶匯入、model_validate、物件屬性讀取與model_dump，無TODO／0次API／可獨立執行；另有前置對照表與結果判讀兩個text cells，均遵守標題各自起始一格。雙版現在各90格（64 Markdown、26 code，25普通Python），原87個ID順序與25個code cells逐一比對完整保留，教師程式總行數538。同步雙版Notebook／Markdown、流程表、C銜接、教師導讀與格號、重建及檢查腳本。通過全部離線／假API與N2同資料、物件／dump、缺owner／錯型別／多欄負例及空清單邊界；未呼叫真實API，未實測Colab顯示。
- 同日依使用者確認拆分標題文字格：10格多標題與12格「上一例判讀＋下一節標題」均已拆開；學生／教師版由64格改為87格（62 Markdown、25 code），每個標題各自起始一格，內文與表格隨所屬標題。原64個cell IDs與相對順序保留，新增23個文字格ID；全部code cells含metadata／TODO與原文字串逐一比對完全相同。同步雙版Markdown格號、教師導讀位置表、重建來源及驗證腳本。雙版JSON／標題分格／AST／離線與假API檢查、內容指紋與git diff --check通過；未在Colab實測目錄呈現，沒有呼叫真實API。
- 同日依使用者確認更新N1：把原Pydantic區的作業Schema移到第2節事件Schema之後、API比較之前，改成`event_list_schema`／`event_list_data`的兩筆活動（title、nullable owner）；Pydantic單元只講class→驗證→物件→dump，C再口頭對照array/items與list[OrderItem]。同步雙版Notebook／Markdown、流程表、教師導讀與重建來源，保留既有cell IDs與64格／25 code，沒有新增API請求。已驗證N1順序、資料與獨立執行、全部原有離線／假API檢查、Markdown對齊及git diff --check；未執行真實API或Colab。
- 使用者指出現有程式過難、前後code cell牽連複雜，要求以理解單元重點為主；先完成簡化規劃，再依明確指示新增課堂簡化版。新增 `week06/生成式AI應用開發_第06週_Structured_Outputs_課堂簡化版_學生版.ipynb`／教師版及同名Markdown閱讀版，另有 `第06週_課堂簡化版_教師導讀與修訂紀錄.md`。原150分鐘修訂版、原逐格講稿及其他教材全部保留，原C01–C36講稿不可直接套用簡化版格號。
- 雙版目前各90格（64 Markdown、26 code，其中25普通Python；初版64格、標題拆分後曾87格）。主線保留JSON Schema先教、required／nullable、deepcopy、真正text.format、完成／拒答／解析失敗、客服欄位與人工覆核、Pydantic、array／items、B/C擇一、課後版本／會議／重試。教師程式631→538行，最長格63→45行；API直接展開，主線僅保留一個短客服validator，無假client或通用safe框架供學生閱讀。
- 多數本機格自帶匯入與資料；A3只依賴A2，API格只依賴Z1與本節規格／模型，A4/A5不讀彼此變數。需求記在各格文字及teaching metadata。G、A1、A2、B1、C1五個答案格有學生TODO與教師答案；result成功固定dict或物件、失敗None，錯誤另放error；失敗重跑不沿用舊資料。原A2六項假client契約改為教師離線驗證，學生記錄為直接資料正負例，舊report語意不可混用。
- 重建來源 `scripts/build_week06_simple.py`；檢查 `scripts/verify_week06_simple.py`。本次新增7檔（雙版Notebook／Markdown、教師導讀、兩支腳本），並更新本檔；先前未提交的逐格講稿與其腳本保持不動。
- 本次使用專案Python 3.14.0／Pydantic 2.13.4，未安裝套件。驗證雙版JSON／唯一ID／清空輸出／各24格AST／預設False、無金鑰順序、24格按宣告前置在乾淨namespace執行、五處答案分離、Markdown原碼對齊、重建一致、G/A/B/C正負例；假API六種活動1/1/1/3/1/1次與請求參數、拒答／未完成／failed／空回應／解析／欄位／無解析物件、成功後再失敗清舊結果，以及學生TODO未完成時0次假請求通過。UTF-8、Markdown圍欄／本機連結、既有Notebook內容未變、git diff --check通過。
- 固定主線仍7次API（B/C只開一題），未納入原選讀作業抽取的額外1次API；N1目前是多筆活動的本機示範。尚未執行安裝格、真實API／SDK網路、Colab Secrets與畫面、瀏覽器呈現或150分鐘試教，不能用假回應當真實模型成果。
- 分支main、HEAD `6c7ec6b`；上述新增與本檔更新尚未提交，未fetch、pull、commit或push。接續修改以使用者指定簡化版為準；課前依導讀在教學帳號／Colab確認模型、套件、回應與時間，再保存實測證據。

## 第6週逐格教師講稿（2026-10-19）

- 依使用者要求，新增 `week06/第06週_150分鐘修訂版_逐CodeCell教師講稿.md`，以現行150分鐘學生／教師Notebook為準，完整涵蓋36個code cells（含安裝格與課後選讀）。原Notebook、TODO與輸出未修改。
- 講稿C01–C36對應Notebook總格號（從1起算、包含Markdown）、cell ID、cell內L行號；附完整教師原碼與逐段口述。G、A1、A2、B1、C1/C2所在5格另附學生骨架S行號，標明教師答案揭示時機。每節包含開場、操作、預期、失敗回查與提問；維持G／A必做、B/C擇一、主線7次API與選讀額外1次。
- 重建來源為 `scripts/build_week06_code_lecture.py`，保留人工撰寫的逐格講稿並讀取原Notebook產生原碼與索引。若Notebook改版，須重新核對講解行號與內容，不能只重建即視為語意同步。
- 本次靜態驗證：36格全覆蓋、雙版位置／ID一致、36段教師原碼與5段學生骨架逐行相符、講解行號合法、章節與錨點、來源SHA-256、腳本語法、UTF-8與git diff --check。確認Notebook相對HEAD未變；未呼叫API、未安裝套件、未新增模型實測，Colab、瀏覽器呈現與150分鐘試教仍待驗證。
- 開始時工作目錄乾淨；目前分支main、HEAD `6c7ec6b`，本次新增講稿與重建腳本並更新本檔，尚未提交。未fetch、pull、commit或push，不將既有遠端資訊視為本次同步證據。課前先以教師版確認G／A離線活動與B/C選題流程，再做教學帳號真實API與Colab驗證。

## 公司接續摘要（2026-10-14）

使用者確認昨晚在家裡沒有工作。本次以公司`E:\Git Repos\115_1_GenAI-App-Development-Tutorial`的`main`／`c4aa207`接續；昨天第5週修改已包含在合併提交內，開始時已追蹤檔案乾淨，只有既有未追蹤`.claude/settings.local.json`。下方10月13日摘要的`Home_Test`／未提交描述是歷史快照，不再代表目前Git狀態。本次未fetch、pull、commit或push，不將既有origin/main資訊稱為今天新查驗的遠端狀態。

### 本次完成

- 依昨天第5週討論重新檢視第6週150分鐘學生／教師版，並依使用者「該說明的知識點要詳細說明」要求，同步補強18個既有Markdown cells：JSON／dict／Schema、required／null／缺欄／空字串、API參數與strict、巢狀深拷貝、完成／拒答／解析／validator分工、假回應用途、A2六項離線規則與失敗回查、真實三題判讀、Pydantic class／物件／dict與兩種strict、array/items，以及成果證據與App銜接。
- 第6週仍各70 cells（34 Markdown、36 code，35格普通Python）；全部code、學生TODO／教師答案、ID／順序、metadata、清空輸出與修改前一致。G／A必做、B/C擇一，固定主線7次API、作業選讀另1次。詳細說明集中既有文字格，未增加必做題或付費活動。
- 同步`scripts/build_week06_revision.py`與`week06/第06週_150分鐘修訂版_修訂與驗證紀錄.md`。本次5個已追蹤修改檔案為第6週Notebook雙版、builder、修訂紀錄及本檔，尚未提交；其他週次、原始第6週及Claude參考版未改。

### 本次驗證與接續

- 使用公司既有`.venv`的Python 3.14.0／Pydantic 2.13.4，未安裝新套件。系統Python缺Pydantic與`.venv`可執行兩者同時成立，後續先確認實際使用的解譯器。
- 第6週離線檢查與第5、6週共同檢查通過：Notebook JSON／ID／輸出／AST／TODO分離、無金鑰／假SDK順序執行、教師成功／失敗行為、A2六項檢查、各活動假請求數、逾時／第5週CLI模擬及第6週重建比對。另確認第6週程式格完全未改、中文亂碼與git diff --check通過。
- 尚未執行真實付費API、Colab安裝／顯示／操作、瀏覽器或150分鐘試教。詳細知識說明供教師備課與學生回查，實際課堂可依示範讀法與固定練習帶課；授課時間仍須試教。第5週實際Ctrl+C／Colab停止操作亦仍未驗證。
- 接續第6週以現有150分鐘雙版為準：先完成G與A的離線流程，再真實單筆／三題、B/C擇一與逐欄原文核對。第12週語音增補仍未開始，下一步依使用者指定，不自動展開其他週次。

## 歷史：回家接續摘要（2026-10-13，離開公司前）

此節保留當時離開公司的快照；目前接續以最前方10月14日公司摘要為準。當時第5週現行150分鐘雙版已由63增至64 cells，第6週仍各70 cells；第5、6週語音預告已移除，第12週語音增補仍未開始。

### 工作區與Git狀態

- 公司工作區：`E:\Git Repos\115_1_GenAI-App-Development-Tutorial`。目前分支`Home_Test`，HEAD為`842f212`（Update PROJECT_MEMORY.md），前一提交`236043e`為刪除第5、6週語音文字說明。
- 今日第5週修訂仍在工作目錄，尚未commit或push；本次只記錄狀態，沒有執行commit、push、pull或fetch，遠端最新狀態未查驗。回家僅切到同名分支或只取得842f212，不能保證拿到今天的未提交修訂。
- 本次聊天修改的5個檔案：本檔、第5週150分鐘學生版／教師版Notebook、第5週修訂與驗證紀錄、`scripts/verify_colab_runtime_guidance.py`。
- 另有本次工作開始前已存在的未提交修改：`PROJECT_MEMORY_claude.md`、`week12/生成式AI應用開發_第12週_Vision_Claude與Codex版比較.md`；本次未改，已以雜湊確認保留。另有未追蹤`.claude/`，未處理。
- 家裡上次路徑為`K:\115_1_GenAI-App-Development-Tutorial`，回家須確認實際路徑與檔案同步，不沿用公司的Python環境或絕對路徑。

### 今天已完成

正式接續版本：

- `week05/生成式AI應用開發_第05週_對話狀態_Streaming與聊天機器人實作教材_150分鐘修訂版_學生版.ipynb`
- 同主題`150分鐘修訂版_教師版.ipynb`
- 詳細紀錄：`week05/第05週_150分鐘修訂版_修訂與驗證紀錄.md`

| 位置 | 完成內容 | 留給後續工作的重點 |
|---|---|---|
| 第6節／第38格 | 補stream=False／stream=True對照、response與事件串流差異、逐片顯示與完成保存；連回離線片段示範與正式函式 | stream=True不會自動print，也不保證整段更快或變成非同步；callback預設逐片print，最後join供驗證／回傳／保存。示範另印一次完整文字是核對。 |
| 第8節／第47格起 | 改名「驗證聊天功能：離線程式檢查與真實 API 回答觀察」；重寫目的、老師／學生任務、假client用途、旗標順序、五項規則／失敗回查、分階段證據紀錄 | 假回答不能證明模型記得；先看input與state，再看回答。五行PASS只有整組完成後才印出，不是模型品質分數。 |
| 第54格 | 新增真實API測試前文字指引，原run_live_chat_checks移至第55格 | 三次非串流請求，逐輪保留input／回答並人工判讀；不是完整模型評測或真實串流驗證。reset後usage不是三次完整帳單。 |
| 第9節／第57、58格 | CLI加入外層KeyboardInterrupt與EOFError處理，啟動操作提示；支援Ctrl+C停止整個CLI | 保留/exit、/reset與單輪錯誤重試。終端機Ctrl+C、Colab停止按鈕須實測；串流尚未完成時中止不保存部分回答。 |
| 驗證腳本 | 接受第5週新增的指定Markdown格，依ID核對既有cell；增加check_cli_interrupts五組離線檢查 | 此函式需教師版已完成A／B環境；不呼叫真實API，不能冒充真實鍵盤測試。 |

兩版目前各64 cells（37 Markdown、27 code，26普通Python）；原63個ID與順序保留，新增`w05r-live-check-guide`。學生A／B TODO、教師完整答案、固定測試器與metadata／清空輸出保留。付費旗標仍預設False，`# run_console_chat()`預設註解；固定活動各跑一次仍15次請求，CLI額外問答與手動重跑另計。原始版與Claude參考版保留，後續在這組修訂版續改。

另依主課綱整理過API需求：OpenAI文字／Vision／工具呼叫可共用Responses API，RAG另需Embeddings，後續語音增補需STT與TTS；Realtime、圖片生成、託管搜尋／工具及Claude／Gemini為依需求選用。只提供建議與官方文件查核，未採購、儲值或修改主課綱；模型、價格與帳號權限需在實作／採購前重新確認。

### 驗證與尚未完成

- 公司本次使用Python 3.14，兩版JSON、唯一ID／順序、清空輸出、各26格普通Python AST、雙版說明與CLI對齊、TODO保留及亂碼檢查通過；驗證腳本可編譯，git diff --check通過。
- 兩版無金鑰／假SDK順序執行通過；教師一筆假串流、五項離線行為規則、兩項逾時保護及五組CLI檢查通過。CLI含等待輸入時中斷／EOF、/exit、/reset、單輪錯誤重試、成功一輪後再於下一輪串流途中中斷；最後一項state維持上一成功回合，不保存部分回答。
- 共同第5、6週驗證曾在第6週因公司環境缺少Pydantic中止，後來改單獨調用第5週檢查函式。未安裝套件，也未宣稱本次第6週完整驗證通過；家裡既有第6週歷史驗證保留。
- 沒有呼叫真實OpenAI API；尚未實測Ctrl+C實際按鍵、真人CLI互動、Colab輸入／停止按鈕、Notebook雲端顯示、瀏覽器或150分鐘試教。KeyboardInterrupt模擬不能當作上述環境驗證。

### 回家接續順序

1. 確认今天未提交的5個檔案及本記憶已同步到家裡；先看Git狀態，保留其他既有修改，不假設遠端已有今天工作。
2. 先讀本節、「講義製作原則」、`skills/course-material-authoring/SKILL.md`及`references/conventions.md`，再讀第5週最新修訂紀錄。
3. 繼續檢視第5週時使用64-cell的150分鐘雙版；若要實測，先完成A／B與離線檢查，再在教學帳號確認一般／串流與三輪真實回答，以及終端機／Colab的停止操作，記錄套件版本、input／輸出與未完成項目。
4. 家裡若有Pydantic，可按實際環境執行`python -X utf8 scripts/verify_colab_runtime_guidance.py`檢查第5、6週；先確認依賴，不沿用公司的缺套件結論或假設所有環境都通過。
5. 第1週語音增補修訂版仍23頁，實際示範音檔未製作；第6週150分鐘雙版仍70 cells。第12週語音實作／主課綱同步仍為待規劃，下一個修改週次尚未指定，不自動開工。

回家可直接使用此提示：

> 我已回家。請先讀PROJECT_MEMORY.md最前方「回家接續摘要」與講義製作原則，確認Git狀態及今天修訂是否已同步。第5週150分鐘雙版目前各64 cells，已補stream=True說明、重寫第8節驗證流程、加入第9節Ctrl+C／EOF中止處理；真實API、Colab及實際按鍵尚未驗證。第12週語音增補仍未開始，接著依我指定的工作繼續。

## 歷史：公司電腦接續摘要（2026-10-13，離開家裡前，含公司接續補充）

此節保留早上家裡交接內容與公司接續補充；目前接續工作請以最前方「回家接續摘要」為準。若10月12日紀錄仍提到第5、6週語音銜接，以10月13日「已刪除」為現行決策。

### 工作區與同步狀態

- 家裡專案位置：`K:\115_1_GenAI-App-Development-Tutorial`。公司以實際專案位置為準，不直接沿用家裡絕對路徑或Python環境。
- 寫入本摘要前：分支 `Home_Test`，最新提交 `236043e`（刪除第5，6周語音文字說明），工作目錄乾淨。摘要寫入後，`PROJECT_MEMORY.md`會有新的未提交修改。
- 本次只保存專案內記憶，沒有執行commit、push、pull或跨電腦同步；遠端是否包含最新提交尚未查驗。到公司需先確認最新教材與本記憶檔已帶到該電腦，不能只靠聊天歷史或假設遠端已更新。

### 已完成與現行版本

| 週次 | 接續修改的版本 | 現況 |
|---|---|---|
| 第1週 | `week01/生成式AI應用開發_第01週教材_語音增補修訂版.md`、`生成式AI應用開發_第01週投影片_語音增補修訂版.md`／`.html` | 23頁；STT→確認文字→文字回答→TTS概念、10分鐘預錄示範腳本與設備調查。評量40／20／25／10／5%，期末至少RAG或Function Calling。原始三檔保留。尚未製作實際音檔。 |
| 第5週 | `week05/`檔名含`對話狀態_Streaming與聊天機器人實作教材_150分鐘修訂版_學生版／教師版.ipynb` | 各64 cells；文字對話與Streaming主題，第8節已釐清離線程式檢查與真實回答觀察。完成%pip、Secrets與重啟順序、套件版本顯示、max_retries=0及可調整60秒timeout。已刪除語音預告，固定活動各跑一次規劃15次請求。 |
| 第6週 | `week06/`檔名含`Structured_Outputs_JSON_Schema與資料抽取實作教材_150分鐘修訂版_學生版／教師版.ipynb` | 各70 cells；JSON Schema先教，G與A必做、B/C擇一，主線7次請求、選讀另1次。完成事件欄位驗證、A2六項離線契約、Colab提示與60秒timeout。已刪除語音預告與無關修訂作業說明。 |

公司接續補充（2026-10-13）：第5週第6節已補`stream=True`基礎對照；第8節已重寫驗證目的、兩階段操作與判讀，新增真實API測試前的文字指引。第9節CLI另已加入Ctrl+C／EOF中止處理與環境說明。兩版目前各64 cells，A／B及測試器保留；詳見最近工作進度。

第5、6週原始版與Claude參考版保留，後續在上述150分鐘雙版本續改，不另建重複修訂版。學生TODO與教師答案分工、ID、順序、付費旗標預設False均保留。

### 使用者已確認的教學取捨

- 第5、6週沒有語音API範例或練習，不能只因「未來可以整合」就加入STT／TTS文字預告；兩週現行教材已完全移除該段。更新與重建腳本也不會加回。
- 第6週Schema版本管理、巢狀會議模型有本機範例，重試R有明確設計規格，保留為課後延伸。第7／8週App銜接對應本週抽取、成功／失敗分流與欄位驗證，以及期中真structured output要求，保留。
- 語音概念保留在第1週；第12週增補語音輸入與輸出是後續規劃。目前第12週仍是Vision教材與App，尚未修改第12週、主課綱或第7週App以加入語音功能。
- 60秒是待課前實測的網路等待起始值，不是整段串流總時間上限；套件版本顯示供紀錄，Colab驗證後再固定安裝版本，不能直接套用Windows完整快照。

### 驗證狀態與腳本

- 第1週：Markdown內容／亂碼、HTML共23頁及全部頁面渲染檢視通過，技術地圖頁尾重疊已修正。
- 第5、6週：四份Notebook JSON、122格普通Python AST、唯一ID、清空輸出、TODO保留、缺金鑰順序執行、假SDK建構參數與Secrets未授權、模擬逾時處理通過。10月13日刪文前後所有code cells完全一致，各只改一格Markdown；第6週重建內容比對通過。
- 更新入口：`scripts/update_colab_runtime_guidance.py`；共同離線驗證：`scripts/verify_colab_runtime_guidance.py`。
- 第6週重建／檢查：`scripts/build_week06_revision.py`、`scripts/verify_week06_revision.py`；第1週來源：`scripts/build_week01_voice_revision.py`。
- 上述第5、6週檢查使用家裡Python 3.13與既有Pydantic，OpenAI SDK以假模組替代；沒有執行真實OpenAI SDK或付費API，沒有Colab／教室試跑或150分鐘試教。不得把離線通過寫成真實模型或雲端驗證成功。

### 到公司後的接續順序

1. 確認專案同步與Git狀態，先讀本節與「講義製作原則」，再讀 `skills/course-material-authoring/SKILL.md`、`skills/course-material-authoring/references/conventions.md`及相關週修訂紀錄。
2. 修改第1週時用語音增補修訂版；修改第5、6週時用150分鐘學生／教師版。各週詳細紀錄：`week01/第01週_語音增補修訂與Colab檢視紀錄.md`、`week05/第05週_150分鐘修訂版_修訂與驗證紀錄.md`、`week06/第06週_150分鐘修訂版_修訂與驗證紀錄.md`。
3. 下一個要修改的週次尚未指定。待辦可由「第12週語音實作及主課綱同步規劃」或「第5、6週Colab課前實測」接續；本次不把規劃視為已完成或自動開始新修改。
4. Colab實測應確認安裝、Secrets授權／重啟、模型可用性、一般／串流／Structured／Pydantic成功與失敗，記錄套件版本並調整逾時。真實API與試教未完成項目繼續保留。
5. 課程原則仍沿用第4、5週：概念與程式緊密對應、必要語法選讀連回正式程式、TODO具體規格、雙版本同步、付費開關緊鄰活動、保留原檔並同步記憶。

公司可直接用此提示接續：

> 我已到公司。請先完整讀取PROJECT_MEMORY.md，尤其「公司電腦接續摘要」與「講義製作原則」，確認教材製作skill及專案目前Git狀態，再依我指定的週次繼續。第5、6週已刪除無實作支撐的語音預告，第12週語音實作仍未開始。

## 專案定位

本資料夾是 115 學年度上學期課程大綱與教材工作區，主要正在製作「生成式AI應用開發」課程教材。課程主線以 Python、OpenAI API、Google Colab、Streamlit 為核心；Claude API 與 Gemini API 作為比較或補充版本，不作為主要教學主線。

## 目前教材狀態

目前 notebook 教材只保留「學生版」與「教師版」。原始版 notebook 已刪除，避免和教師版內容重複。

- `生成式AI應用開發_16周課程大綱.md`：課程主大綱，目前實際規劃為 18 週，含 16 週授課與第 17、18 週自主學習。
- `week01/生成式AI應用開發_第01週教材_語音增補修訂版.md`、同名主題投影片Markdown／HTML：第1週新修訂主線，原始三檔保留。23頁Marp加入STT／文字回答／TTS概念、10分鐘預錄示範與背景調查；150分鐘核心教學、10分鐘休息、20分鐘彈性排障。評量與期末最低要求對齊主課綱。第12週語音為後續增補規劃，尚未更新該週或主課綱。
- `week02/生成式AI應用開發_第02週_Python複習_學生版.ipynb`：第 2 週學生版，保留 TODO 骨架。
- `week02/生成式AI應用開發_第02週_Python複習_教師版.ipynb`：第 2 週教師版，保留完整參考答案。
- `week03/生成式AI應用開發_第03週_OpenAI_API入門_學生版.ipynb`：第 3 週 OpenAI API 學生版，保留 TODO 骨架。
- `week03/生成式AI應用開發_第03週_OpenAI_API入門_教師版.ipynb`：第 3 週 OpenAI API 教師版，保留完整參考答案。
- `week03/生成式AI應用開發_第03週_Gemini_API入門_學生版.ipynb`：第 3 週 Gemini API 學生版，保留 TODO 骨架。
- `week03/生成式AI應用開發_第03週_Gemini_API入門_教師版.ipynb`：第 3 週 Gemini API 教師版，保留完整參考答案。
- `week03/生成式AI應用開發_第03週_Claude_API入門_學生版.ipynb`：第 3 週 Claude API 學生版，保留 TODO 骨架。
- `week03/生成式AI應用開發_第03週_Claude_API入門_教師版.ipynb`：第 3 週 Claude API 教師版，保留完整參考答案。
- `week04/生成式AI應用開發_第04週_Prompt_Engineering_教師版.ipynb`：第 4 週 Prompt Engineering 教師版，保留完整參考答案（35 cells）。
- `week04/生成式AI應用開發_第04週_Prompt_Engineering_學生版.ipynb`：第 4 週 Prompt Engineering 學生版，四大功能與課堂練習保留 TODO 骨架。
- `week04/生成式AI應用開發_第04週_Prompt_Engineering實作教材_教師版.ipynb`：依原規劃重建的 40-cell 教師版，包含完整參考答案。
- `week04/生成式AI應用開發_第04週_Prompt_Engineering實作教材_學生版.ipynb`：依原規劃重建的 40-cell 學生版，三組綜合練習保留 TODO 骨架。
- `week05/生成式AI應用開發_第05週_對話狀態_Streaming與聊天機器人實作教材_教師版.ipynb`：第 5 週 40-cell 教師版，包含完整聊天 session、Streaming 與三組練習答案。
- `week05/生成式AI應用開發_第05週_對話狀態_Streaming與聊天機器人實作教材_學生版.ipynb`：第 5 週 40-cell 學生版，三組綜合練習保留 TODO 骨架。
- `week05/生成式AI應用開發_第05週_對話狀態_Streaming與聊天機器人實作教材_150分鐘修訂版_學生版.ipynb` 與教師版：目前各64 cells，後續第5週修訂在此雙版接續；第8節已明確區分離線程式檢查與真實回答觀察。第5、6週150分鐘雙版皆補Colab操作、可調整的60秒網路逾時、版本顯示；2026-10-13已移除無當週實作支撐的語音預告。SDK自動重試關閉，課前仍需實測Colab並確認版本。
- `week06/生成式AI應用開發_第06週_Structured_Outputs_JSON_Schema與資料抽取實作教材_教師版.ipynb`：第 6 週 40-cell 教師版，包含 Structured Outputs、JSON Schema、資料抽取、Pydantic、巢狀模型、refusal handling 與練習答案。
- `week06/生成式AI應用開發_第06週_Structured_Outputs_JSON_Schema與資料抽取實作教材_學生版.ipynb`：第 6 週 40-cell 學生版，保留 JSON Schema、Pydantic 與重試練習 TODO 骨架。
- `week06/生成式AI應用開發_第06週_Structured_Outputs_JSON_Schema與資料抽取實作教材_150分鐘修訂版_學生版.ipynb` 與教師版：目前各70 cells，G、A必做與B/C擇一；原始版保留，後續第6周修訂以此雙版接續。
- `week07/生成式AI應用開發_第07週_Streamlit_Web_App入門實作教材_教師版.ipynb`：第 7 週 40-cell 教師版，主軸為 VS Code、本機 Python、Streamlit、OpenAI Responses API、session state、streaming、secrets、表單與檔案上傳。
- `week07/生成式AI應用開發_第07週_Streamlit_Web_App入門實作教材_學生版.ipynb`：第 7 週 40-cell 學生版，保留 Streamlit App、API helper、session state、streaming 與期中小專題規劃 TODO。
- `week07/week07_streamlit_app/`：第 7 週可直接用 VS Code 開啟的 Streamlit 範例專案，包含 `app.py`、`requirements.txt`、`.env.example`、`.gitignore`、`README.md` 與 `.streamlit/secrets.example.toml`。
- `week08/生成式AI應用開發_第08週_期中個人小專題_內容規劃.md`：第 8 週教材內容規劃，定位為期中個人小專題整合週；正式教材策略改採 Markdown 專題說明書 + `week08/week08_midterm_starter/` + 教師 demo 範例，不優先製作 notebook pair。
- `week08/生成式AI應用開發_第08週_期中個人小專題_專題說明書.md`：第 8 週正式專題說明書，包含專題目標、繳交要求、設計表、starter 使用方式、檢核清單、README 規格、rubric、課堂流程與常見問題。
- `week08/week08_midterm_starter/`：第 8 週學生 starter Streamlit 專案，保留 TODO，引導學生完成專題名稱、system prompt、JSON Schema、prompt builder、表單欄位、structured output 與結果顯示。
- `week08/week08_midterm_example_summarizer/`：第 8 週教師 demo Streamlit 專案，提供完整 AI 摘要器，示範 OpenAI Responses API、Structured Outputs、錯誤處理、API key 安全管理與結果區塊化呈現。
- `week09/生成式AI應用開發_第09週_文件處理與資料前處理實作教材_學生版.ipynb`：第 9 週 36-cell 學生版，涵蓋 PDF、DOCX、CSV、TXT／MD reader、文字清理、固定長度 chunking、文件品質檢查、選擇性 AI 摘要與 Streamlit 專案銜接；段落優先切割、文件品質報告與 App 改造規劃保留 TODO。
- `week09/生成式AI應用開發_第09週_文件處理與資料前處理實作教材_教師版.ipynb`：第 9 週 36-cell 教師版，提供三組練習完整參考答案與觀察重點。
- `week09/week09_document_processor/`：第 9 週可直接以 VS Code 開啟的 Streamlit 文件處理專案，支援 PDF、DOCX、CSV、TXT、MD 抽取、文字清理、可調 chunking、chunk 預覽與 JSON 下載；只有使用者明確按下按鈕才呼叫 OpenAI Responses API 產生摘要。
- `week11/生成式AI應用開發_第11週_RAG基礎與文件問答實作教材_學生版.ipynb`：第 11 週 40-cell 學生版，從 ChromaDB 正式索引銜接 context、prompt contract、證據不足拒答、來源顯示、基本引用評估與完整 RAG pipeline；五組核心函式保留 TODO scaffold。
- `week11/生成式AI應用開發_第11週_RAG基礎與文件問答實作教材_教師版.ipynb`：第 11 週 40-cell 教師版，提供 ChromaDB、context、prompt、來源、基本評估與可注入假檢索／假生成的完整參考實作，付費 Responses API 示範預設關閉。
- `week11/week11_rag_app/`：第 11 週正式 Streamlit 文件問答專案，支援 PDF、DOCX、CSV、TXT、MD 前處理、離線／OpenAI embeddings、ChromaDB in-memory 索引、top-k 與分數門檻、受限 context、Responses API 生成、來源片段顯示與基本引用檢查。
- `week12/生成式AI應用開發_第12週_多模態應用_Vision_API與圖片理解實作教材_學生版.ipynb`：第 12 週 40-cell 學生版，主線為圖片 bytes／MIME 驗證、Base64 data URL、Responses API `input_image`、detail 選擇、圖片 prompt、收據／表單 Structured Outputs、錯誤分流與基本評估；四組 helper 練習保留 TODO scaffold。
- `week12/生成式AI應用開發_第12週_多模態應用_Vision_API與圖片理解實作教材_教師版.ipynb`：第 12 週 40-cell 教師版，提供四組練習完整參考答案、離線虛構收據 fixture 與預設關閉的付費 Vision API 示範。
- `week12/week12_vision_app/`：第 12 週正式 Streamlit 圖片理解專案，支援 PNG、JPEG、WEBP、非動態 GIF，提供 8 MB／格式／尺寸／影格驗證、圖片描述、圖片問答、截圖檢查、收據／表單 strict structured output、拒答／未完成分流、隱私與人工覆核提醒。

## 最近工作進度

- 2026-10-13 離開公司前：在本檔最前方保存「回家接續摘要」，整理第5週64-cell雙版的stream=True補強、第8節驗證目的／兩階段操作、第9節Ctrl+C／EOF、驗證腳本與所有離線檢查、真實API／Colab／按鍵未實測、第6週缺Pydantic限制，以及Home_Test／842f212與未提交修改狀態。只更新PROJECT_MEMORY.md，未commit、push、pull、fetch或跨電腦同步；家裡須確認今天工作目錄修改已帶回。

- 2026-10-13 公司接續：依使用者要求，為第5週第9節CLI加入Ctrl+C停止對話的KeyboardInterrupt處理；外層涵蓋input與串流，另處理EOFError，收到中止後結束整個CLI。保留/exit、/reset與單輪錯誤後重試，補終端機／Colab操作區別及兩層例外責任。兩版各64 cells，本次各改一格文字與CLI code，A／B、測試器、付費旗標與CLI預設關閉保留。第5週JSON／AST、雙版對齊、無金鑰／假SDK、五組CLI模擬、原五項離線規則與兩項逾時檢查通過；串流尚未完成時模擬中斷不保存部分回答。未執行真實API、實際按鍵、Colab停止按鈕或試教，模擬KeyboardInterrupt不冒充GUI實測。詳細紀錄與共同驗證腳本已同步。

- 2026-10-13 公司接續：依使用者指示重寫第5週150分鐘雙版第8節，改名「驗證聊天功能：離線程式檢查與真實 API 回答觀察」，補目的、老師／學生任務、假資料與正式函式關係、旗標執行順序、五項行為證據／失敗回查、三輪真實input／回答人工判讀、分階段紀錄與教師帶課提示。新增一格真實測試前說明，兩版由63增至64 cells，原ID／順序、全部code、TODO及預設False保留，固定活動仍15次請求。同步第5週紀錄與共同驗證腳本的指定Markdown新增支援。JSON／AST、雙版對齊、無金鑰／假SDK、一筆假串流、五項離線規則及兩項逾時檢查通過；其他既有未提交修改未動。未執行真實API、Colab、CLI、Notebook雲端顯示或試教，本次未重跑第6週Pydantic檢查。

- 2026-10-13 公司接續：依使用者指示補強第5週150分鐘學生／教師版第6節的`stream=True`入門說明，加入非串流／串流回傳形式、顯示與保存對照，明確說明須讀取事件才可顯示文字、同步迴圈與背景執行的差別，並連回既有片段示範及正式函式。兩版各只修改一格Markdown，63 cells、全部code、TODO、ID及順序不變，固定活動仍15次請求。JSON／AST／配對與假SDK離線檢查通過；未執行真實API、Colab、CLI或試教。詳細內容見第5週修訂紀錄。

- 2026-10-13 離開家裡前已在本檔最前方建立公司電腦接續摘要，整理第1／5／6週現行版本、語音預告刪除決策、第12週尚未開工、驗證範圍、腳本入口與公司接續順序。記錄家裡Home_Test分支與236043e基準；本次僅保存記憶，未提交或推送，跨電腦同步需另外確認。

- 2026-10-13 依使用者指示移除第5、6週150分鐘學生／教師版的語音銜接預告：兩週沒有語音API活動，避免將後續構想混入當週教材。第6週逐段檢視後，Schema版本管理與巢狀會議有本機程式，重試為明訂輸入／回傳與假operation檢查的課後設計任務，均保留；第7／8週App銜接對應本週抽取與驗證成果，保留。另移除學生教材中的「本次不改第七周App或其他週次」修訂作業說明。四份Notebook各維持63／70 cells，所有code、TODO、ID、metadata與Colab／成本設定不變。更新腳本改為移除預告，第6週重建腳本不再加回；驗證腳本支援已提交的環境設定，新增預告缺席檢查。JSON、122格普通Python AST、程式完全未改、離線／假SDK及第6週重建比對通過；未執行真實API或Colab。詳見第5、6週修訂紀錄。本次以此狀態取代10月12日加入語音預告的決策，第1週語音概念與第12週增補規劃仍沿用。

- 2026-10-12 依使用者確認，同步修改第5、6週150分鐘學生／教師版的Colab操作與API設定：第5週改為max_retries=0及%pip；兩週新增API_TIMEOUT_SECONDS=60.0、SDK版本顯示（第6週另含Pydantic），並說明網路等待與串流總時間差異、Secrets授權、runtime重啟後執行順序及付費旗標復原。補簡短STT／TTS銜接，未增加語音API或練習。第5週各63、第6週各70 cells，ID／TODO／其他練習程式保留。四份Notebook共122格普通Python AST、無金鑰順序執行、假SDK初始化、Secrets未授權與逾時檢查通過；第6週既有離線／假API檢查與重建結果比對亦通過。原始教材保留。修改與檢查腳本為scripts/update_colab_runtime_guidance.py、scripts/verify_colab_runtime_guidance.py，第6週重建腳本已同步。詳細紀錄見兩週修訂紀錄；未執行真實OpenAI SDK／API或Colab，60秒及套件版本須於課前實測後調整／固定。此前「第5、6週僅檢視」為歷史狀態，本項為後續完成狀態。

- 2026-10-12 已另存第1週語音增補修訂教材與Marp Markdown／HTML，沿用原版型由21增為23頁；新增STT／TTS與輸入輸出概念、文字Streaming區分、固定示意文字／預錄示範腳本、錯誤修正與學生檢核、語音專題範例及設備調查。教材大綱逐頁對齊23頁；評量統一40／20／25／10／5%，期末至少RAG或Function Calling其中一項。兩份Markdown內容／亂碼、HTML頁數與全部23頁渲染檢視通過，技術地圖頁尾重疊已修正。第5、6週150分鐘雙版僅檢視，JSON／ID／輸出／122格普通Python AST／RUN旗標預設False通過；建議後續補%pip、課前實測版本、Secrets授權、runtime重啟順序及簡短語音銜接，第5週SDK重試設定亦須配合請求上限說明。原始第1週、第5、6週與主課綱未改，沒有產生實際音檔，未執行Colab、真實SDK／API、語音播放或試教。詳見`week01/第01週_語音增補修訂與Colab檢視紀錄.md`；重建來源為`scripts/build_week01_voice_revision.py`。

- 2026-10-12 自行檢查第6周150分鐘修訂雙版並改善：補事件欄位validator，區分解析成功與可用資料；一般prompt／Structured拆兩格獨立旗標，各1次請求；新增A2六項無金鑰契約檢查與參數轉交規格；G檢查原Schema副作用及原五欄保留；補B/C時間、選題及逐欄核對指引。兩版由64增至70 cells（34 Markdown、36 code，35普通Python），原64個ID與順序保留，固定主線仍7次請求。靜態、無金鑰順序、教師離線／假API及新增失敗情境通過；182份原始教材與專案檔案雜湊一致。詳細紀錄與腳本已同步，未執行真實SDK／API、Colab或150分鐘試教。

- 2026-10-12 在家裡電腦的 `Home_Test` 分支依第4、5周原則另存第6周150分鐘學生／教師修訂版，各64 cells（32 Markdown、32 code，含31格普通Python）。採JSON Schema first，G事件Schema引導與A客服抽取必做、B評論／C巢狀訂單擇一；版本管理、巢狀會議與重試移至選讀／延伸。補上TODO型別／回傳／保存規格、deepcopy與Pydantic正式程式對照、拒答／incomplete／failed／空回應分流、客服欄位與摘要驗證、固定三題與人工核對。缺金鑰仍可離線；各真實API旗標置於使用格且預設False，SDK自動重試關閉；主線固定7次請求，作業Schema選讀另1次。雙版JSON、唯一ID、清空輸出、AST、無金鑰順序執行、學生骨架分離、教師本機契約與六項假API活動檢查通過；未呼叫真實API、安裝OpenAI SDK、驗證Colab／教室環境或150分鐘試教。原始第6周及其他週次未改。詳見 `week06/第06週_150分鐘修訂版_修訂與驗證紀錄.md`；重建與離線檢查腳本為 `scripts/build_week06_revision.py`、`scripts/verify_week06_revision.py`。後續第6周修訂在此雙版續改，不自動取代原版。

- 2026-10-06 依使用者最新要求對照第四周精簡第五周細節選讀，兩版由75減為63 cells（36 Markdown／27 code，26普通Python）；刪12個重複或非必要語法cells，保留**request、history副本與reset、usage／假client的新需求說明及A/B任務。已教getattr／or、集合、函式物件／解包改前週回查；基礎環境、字串、型別、迴圈及CLI不另設長選讀，類別整併對照表。保留程式AST一致，靜態／離線順序、配對TODO、教師五項契約與七個活動假API（15次請求）通過，其他教材未變更，未驗證真實API／Colab。本次取代前次「全面展開語法」的呈現方式，講義原則第4項同步改為主動盤點但只補必要新選讀。

- 2026-10-06 已全面盤點第五周150分鐘學生／教師教材的非基礎Python語法：補條件運算式／短路／None、參數預設與例外鏈、生成器／列表與字典生成式、enumerate／餘數／bool與int、print／join／set、tuple回傳／解包、SimpleNamespace／閉包／**kwargs、assert／try-else／JSON副本及CLI／class-self選讀；每組連回正式code，新增4個有註解的離線示範。兩版各75 cells（43 Markdown、32 code），31個普通Python語法與離線順序執行、新示範、教師五項契約及七項假API開關通過，固定真實活動請求數仍15（以假API驗證）；原始版及其他週次保留，未呼叫真實API／Colab／班級試教。後續教材製作必須主動全面盤點語法缺口，已納入講義原則第4項。

- 2026-10-06 第五周150分鐘學生／教師修訂版第一部分新增`**request`細節選讀與有註解的離線參數展開示範，對照create_response建立字典、條件加入previous_response_id及API呼叫；解釋key限制、參數重複及與定義端`**kwargs`收集的差別。兩版各64 cells（36 Markdown／28 code），27個普通Python cells語法與無金鑰順序執行通過，新示範與教師五項離線契約通過；正式函式行為與API請求數不變，原始版保留，未驗證真實API／Colab。

- 2026-10-06 已確認上述「講義製作原則」為後續各週製作與修訂的共同要求，並在教材製作skill入口加入明確讀取／核對指引。第四周150分鐘學生／教師修訂版各72 cells（43 Markdown、29 code），第五周各63 cells（36 Markdown、27 code）；補強文字／程式對照、離線語法示範註解、TODO規格及繳交檢查。第四周A5含items／函式物件／外層版本與內層測試語法選讀；第五周七個真實API旗標移到使用cell，串流示範與B分格，單筆假串流先於五項契約檢查。原始版及其他週次保留。靜態與離線檢查通過；第五周假API固定活動仍15次請求。未執行真實API、Colab或150分鐘班級試教。詳細歷次紀錄見 `week04/第04週_150分鐘修訂版_修訂與驗證紀錄.md`、`week05/第05週_150分鐘修訂版_修訂與驗證紀錄.md`。過去「不修改PROJECT_MEMORY.md」僅描述當時保留原檔的操作，使用者本次已明確要求將原則記入本檔。

- 2026-09-22 已補齊第 2 週 lambda 先備教學：學生／教師 Notebook 各新增 6 cells（現為各 63 cells），於 List／Dict 後加入「3-3 用函式指定排序規則與 lambda」，規劃 10～15 分鐘，依序示範 def、函式傳入與呼叫的區別、sorted／key、降冪與切片，以及 lambda 等價寫法；加入離線使用量排序練習，學生保留 TODO、教師提供完整答案，兩種正確寫法均接受。練習 C 增加銜接提示與 def 對照，明訂字數為字元數；同步學習目標與小結。第 5 週雙版本補 callback 的建立／呼叫時機，第 10 週雙版本補 sort／sorted 差別與 top-k 排序複習。六份 Notebook 的 JSON、唯一 cell ID、亂碼掃描與 130 個普通 Python code cells 靜態語法檢查通過；新增排序範例離線執行、教師練習 C 假 HTTP 資料的排序／缺 body／空列表檢查通過，git diff --check 通過。保留使用者原有第 2 週修改及教師版 18 個已執行或含輸出的 cells；新增 cells 均清空輸出。本次未執行真實 HTTP／LLM API 或 Colab 顯示驗證。

- 2026-09-16 已依課綱與 `$course-material-authoring` 完成第 12 週正式教材：學生版／教師版 Notebook 各 40 cells（18 Markdown、22 code），並建立 `week12/week12_vision_app/`。教學主線為「圖片 bytes → signature／Pillow 本機驗證 → Base64 data URL → Responses API `input_image` → 文字或 strict JSON → 人工核對」，涵蓋圖片描述、圖片問答、截圖理解與收據／表單抽取；圖片 API 使用 `store=False`，但教材明確說明圖片仍會傳送與處理，禁止個資、機密、醫療影像、未授權內容與 CAPTCHA。官方文件已確認 `gpt-5.4-mini` 支援 image input 與 Responses API；App 使用目前 Streamlit 1.63.0 的 `max_upload_size`、`width`、`st.segmented_control`、`st.form` 與 session state 寫法。兩份 Notebook 已通過 JSON、唯一 cell ID、輸出清空、普通 Python AST、學生／教師 TODO 分離與離線順序執行；App 三個 `.py` 可編譯，Pillow signature／動態 GIF／8 MB 邊界、Base64、prompt、假 Responses API request、AppTest、兩種工作目錄的 CLI 設定與伺服器健康檢核通過。這些第 12 週實跑使用現有 Windows／Python 3.14 `.venv`；課堂指定的 Python 3.12 乾淨環境尚未建立。`docs/課堂環境與部署指南.md` 與 `scripts/verify_classroom_environment.py` 已擴充到第 12 週；完整七 App 回歸嘗試在第 9 週因目前 `.venv` 缺少 `python-docx` 中止，第 7、8 週重跑通過，第 7–11 週仍沿用先前 Python 3.12 驗證紀錄。未執行真實 OpenAI Vision API、瀏覽器互動、Colab、Community Cloud 或 macOS／Linux 驗證。

- 2026-09-16 已完成教材檢視第 4 點「固定課堂測試環境與釐清部署路徑」：第 7–11 週六個正式 App 的 requirements 固定直接依賴，基準為 Windows x86_64／Python 3.12.13、Streamlit 1.63.0、OpenAI SDK 2.49.0、python-dotenv 1.2.3、NumPy 2.5.3、pandas 3.0.5、pypdf 6.18.1、python-docx 1.2.0、ChromaDB 1.5.9（各 App 只列所需套件）。新增 `environments/classroom-windows-py312.txt` 完整相依快照、`docs/課堂環境與部署指南.md` 及 `scripts/verify_classroom_environment.py` 離線檢核；第 10 週另有 `requirements-chroma.txt` 選讀安裝入口。六份 README、八份學生／教師 Notebook 的環境段落與第 8 週專題說明書已同步；第 7 週套件練習仍保留學生 TODO。第 9–11 週 file uploader 明訂 8 MB，保留收到檔案後的檢查。更正先前設定位置判斷：Streamlit 1.46 起支援入口程式旁的設定，本次 1.63.0 CLI 實測從 repo 根目錄與 App 目錄均載入各自 `.streamlit/config.toml`，無須搬到 repo 根目錄。完整快照已在新環境重建，六個 App 另各用乾淨環境依自己的 requirements 加快照 constraints 安裝；全部 `pip check` 通過，六個 App × 兩種工作目錄的 AppTest／實際伺服器健康檢查通過；第 9–11 週 reader、8 MB／超限邊界、第 10 週離線搜尋與 ChromaDB 選讀、第 11 週索引查詢／context／來源測試通過。八份 Notebook 維持原 cell 數、ID、清空輸出與 TODO，144 個普通 Python cells 通過 AST 檢查。未在瀏覽器、Community Cloud、Colab、macOS／Linux 實跑，也未呼叫付費 API；Windows 完整快照不可直接視為 Linux 雲端 lock。開課前需按指南完成這些目標環境檢核。

- 2026-09-15 已依教師確認的收費政策修正第 1 週 API 費用說明：Marp 投影片第 15 頁、正式教材 Slide 15 與課綱第十八節均明列 OpenAI API 實際費用由學生自行負擔，課程不提供免費 API 額度；教師開課前公告預估支出與建議上限，學生在第 3 週前確認付款設定，作業與專題另訂使用上限。投影片課後提醒改為先了解帳號與付款設定、付款有困難時提前聯繫教師，移除「需完成儲值」及 Gemini 免費方案替代主線的說法。Marp HTML 已按 Markdown 重新輸出，維持 21 頁；第 15 頁與課後任務頁 PNG 已檢視排版，相關文字掃描與 `git diff --check` 通過。Marp Markdown／HTML 在修改前即為未追蹤檔；未驗證真實帳單或學生帳號，預估金額仍待開課前依當時價格與教學用量公布。

- 2026-09-15 已依教材檢視第 3 點更新第 10、11 週正式 ChromaDB collection 設定：第 10 週學生版／教師版 Notebook 的 ChromaDB preview、第 11 週學生版／教師版 Notebook 的 `build_demo_collection()`，以及 `week10/week10_semantic_search_app/embedding_utils.py` 選讀 helper、`week11/week11_rag_app/embedding_utils.py` 正式索引 helper，均改用 `configuration={"hnsw": {"space": "cosine"}}`；每筆 chunk 的來源仍存於 `metadatas`。兩週 App README 已補設定與安裝後查詢檢核；Claude 參考版本未修改。四份 Notebook 均維持原 cell 數與 ID、清空輸出及學生 TODO，JSON、普通 Python cell AST、兩個 `.py` 靜態編譯及 `git diff --check` 通過。在隔離的 Python 3.12.13／ChromaDB 1.5.9 環境，用兩週無敏感資料範例文件和離線向量，已實跑兩個 App helper 的建 collection、寫入、查詢及來源 metadata，並實跑四份 Notebook 的相關函式；用原向量兩倍查詢仍取得接近 0 的 cosine distance，確認設定生效。未執行 Notebook 全部 cells、完整 Streamlit 瀏覽器流程或付費 OpenAI API；開課前仍需在教室環境安裝並跑 UI。現行 ChromaDB 文件採 `configuration` 範例，但本次沒有測試或宣稱舊 `metadata` 寫法失效。

- 2026-09-15 已依教材檢視第 2 點修正第 8 週正式學生 starter 與教師摘要器 demo 的 Structured Outputs 失敗分流：兩個 `app.py` 均先從 Responses API `output/content` 檢查拒答，再依 `response.status == "incomplete"` 與 `incomplete_details.reason` 區分輸出長度限制、內容過濾及其他未完成原因；明確的其他非完成狀態也不解析部分文字。只有通過上述檢查後才沿用空 `output_text` 與 `json.loads()` 保護。兩份 README 已補錯誤情境對照，學生 starter 原 TODO 保留，教師 demo 仍提供完整摘要器。兩個 App 的 `.py` 靜態編譯、`git diff --check` 與各 10 個假 API 回應分支檢查通過；未呼叫真實 OpenAI API，也未驗證瀏覽器畫面，上課前仍需用測試金鑰確認真實拒答、未完成與成功回應的 UI 顯示。

- 2026-09-15 已將課綱第十八節的新費用估算方式同步到第 1 週：正式 `week01/生成式AI應用開發_第01週教材.md` 的 Slide 15 大綱，及既有 Marp 投影片 Markdown／HTML 的 API 費用頁，均移除固定的新台幣課堂、作業、專題及整學期估算與固定 5 美元建議，改為教師開課前依預計呼叫、輸入／輸出 token 和當時官方價格公告課堂額度，作業與專題另訂上限；投影片採課堂指定低成本模型，並區分只通知的消費提醒與達額停用的硬性上限。教材附官方 Pricing／Spend limits 連結。HTML 已用本機 VS Code Marp CLI 依 Markdown 重新輸出，PNG 渲染共 21 頁，第 15 頁費用頁已檢視排版；三份檔案舊數字／舊模型文字掃描及 `git diff --check` 通過。Marp Markdown／HTML 在修改前即為未追蹤檔，本次未加入 Git；未用真實 API、學生帳號或實際班級用量試算，額度仍需開課前訂定。

- 2026-09-15 已完成教材檢視第 5 點的第二部分：第 3 週正式 Gemini API 入門學生版／教師版 Notebook 的多輪對話段落，依 Google Interactions API 官方文件補明 `previous_interaction_id` 只延續已完成且已儲存的對話內容，`system_instruction` 要每輪重送，以及預設 `store=true` 與 `store=false` 不能使用前次 ID 的取捨；原兩輪範例皆重送相同角色規則，沒有增加 API 呼叫次數。兩版仍各 33 cells、14 code cells，學生版原 TODO 與教師版完整答案分工維持；已通過 JSON、cell ID、清空輸出、普通 Python cell AST、TODO 分離、中文 replacement character 與範例參數靜態檢查。未用真實 Gemini API 或在 Colab 執行，上課前應以測試金鑰驗證兩輪回答與平台端保存設定。

- 2026-09-15 已依教材檢視第 5 點的第一部分，更新課程大綱第十八節 API 與平台費用說明：移除「每位學生約需新台幣 100 至 200 元」的固定課堂練習預算，改為開課前依預計呼叫次數、輸入／輸出 token 用量及當時官方模型單價估算並公布課堂額度，授課期間用 API `usage` 核對並調整預估；作業與期末專題仍另訂上限。本部分僅修改 Markdown 說明，已檢查段落內容與 `git diff --check`；正式額度仍需教師於開課前依實際價格與試跑用量訂定。

- 2026-09-15 已修正第 7 週正式 Streamlit 聊天教材與 `week07/week07_streamlit_app/`：App 的聊天請求現在使用 session state 中最近五輪已完成的 user／assistant 訊息加本輪問題組成 Responses API `input`，每輪明確重送 `instructions`；摘要表單與檔案工具仍保持一次性文字請求。聊天只在回覆完成且非空時一次保存完整訊息配對；串流會辨識 `response.completed`、`error`、`response.failed`、`response.incomplete` 與缺少完成事件的中斷情況，不把部分文字當成正式回答。第 7 週教師版／學生版 Notebook 已同步說明「畫面紀錄不等於模型上下文」、有限 history 與完成事件，兩版仍各 40 cells；學生版新增對應 TODO，教師版提供完整範例；App README 已補雙輪追問、清空及中斷測試步驟。已通過 Notebook JSON、cell ID 唯一性、輸出清空、普通 code cell AST、TODO 分離、`.py` 編譯、`git diff --check`，並以假 Responses API 的 Streamlit AppTest 驗證兩輪前文、串流中斷、清空、非串流模式及摘要一次性輸入。真實 OpenAI API、Colab 顯示與瀏覽器畫面尚未實跑，上課前仍需用測試用金鑰確認模型實際回答與串流行為。

- 2026-08-11 已依 Claude 品質修正版的再次比較，補強第 11 週正式 Codex Notebook 的「檢索層評估」：學生版／教師版仍各維持 40 cells，在既有練習 D 中新增可注入 `retrieve_fn` 的 `evaluate_retrieval()`，以小型測試題檢查預期關鍵字是否被取回，並加入多組 `min_score` 的門檻敏感度觀察；同時保留 `evaluate_rag_answer()` 作為生成層引用檢查，明確區分 Retrieval 與 Generation 的錯誤來源。學生版保留兩個評估函式 TODO，教師版提供完整實作；學習目標、完成檢核與課後任務已同步。`week11/生成式AI應用開發_第11週_RAG_Claude與Codex版比較.md` 已更新 Claude 修正狀態、App 現況及正式整合結果；Claude 參考檔未修改。
- 2026-08-11 已依 `$course-material-authoring` 完成第 11 週正式教材：學生版／教師版 Notebook 各 40 cells，並建立 `week11/week11_rag_app/`。教學主線為「文件前處理 → embeddings → ChromaDB → top-k／門檻 → context → Responses API → 答案／來源／基本評估」，ChromaDB 從第 10 週 preview 提升為正式必要依賴，FAISS 仍留作延伸。所有正式程式註解與 docstring 採繁體中文教學型說明；學生版保留五組練習，教師版無 TODO。已通過 Notebook JSON、cell ID、輸出清空、code cell AST、學生／教師 TODO 分離、中文亂碼、疑似 API key、Python docstring 語言、`.py` 編譯與假 collection 純函式測試。OpenAI Responses API 與 Embeddings API 語法已依 2026-08-11 官方文件確認；正式預設仍採課程既有 `gpt-5.4-mini` 與 `text-embedding-3-small`，並可由環境變數覆蓋。現有 `week11/week11_rag_qa_claude/` 未修改，只視為替代版本。由於執行環境只有 Python 3.14 且禁止連線 PyPI，無法安裝 `chromadb`、`pypdf`、`python-docx`，因此 ChromaDB、文件 reader、Streamlit UI 與付費 API 尚未實跑；上課前應在 Python 3.11 或 3.12 虛擬環境安裝 requirements 後完成測試。
- 2026-08-05 已補齊 Python type hints 先備橋接：第 2 週學生版／教師版 Python 複習教材新增「函式型別註記（Type Hints）快速讀法」，放在預設參數後，說明 `text: str`、`chunk_size: int = 800`、`-> str`、`list[str]`、`dict`、`list[dict]` 與「提示不等於執行期防呆」；兩版目前各 54 cells。第 9 週學生版／教師版新增「快速複習：函式型別註記怎麼讀」，放在文件處理管線後、第一個 reader 函式前，專門解讀 `chunk_by_paragraph(text: str, chunk_size: int = 800) -> list[dict]`，讓 `chunk_text()`、`chunk_by_paragraph()` 與文件報告函式的簽名不再是未說明先備；兩版目前各 36 cells。
- 2026-07-30 已依 `$course-material-authoring` 與課程大綱完成第 9 週正式教材：學生版／教師版 Notebook 各 34 cells，並建立 `week09/week09_document_processor/` Streamlit 配套專案與無敏感資料範例文字。教學主線採「格式路由 → 文字抽取 → 清理 → chunking → 預覽／匯出 → 選擇性 AI 摘要」，明確銜接第 8 週檔案上傳與第 10 週 Embedding。已通過 Notebook JSON、cell ID 唯一性、輸出清空、code cell AST、`.py` 編譯、中文 replacement character、疑似 API key、學生／教師配對、TODO 分離與純函式邊界測試；教師版無待完成 TODO。由於目前 Python 環境未安裝 `python-docx` 等專案依賴，PDF／DOCX／CSV reader、Streamlit 啟動與付費 API 尚未完整實跑，需在安裝 `requirements.txt` 後以測試檔與測試用 API key 驗證。
- 2026-07-31 已完成第 9 週正式教材與 Claude 生成版比較後的小幅吸收：正式 `week09/week09_document_processor/README.md` 補上檔案結構表與 8 MB 上傳限制說明，新增 `.streamlit/config.toml` 將 Streamlit `maxUploadSize` 設為 8 MB，並將 `app.py` 的 sidebar 控制區拆成 `render_sidebar()` 以利教學閱讀；Claude 版 notebook 因文字 cell 使用非標準 `cell_type: "md"`，仍只保留為比較參考，不取代正式教材。
- 2026-08-04 已補強第 9 週正式教材的程式註解與 docstring：學生版／教師版 notebook 以及 `week09/week09_document_processor/app.py`、`document_utils.py` 皆統一採繁體中文教學型註解，補足目的、參數、回傳、可能錯誤、格式路由、編碼備援選項、本機前處理、chunk 中繼資料、Streamlit rerun、secrets、成本與 API 觸發邊界說明；學生版保留 TODO scaffold，教師版維持完整答案。已通過 notebook JSON、cell ID、輸出清空、code cell AST、TODO 分離、中文亂碼、舊英文 docstring 殘留掃描、`.py` 編譯與 `git diff --check`；尚未執行 Streamlit UI、PDF／DOCX 真檔 reader 與付費 API 實測。
- 2026-08-04 依 `week09/生成式AI應用開發_第09週_文件處理_Claude與Codex版比較.md` 再次整合第 9 週教材建議：正式版仍保留 Codex 主線，不用 Claude 版取代；比較檔已校正 Codex 版已有 `.streamlit/config.toml`、正式 docstring 已繁中結構化、TODO 統計應區分 raw TODO 與核心練習任務；正式 notebook 少量吸收 Claude callout 優點，於 OCR/安全、API 成本與進階挑戰處加入醒目提醒；README 快速開始補上 `cd week09/week09_document_processor`。練習 stub 仍保留 `NotImplementedError`，App 友善錯誤處理作為教師補充觀念。
- 2026-07-31 已補強第 8 週正式專題說明書、`week08/week08_midterm_starter/README.md` 與 `week08/week08_midterm_example_summarizer/README.md` 的虛擬環境教學步驟：學生與教師 demo 皆先在專案資料夾建立 `.venv`、啟用環境、升級 pip、再安裝 `requirements.txt`，並在檢核清單與 README 範本中提醒虛擬環境需求；既有 `.gitignore` 已排除 `.venv/` 與 `venv/`，未修改程式邏輯。
- 2026-07-30 已建立專案型 Codex skill：`skills/course-material-authoring/`。技能將本專案長期沿用的教材製作習慣整理為可重複工作流程，涵蓋專案記憶讀取、正式版本選擇、學生版／教師版分離、Notebook 與 Streamlit 教學設計、靜態驗證、秘密保護及完成後同步更新 `PROJECT_MEMORY.md`。詳細慣例置於 `references/conventions.md`，並提供 `agents/openai.yaml` 介面資訊。原預定放入 `.codex/skills/`，但該目錄在目前環境為唯讀，因此改放可版控的專案根目錄 `skills/`；官方 `quick_validate.py` 因環境缺少 PyYAML 未能執行，已改做 frontmatter、必要欄位、reference、metadata、預設 prompt 與 TODO 殘留的等價結構檢查。
- 進度紀錄點：第 6 週正式 40-cell 教師版與學生版已生成並完成 Claude 版本比較；正式版保留為主線，吸收 Claude 版的 Pydantic 欄位驗證表格、巢狀 `MeetingMinutes` 範例、`extract_structured()` wrapper 與 refusal handling 提醒。
- 第 6 週正式版與 Claude 生成版比較結論：正式版教學節奏較完整，適合保留 JSON Schema first；Claude 版較偏 Pydantic-first，只吸收適合 App 開發的補強點，不取代正式教材架構。
- 第 6 週學生版仍保留 TODO 分離；教師版提供完整答案。兩版皆維持 40 cells，付費 API cells 預設關閉。
- 2026-07-21 已針對實際閱讀時不易理解的第 6 週內容補強說明：學生版與教師版皆新增「輸入文字／輸出規格／程式檢查」三層讀法、JSON Schema 閱讀順序、array `items` 巢狀資料提示、`(ok, result)` 錯誤處理心智模型、JSON Schema 與 Pydantic 對照表、課堂練習解題順序，以及關鍵 code cell 的 API 參數、refusal parsing、validation、Pydantic wrapper 與 retry 註解；兩版仍維持 40 cells、輸出清空、學生版 TODO 分離、教師版無 TODO。
- 2026-07-21 依需求再次加深第 6 週 code cell 教學註解：學生版與教師版皆補強 setup fail-fast、API key 安全、`structured_response()` 職責分層、`text.format` 欄位契約、`response.output_text` 解析順序、一般 JSON prompt 的不穩定觀察、schema 欄位設計理由、巢狀 JSON 閱讀順序、程式端驗證同步、`(ok, result)` App 錯誤分流、批次測試結果判讀、schema registry 版本管理、`responses.parse()` / Pydantic 資料合約、wrapper 錯誤處理，以及練習 A/B/C 的解題提示；學生版仍只保留 TODO 引導，不填入教師版答案。
- 2026-07-28 已補強第 2 週學生版與教師版 Python 複習教材：在例外處理與 API key 管理之間新增 `with` / context manager 小節，說明 `with open(...)` 的自動關閉、`with st.sidebar:` / `with st.form(...)` 的 Streamlit 容器心智模型，以及其作為第 7 週 Streamlit 與第 9 週文件處理的先備橋接；2026-08-05 另補 type hints 快速讀法；兩版目前各 54 cells。
- 2026-07-21 參考 `comment_sample.txt` 的註解範例，將第 6 週正式學生版與教師版的核心 helper 改成教學型 docstring 與分段註解：`structured_response()`、`_read_attr_or_key()`、`get_refusal_reason()`、`parse_output_text()`、`print_json()`、validation helpers、`extract_structured_safe()`、`run_event_batch_tests()`、schema registry helpers、`parse_with_pydantic()`、`extract_structured()`、`extract_with_retry()`，以及 Pydantic class 皆補上用途、情境、參數、回傳、可能錯誤與「情況一／情況二」式流程說明；學生版仍只保留 TODO 引導。
- 2026-07-22 依需求補強第 6 週 Pydantic 說明：學生版與教師版皆在「Schema 改版紀錄與進階路線」加入 ReviewInsight / MeetingMinutes 的實際 schema 版本演進例子，明確連到後續 Pydantic code cell；「Pydantic 進階」章節新增 Pydantic 是資料驗證與資料模型工具、不是 AI 模型或資料庫的介紹，並補上最小 class 範例、JSON Schema / Pydantic 對照、BaseModel / Field / Literal / Optional / list[Model] / ValidationError 用途，以及讀下一個 code cell 的三層讀法。
- 2026-07-22 補第 6 週 schema registry 實際取用範例：學生版與教師版皆在 `get_schema(registry, name)` 定義後呼叫 `get_schema(schema_registry, selected_schema_name)`，列印 registry key 與 `selected_schema["properties"]` 欄位，避免 helper 只被定義但未示範用途；已修正 raw schema 沒有 `name` / `schema` 外層 key 的錯誤。
- 2026-07-22 補第 6 週錯誤測試範例：學生版與教師版皆在「安全解析與錯誤處理」新增不呼叫 API 的 `FakeResponse` 測試，涵蓋不是 JSON、沒有 `output_text`、模型拒答；在「批次測試」新增本機 validation cases，涵蓋正確資料、缺少 required 欄位 `owner`、多出不允許欄位 `status`，避免教材只示範成功案例。
- 第 7 週教材已依課程大綱改為「Streamlit Web App 入門」，不是 Git 主題；現有 `week07/生成式AI應用開發_第07週_Git實作教材.md` 保留作為 GitHub Desktop、GitHub 與 Streamlit Community Cloud 部署補充。
- 第 7 週正式教材採 notebook 作為教材與步驟說明，實作成果改為本機 `week07/week07_streamlit_app/` 專案；學生需在 VS Code 中執行 `streamlit run app.py`。
- 第 7 週 notebook 與 `week07/week07_streamlit_app/README.md` 已補上銜接對照表，明確標示每個 notebook 章節對應到 VS Code 專案中的 `app.py`、`requirements.txt`、`.env.example`、`.gitignore`、`README.md` 與 Streamlit 功能區塊。
- 2026-07-22 已補強第 7 週正式學生版與教師版 notebook 的 Streamlit 概念導入：學習目標與三堂課流程改為明確包含「Streamlit 是什麼」；第 1 節新增 Streamlit 是 Python Web App 框架、為何需要它、Notebook / Colab 與 Streamlit Web App 差異、`streamlit run app.py` 最小範例、rerun 心智模型、`st.session_state`、`.env` / `st.secrets` 與部署安全的說明。正式版仍維持 notebook 講解搭配 `week07/week07_streamlit_app/` VS Code 專案。
- 2026-07-28 已補強 `week07/week07_streamlit_app/app.py` 的教學型註解與 docstring：說明 Streamlit rerun 心智模型、`st.session_state` 聊天紀錄、`.env` / `st.secrets` 安全讀取、OpenAI Responses API 一次性與 streaming 呼叫、`st.write_stream()` 回傳完整字串、表單避免昂貴 API 重複觸發，以及檔案上傳的 UTF-8 解碼與輸入長度控制；未改變 app 行為。
- 2026-07-15 已同步 Codex 長期記憶更新：第 7 週教材定位、notebook / VS Code 專案雙軌銜接、40-cell 狀態、TODO 分離與 Responses API + Streamlit streaming 主線。
- 2026-07-21 已整合 Claude 第 8 週規劃與正式課程建議：第 8 週定位為「期中個人小專題」整合週，不新增大量 API；主教材優先產出 `week08/生成式AI應用開發_第08週_期中個人小專題_專題說明書.md`，再建立正式命名的 `week08/week08_midterm_starter/` 與教師 demo `week08/week08_midterm_example_summarizer/`，不使用 `_claude` 命名；starter 應延續第 7 週 Streamlit 專案結構與 helper，並保留學生 TODO。
- 2026-07-21 已生成第 8 週正式教材：專題說明書、學生 starter 與教師摘要器 demo。兩個 Streamlit 專案皆包含 `app.py`、`requirements.txt`、`.env.example`、`.gitignore`、`README.md` 與 `.streamlit/secrets.example.toml`；程式註解依第 5、6 週準則補上用途、情境、參數、回傳、API 流程、錯誤處理、輸入限制、secrets 安全與 structured output 設計說明。
- 2026-07-28 已依 Week 7 註解風格補強第 8 週正式程式檔：`week08/week08_midterm_starter/app.py` 與 `week08/week08_midterm_example_summarizer/app.py` 加強專題定位常數、JSON Schema 資料合約、`strict` structured output、API key fail-fast、表單/按鈕觸發 API、檔案上傳文字來源規則、streaming 加分定位、結果 UI 與錯誤分流的教學註解；`_claude` 參考副本未修改。
- 2026-07-21 已建立 `week01/` 到 `week08/` 週次資料夾，並將所有根目錄 `生成式AI應用開發_第NN週...` 教材檔與 `week07_...`、`week08_...` companion project 資料夾移入對應週次資料夾；之後引用正式教材請使用 `weekNN/...` 路徑。
- 2026-07-21 依 Claude 版第 8 週教材比較結果，已將正式 Week 8 吸收補強：說明書明列「真 structured output」硬性要求與 API key 外洩紅線；`week08/week08_midterm_starter/` 補 optional `stream_ai()` helper、快速開始指令與安全紅線；`week08/week08_midterm_example_summarizer/` 補 `.txt` / `.md` 檔案上傳與 optional streaming 摘要示範；`week08/生成式AI應用開發_第08週_期中個人小專題_內容規劃.md` 也已同步修正命名決策與 structured output 主線說法。正式 Week 8 仍保留 JSON Schema + `strict` 作為正式主線，Pydantic 只列為進階選項。

- 歷史紀錄點：第 4、5 週教材已完成建立、Claude 版本比較與優點整合，之後已接續完成第 6 週教材。
- 已比較第 4 週 40-cell 教師版與 Claude 生成版本，決定保留 40-cell 實作教材為主線，吸收 Claude 版的參數化函式與 prompt 並排比較優點。
- 第 4 週教師版與學生版已同步改良：補強 API key preflight、API 錯誤處理、`compare_prompts()`、摘要／分類／改寫／問答參數化、分類契約與字數檢查，以及預設關閉的批次付費測試。
- 第 4 週教師版保留完整答案與 baseline 觀察提示；學生版只在客服分類、初學者改寫與課程規定問答保留 TODO，兩版共用 cell 已對齊。
- 第 5 週教師版與學生版已新建完成，檔名採 `課程名稱_第NN週_主題實作教材_教師版／學生版.ipynb`，兩版皆為 40 cells。
- 第 5 週已完成多輪對話、手動 history、有限 context、簡易記憶、usage、reset、Streaming events、串流聊天 session、console chatbot 與三組練習。
- 第 5 週已依 Claude 版本的優點再次補強：學習目標改為「能力／後續應用」對照表、加入 `history_size()`、預設關閉的 `max_turns=1` 遺忘實驗，以及 Streaming 部分輸出的內容審核提醒；教師版與學生版維持 40 cells 且 TODO 分離不變。
- 第 5 週最終驗證結果：教師版與學生版皆為 40 cells、40 個唯一 cell IDs、26 個 Markdown cells、14 個 code cells，靜態語法與 JSON 解析通過，無執行輸出；教師版無 TODO，學生版只保留封面說明與原訂三組練習 TODO。
- 2026-07-21 參考 `comment_sample.txt` 的註解範例，將第 5 週正式學生版與教師版的核心聊天與 streaming 程式改成教學型 docstring 與分段註解：`create_response()`、`history_size()`、`MinimalChatSession`、`ResponseChatSession`、`stream_response()`、`StreamingChatSession`、`run_console_chat()`、`CourseAdvisorSession`、`ask_with_chunk_count()`、`WindowedMemoryChat`、`run_chatbot_smoke_test()`、`run_forgetting_experiment()` 皆補上用途、情境、參數、回傳、可能錯誤與「情況一／情況二」式流程說明；學生版仍只保留 TODO 引導。實際第 5 週檔案目前為 42 cells，這次保留既有 cell 結構不強行改回舊紀錄的 40 cells。
- 第 4、5 週的付費 API cells 尚未實際執行；目前已完成 JSON、cell ID、靜態語法、TODO 分離、教師／學生對齊與中文亂碼檢查。
- 第 4、5、6 週的付費 API cells 尚未實際完整執行；可先將學生版上傳 Colab 做顯示與實際 API 測試。

## 已完成的重要決策

- 第 2 週定位為 API 開發前的 Python 快速複習，內容包含函式、f-string、list / dict、type hints、JSON、例外處理、API key 管理與公開 API 呼叫。
- 第 2 週已加入 `with` 語法橋接，採入門說明即可：把它視為「縮排內程式在特定情境中執行，離開後自動收尾」，用 `with open(...)` 示範檔案自動關閉，並預告後續 Streamlit 的 `with st.sidebar:` / `with st.form(...)` 容器用法；不需在第 2 週深入 `__enter__()` / `__exit__()`。
- 第 2 週已分成學生版與教師版；學生版不直接提供主要練習答案。
- 第 2 週第六節已補上 Colab Secrets、環境變數設定、PowerShell、`setx`、macOS / Linux `export` 等 API key 設定方式。
- 曾發生 Colab / Windows 編碼流程造成中文被寫成大量 `?` 的問題；目前 notebook 需用 JSON Unicode escape 格式輸出以降低風險。
- 第 3 週 OpenAI API 版本主線使用 Responses API：`client.responses.create()` 與 `response.output_text`。
- 第 3 週 OpenAI API 預設模型已由 `gpt-5.5` 改為 `gpt-5.4-mini`，並保留 `OPENAI_MODEL` 環境變數覆蓋機制。
- 第 3 週 OpenAI API 版本已補上多輪對話示範：使用 `previous_response_id=response1.id` 延續上一輪 Responses API 對話。
- 第 3 週第十節已補強為三題：練習 A「Python 作業批改助教」、練習 B「usage 與費用估算」、練習 C「自由設計角色與 instructions」。
- 第 3 週另產生 Gemini API 與 Claude API 版本，用於跨平台比較。
- Gemini 版本使用 `google-genai`、`GEMINI_API_KEY`、`client.interactions.create()`、`system_instruction`、`interaction.output_text`、`previous_interaction_id`。
- Claude 版本使用 `anthropic`、`ANTHROPIC_API_KEY`、`client.messages.create()`、top-level `system`、`message.content[0].text`，並強調 Claude Messages API 每次需送出完整 messages history。
- 第 3 週三個平台的多輪對話比較：OpenAI 使用 `previous_response_id`，Gemini 使用 `previous_interaction_id`，Claude 送出完整 `messages` history。
- 第 3 週 OpenAI / Gemini / Claude 的學生版與教師版已做 markdown text cell 視覺美化：標題加入少量 emoji，學習任務、安全提醒、課堂練習與成本提醒加入 HTML 提示框。
- Colab 對 markdown cell 的 CSS `style` 支援不穩定；若要讓文字顏色更容易顯示，優先使用 `<font color="..."><b>文字</b></font>` 標示重點詞。
- 第 4 週 Prompt Engineering 為 OpenAI 主線（依課程大綱，不再做三平台版本），延續第 3 週的 Responses API 與 `ask_ai_safe(user_input, role=...)`（role 即 instructions/system prompt）。
- 第 4 週涵蓋：system prompt/角色設定、任務拆解、輸出限制與格式控制、few-shot（用 role/content 清單放範例對）、prompt 測試（`compare_prompts()`），實作 `summarize` / `classify` / `rewrite` / `answer_question` 四大功能。
- 第 4 週 `answer_question` 採「只依參考資料回答、找不到就說找不到」設計，作為第 11 週 RAG 的雛形。
- 第 4 週學生版將四大功能函式與三題課堂練習（A 會議記錄整理、B few-shot 垃圾郵件分類、C 選做 prompt 測試）保留 TODO；示範用的 demo cell（第二～六節）兩版皆完整可執行。
- 第 4 週沿用第 3 週 markdown 風格與 emoji/HTML 提示框；沿用預設模型 `gpt-5.4-mini`（`OPENAI_MODEL` 可覆蓋）。
- 第 4 週「實作教材」兩版已重建為 40 cells，包含三小時流程、baseline 對照、Prompt 五元素、`instructions` / `input` 分工、Markdown / XML 分隔、任務拆解、few-shot、四種應用、固定案例測試、版本紀錄、完成檢核與課後任務。
- 第 4 週「實作教材」學生版的客服分類器、初學者改寫器與課程規定問答保留 TODO；教師版提供完整答案。
- 第 4 週「實作教材」兩版已通過 JSON 解析、40-cell 數量、cell ID 唯一性、code cell 靜態語法、關鍵章節、保存輸出、中文問號亂碼與 TODO 分離檢查；付費 API cells 尚未實際執行。
- 未依本次需求修改原有 35-cell 正式版與檔名含 `Claude生成` 的副本；它們與 40-cell「實作教材」版本並存。
- 第 5 週延續 OpenAI Responses API 主線，涵蓋獨立請求、`previous_response_id`、手動 `user` / `assistant` history、有限對話視窗、簡易重要事實記憶、usage、reset 與 Streaming。
- 第 5 週 Streaming 使用 `stream=True`，處理 `response.output_text.delta`、`response.completed` 與 `error`；只有完成事件後才更新 response ID 與正式 transcript。
- 第 5 週提供 `ResponseChatSession`、`StreamingChatSession`、console chatbot、`WindowedMemoryChat` 與 guarded smoke test；互動式 `run_console_chat()` 預設註解，延伸付費練習預設關閉。
- 第 5 週 context 管理同時用 `history_size()` 觀察訊息／字元規模、用回應 `usage` 判讀實際 token，並提供預設關閉的 4-request 遺忘實驗；Streaming 章節明列部分輸出較難審核，正式應用需有審核與中止策略。
- 第 5 週學生版的課程諮詢 Session、delta 計數器與最近 N 輪記憶保留 TODO；教師版提供完整答案。
- 第 5 週兩版已通過 JSON 解析、40-cell 數量、cell ID 唯一性、code cell 靜態語法、教師／學生共用 cell 對齊、關鍵 API 字串、中文亂碼與 TODO 分離檢查；付費 API cells 尚未實際執行。
- 第 6 週延續 OpenAI Responses API 主線，先教 `text.format` + `json_schema` + `json.loads()`，再補充 Pydantic `client.responses.parse()`；不採 Claude 版 Pydantic-first 作為主線。
- 第 6 週 Structured Outputs helper 已加入 refusal / 空 `output_text` 檢查，避免模型拒答時直接 `json.loads()` 或寫入資料庫。
- 第 6 週 Pydantic 補強欄位驗證技巧表格、`ReviewInsight`、`ActionItem`、`MeetingMinutes` 巢狀模型、`parse_with_pydantic()` 與 App 可重用的 `extract_structured()` wrapper。
- 第 6 週學生版的 `ReviewInsight`、客服訊息 JSON Schema、收據資料 Pydantic 與 retry wrapper 保留 TODO；教師版提供完整答案。
- 第 6 週教材後續若再修訂，應保留目前新增的可讀性橋接：先用三層讀法定位每段程式，再用 schema 欄位規格、array `items`、Pydantic class 對照與程式端驗證說明輔助學生閱讀。
- 第 7 週延續 OpenAI Responses API 主線，Streamlit App 範例使用 `client.responses.create()`、`stream=True`、`response.output_text.delta`、`st.write_stream()`、`st.chat_input()`、`st.chat_message()`、`st.session_state` 與 `st.secrets`。
- 第 7 週聊天採第 5 週已教過的「手動有限 history」而非平台端 response 串接：`st.session_state.messages` 只保存已完成的訊息配對，API 請求帶入最近五輪，清空紀錄即開始新對話；streaming 必須確認完成事件才正式保存回答。
- 第 7 週學生版 TODO 保留在 API key helper、OpenAI helper、session state、Chat UI、streaming、sidebar、表單、檔案上傳、README 與期中小專題規劃；教師版無 TODO。
- 第 8 週正式採「專題說明書 + 學生 starter + 教師 demo」而非 notebook pair；學生 starter 保留 TODO 作為專題改造入口，教師 demo 只提供一個完整摘要器作為展示與完成度參考，避免學生直接複製多個完整答案。
- 第 9 週回到 Notebook 學生／教師雙版本並搭配 VS Code Streamlit 專案。文件抽取、清理與 chunking 採本機確定性處理；AI 摘要為使用者主動觸發的後段選項。基礎 chunking 先用字元滑動視窗與 overlap 建立可測試的心智模型，段落優先切割列為必做練習；第 9 週會先複習第 2 週 type hints 讀法，再進入 `chunk_text()` 與 `chunk_by_paragraph()`；Embedding、向量資料庫與語意搜尋留到第 10 週。
- 第 10 週正式教材已建立 Notebook 學生／教師雙版本並搭配 `week10/week10_semantic_search_app/` Streamlit 專案。主線採 `list[dict]` + NumPy + cosine similarity 建立最小語意搜尋索引，先讓學生看懂 embedding、query embedding、chunk embedding、metadata 與 retrieval 排序，再把 OpenAI Embeddings API 作為主動開啟的付費模式。已補入 ChromaDB preview 選讀 cell，示範 `EphemeralClient()`、`collection.add()`、`collection.query()` 與 metadata 查詢結果整理；但 ChromaDB 與 FAISS 仍不作為第 10 週必要依賴，Claude 生成版保留為 ChromaDB-first 參考資料。
- 第 11 週正式教材以 ChromaDB 作為必要向量資料庫，集中教 Retrieval、context 組合、來源引用、證據不足拒答與基本評估；使用 `EphemeralClient()` 避免持久化設定干擾三小時課堂。App 的索引與生成分成兩個明確操作，並以 session state 保存索引與最後回答；文件內容一律視為不可信任資料。FAISS、持久化索引、hybrid search、reranking 與語意型評估留到自主學習或進階 RAG。
- 第 12 週回到 Notebook 學生／教師雙版本並搭配 `week12/week12_vision_app/`。正式主線使用 Responses API `input_image` 與 Base64 data URL，不另走舊版 Vision 專用端點；本機先依 signature 與 Pillow 驗證格式、尺寸、像素量與非動態 GIF，再由表單按鈕觸發 API。一般圖片回文字，收據／表單沿用第 6 週 JSON Schema strict structured output；detail 只提供 `auto`、`low`、`high`，教學上強調成本與品質需依模型／圖片實測，且所有文字、數字、計數與重要決策都要人工回看原圖。

## 講義製作原則（2026-10-06確認，後續製作與修訂必須沿用）

適用本專案各週Notebook、實作講義與學生／教師教材。開始工作時先讀本節，規劃與交付前逐項核對；使用者當次明確指示優先。第四、第五周150分鐘修訂版為本次做法的參考，應依各週目標調整，不機械複製題型或cell數量。

1. **先確認課程銜接與時間安排。** 檢視前周先備、本周目標、後續應用與實際教材；150分鐘包含講解、示範、實作、除錯與討論，明確區分必做、擇一、選讀與延伸，不把所有內容列為必做。
2. **依理解與操作順序編排。** 採「概念→完整示範→引導練習→學生實作→結果檢查→反思」；新概念先解釋再使用，練習緊接相關主題。完整示範不依賴學生尚未完成的TODO；若有依賴，須明確標示先備及可用替代示範。
3. **文字cell與code cell緊密對應。** 程式前交代目的、輸入、回傳值、資料流與責任；程式後交代預期結果、判讀與常見錯誤。長程式依責任拆格，維持清楚的定義與執行順序，不為湊數增加cells。
4. **語法／細節選讀必須連回正式程式。** 新增或修訂教材時主動盤點兩版所有code cells中的非基礎Python語法，先對照前週實際教材確認已教內容；只有本週新出現、對完成核心任務有必要且難以從簡短註解理解的語法才新增選讀，不等使用者逐一指出。已教語法以一兩句用途提示或前週回查處理，基礎語法不另加長選讀；共用語法集中解釋，避免每種語法都變成獨立選讀或小示範。 指明對應函式、變數與原程式片段，提供「離線小示範→正式程式」對照、逐步讀法、預期觀察與限制；讀完能回到指定code cell理解用途。不要只孤立介紹Python語法，也不要用選讀示範揭露整題學生答案。
5. **程式註解解釋目的與原因。** 使用繁體中文，說明區塊責任、API與資料流、函式傳入／執行時機、狀態更新與錯誤處理。語法選讀配套code cells也必須有註解，標明正式程式的對應位置；避免只翻譯明顯語法或只在文字cell解釋。
6. **每項TODO都有具體規格。** 列出情境、已提供內容、學生負責項目、輸入型別、回傳值、結果保存變數、執行順序與完成條件；編號與說明逐項對應。指出哪些helper、資料及固定測試器不需修改。區分return、print、回傳物件與副作用，避免學生只顯示結果卻未保存。
7. **學生版與教師版同步製作。** 同章節、活動、程式責任及執行順序；學生版保留必要骨架、提示與TODO，教師版提供完整實作、預期結果及判讀標準。共用helper與固定測試器直接提供，練習集中在本周學習目標；未完成處明確提示，不以空值冒充完成。
8. **實驗與檢查條件明確。** 比較時固定資料與規則，指出操弄因素，測試題不混入few-shot範例。區分格式／標籤合法、答案正確、契約錯誤與API／回應失敗；不預設few-shot一定改善，也不以偶然回答證明記憶或reset。說清楚程式檢查、人工核對與測試限制。
9. **執行開關放在使用位置。** 真實API旗標與對應if操作放在同一code cell，預設False；同格標示先備、開啟方式與請求數。不同活動可獨立開啟與重跑，避免集中在環境cell宣告。互動CLI預設不啟動，先提供離線示範與檢查；新增解說不應無故增加付費呼叫。
10. **驗證、繳交與紀錄一致。** 列明交件、實際input／輸出、測試證據與反思；交付前檢查JSON、唯一ID、輸出、語法、執行順序、版本分工及必要的成功／失敗行為。區分靜態、離線、真實API、Colab與試教，未執行項目明確標記；假回應不能充當真實成果。保留原始教材，首次修訂另存，後續在使用者指定修訂版繼續修改；同步修訂紀錄及本專案記憶，不自動改動其他週次。

### Notebook 說明文字（2026-11-10使用者確認，後續生成教材沿用）

第9～13週 Claude 另存修訂版的 Notebook 文字格作為說明寫法的參考。用自然、可直接口述的繁體中文，每格聚焦一個重點。

- **先用短例建立直覺，再對照正式名詞與程式。** 例如用手寫二維向量說明方向相近，用「開書考試」帶出 RAG 的檢索、組資料、回答與核對四步。沿用前週的資料或情境，讓學生把注意力放在本週的新觀念。
- **寫清楚資料怎麼走、每一步由誰做。** 多角色流程可用編號和角色表，例如第13週依序呈現模型提案、程式驗證並執行、搜尋工具查找、人工核對原文。規格或對照項目適合用表格，解釋因果則用短段落。
- **把操作與判讀寫在相鄰格。** 執行前說清楚要先跑哪一格、修改哪裡、預期看到什麼。執行後用具體例子或填寫欄位引導比對正常、缺資料與錯誤結果。學生版的示範保留推理空間，教師版補上預期結果與講解提示。

### 程式教材簡化原則（2026-10-19使用者確認，後續設計與修改預設沿用）

1. **以單元觀念與課堂理解為優先。** 保留學習目標，減少不必要的語法與程式架構負擔；不能只加長講稿或註解來補救複雜程式，也不能只把複雜度藏到helper。簡化不等於刪掉必要驗證。
2. **範例短小、前置需求少且明確。** 本機範例盡量自帶必要匯入與資料，可在乾淨環境獨立執行；必要時允許短小重複，避免為共用而跨多格、多層函式回查。每個活動標明要先跑哪幾格，不讀無關單元或上一個付費活動的結果。
3. **先直線資料流，再視需要整理函式。** 優先使用普通變數、dict/list、for與直接API呼叫，呈現輸入→規格→處理→檢查→結果；只引入對本單元必要的函式與類別。假client、依賴注入、通用safe wrapper、巢狀測試器與多層(ok,result)不作為一般課堂主線；完整測試可放教師驗證腳本。
4. **一個範例聚焦一項觀念，沿用熟悉情境做對照。** 不把新語法、測試框架與新領域同時引入。不同工具先各自介紹，再於適當位置用相同資料做完整短程式對照，例如N1活動Schema→M1/M2→N2同資料Pydantic。對照範例可完整提供，不一定再加TODO或API。
5. **操作與結果直接可見。** 程式前說明目的、輸入與操作順序；程式後說明預期結果、失敗回查與證據限制。學生TODO集中在欄位、限制、簡單規則及結果判讀，避免要求接框架。資料與錯誤分開保存，型別與責任清楚；失敗重跑不沿用舊成功資料。
6. **維持必要安全與證據邊界。** 拒答、未完成、解析與欄位失敗不可冒充成功；格式合格仍須查原文。付費預設False並就地標明先備與次數；手寫fixture、假回應與真實模型成果分列，不以離線通過替代真實API、Colab或試教。
7. **文件結構與雙版一致。** 每個標題各自起始一個text cell，相關內文跟隨該標題，前例判讀不混入下一節；方便Colab目錄定位。學生／教師Notebook、Markdown、導讀、格號與重建來源同步，保留原教材與學生TODO，不能只改教師版。

### 教學程式註解與排版原則（2026-10-27使用者確認，後續預設沿用）

本課程後續新建或修改Python教學程式，採第7週詳細註解版與第8週簡化版的格式；仍以程式簡單、單元觀念容易理解為優先，不用註解彌補不必要的架構。

1. **檔頭先交代用途與操作。** 用繁體中文列教學重點、正確啟動方式、預設API模式與適用的請求數；啟動路徑須符合學生／教師版及操作資料夾。
2. **以編號與空行分段。** 沿輸入／規格／處理／檢查／保存／顯示標示區塊責任；API或驗證較長時可加子步驟。匯入群組、函式與各階段適當留白，長參數、Schema與事件清單拆行，避免投影版面壅擠。
3. **註解寫在重要程式旁，解釋目的與原因。** 說明操作觸發、rerun與狀態生命週期、資料如何送入API、驗證次序、成功才保存與失敗清舊結果。新語法只補理解本單元必要的用途；不逐行翻譯顯而易見的語法。
4. **學生設計與教師答案分明。** 保留TODO、提示及專題設計自由，不在學生註解填入完整答案；教師參考答案在對應位置標明學生TODO與帶課提醒，清楚表示已完成參考。
5. **配套同步且不改功能。** 只補註解／排版時比對修改前後AST，保留原字串、API參數、函式、狀態與操作行為；有Notebook、Markdown、導讀或重建來源時同步更新，避免下次重建覆蓋。不得為縮短排版另加helper、類別或跨檔依賴。
6. **證據與安全界線照常保留。** 明說離線示範不是模型成果、格式通過仍須查原文；保留金鑰保護、預設不請求、請求觸發與費用／失敗限制。離線與假SDK通過不能當作真實API、真人瀏覽器、部署或試教通過。

7. **在使用處標出 Notebook 的跨格依賴。** 程式碼格若使用同檔前面格子的函式、類別、匯入、變數或執行結果，在使用格開頭寫「需要」，列出來源小節或固定格代號、實際名稱與先後順序。檢查函式被呼叫時才查找的名稱、條件分支與間接依賴；本格自行提供的資料或匯入不列為必要先備。若學生必須完成 TODO，提醒修改後重跑定義格；若需前格成功產生結果，說明未產生時會如何。同步雙版、同名 Markdown、重建來源與既有 teaching.requires，格子定位以教材小節或固定代號為準。

8. **逐一解釋教學範例的函式參數。** 在第一次出現的函式定義或呼叫旁，用繁體中文說明自訂函式與本週重點 API／套件呼叫的各項參數。交代傳入資料的型別或結構、來源與順序，區分必填與可省略，並說明預設值、適用的單位或範圍，以及改值對結果或執行流程的影響。位置引數容易混淆時，用一個實際呼叫對照參數名稱，例如把 `2, 0.5` 對照成 `top_k=2, min_score=0.5`，分清筆數上限與最低分數。兩份清單按索引配對時，指出第 i 筆如何對應。後續重複呼叫只提示該處不同的值或資料來源；同步學生版、教師版、閱讀稿及重建來源。

後續交付自查：學生能否在少量相鄰格內理解資料流，不必追蹤架構？是否聚焦單元觀念？是否知道改哪裡、傳入什麼、回傳／保存什麼、依序執行哪格、如何證明完成？選讀是否指出正式程式位置？API開關是否緊鄰活動？教師答案與學生規格是否一致？標題是否各自起始文字格？檔頭、編號註解與留白是否方便授課閱讀？

## 編輯與驗證原則

- 2026-07-21 已新增專案層 `.codex/config.toml`，預設 `sandbox_mode = "workspace-write"`、`approval_policy = "never"`，目標是減少教材修改流程中的重複確認；此設定主要影響之後從本 repo 開啟的新 Codex session，且仍受系統、管理政策與高風險操作限制。
- 修改 notebook 時，優先用 Python `json` 模組讀寫 `.ipynb`。
- 輸出 notebook 時使用 `json.dumps(..., ensure_ascii=False, indent=1)`，保留可讀的繁體中文；寫入後必須重新解析 JSON 並檢查常見亂碼特徵。
- 修改學生版時，保留 TODO，不要把教師版完整答案貼回學生版。
- 修改教師版時，可保留完整答案與課堂示範程式。
- Codex 之後生成的正式教材檔案、專案資料夾與範例資料夾一律不加 `_claude` 或 `Claude生成` 後綴；這些後綴只保留給既有 Claude 產出的參考檔案，不用在 Codex 新產出上。
- 之後生成或修改教材中的程式碼時，都要加入適當註解：用註解說明區塊目的、API 呼叫、狀態管理、錯誤處理與安全注意事項；避免逐行解釋顯而易見的語法。
- 每次生成或修改完某一週教材後，必須同步更新本檔的教材狀態、最近工作進度、重要決策或下一步建議，避免專案記憶落後於實際檔案。
- 第 3 週 notebook 的 markdown 風格已採用少量 emoji、HTML 提示框與 `<font color>` 重點標籤；後續新增章節時可沿用此風格，但避免過度使用顏色。
- 每次修改 notebook 後，至少檢查：
  - JSON 可正常解析。
  - code cell 靜態語法檢查通過。
  - 沒有大量 `?` 亂碼 cell。
  - 學生版主要練習仍保留 TODO。

## 模型與環境變數

- OpenAI 版本預設模型：`gpt-5.4-mini`，可用 `OPENAI_MODEL` 覆蓋。
- Gemini 版本預設模型：`gemini-3.5-flash`，可用 `GEMINI_MODEL` 覆蓋。
- Claude 版本預設模型：`claude-haiku-4-5`，可用 `CLAUDE_MODEL` 覆蓋。
- 若任一預設模型在上課帳號不可用，課前改成實際可用模型。

## 下一步建議

- 第5、6週150分鐘雙版已完成Colab操作修訂；課前在新的Colab runtime驗證安裝、Secrets授權／重啟、一般與串流回應及逾時處理，記錄OpenAI SDK／Pydantic版本後固定安裝指令，依實測調整60秒設定。
- 優先檢視第6周150分鐘修訂版的G、A與B/C擇一流程；以教學帳號在Colab確認套件安裝、模型可用性、真實欄位／分類／金額與授課時間。固定假回應只驗證程式，不替代真實模型成果；原始版保留供比較。
- 實際上傳第 3 週學生版到 Colab 測試顯示與 API 執行。
- 比較 OpenAI、Gemini、Claude 三版的 API key、client、輸入格式、回應欄位與多輪對話差異，整理成一頁對照表。
- 產生第 3 週投影片或講義版 Markdown。
- 上傳第 4 週學生版到 Colab 測試顯示與 API 執行。
- 產生第 4 週投影片或講義版 Markdown。
- 上傳第 6 週學生版到 Colab 測試顯示，並實際執行 Structured Outputs 與 Pydantic parse API cells。
- 產生第 6 週投影片或講義版 Markdown。
- 上傳或本機開啟第 7 週教材，以測試用 API key 啟動 `week07/week07_streamlit_app/`，用兩輪追問、清空紀錄、串流／非串流切換確認真實 Responses API 行為與畫面顯示；假 API AppTest 已通過，但尚未代替真實 API 與瀏覽器測試。
- 第 8 週教材已完成初版；上課前可實際設定測試用 `OPENAI_API_KEY`，分別執行 `week08/week08_midterm_starter/` 與 `week08/week08_midterm_example_summarizer/` 的 `streamlit run app.py`，確認 API 回應、structured output 與畫面顯示符合預期。
- 安裝 `week09/week09_document_processor/requirements.txt` 後，以文字型 PDF、掃描 PDF、含表格 DOCX、UTF-8／CP950 CSV 各做一次 reader 與錯誤訊息測試；再啟動 Streamlit，確認 chunk 參數、預覽、JSON 下載及按鈕式 AI 摘要。付費 API 測試需使用測試用 key，並檢查摘要是否只根據抽取文字。
- 安裝 `week10/week10_semantic_search_app/requirements.txt` 後，先用 `sample_data/ai_course_faq.md` 跑離線索引與 top-k 搜尋，再使用測試用 `OPENAI_API_KEY` 關閉離線模式測試真實 Embeddings API；若要示範 ChromaDB preview，在 App 目錄安裝 `requirements-chroma.txt`；Notebook 選讀安裝已固定 ChromaDB 1.5.9。上課前應確認 chunk 大小、overlap、top-k 與分數門檻的示範問題都能產生可解釋結果。
- 依 `docs/課堂環境與部署指南.md` 使用 Python 3.12 與固定套件環境，先用 `sample_data/course_handbook.md` 測試離線 embedding、ChromaDB 建索引、文件內有答案／無答案／提示注入三種問題，再用測試用 `OPENAI_API_KEY` 實跑 OpenAI Embeddings 與 Responses API。確認不同 top-k、最低分數與 context 上限下，回答中的 `[來源 n]` 能對應到 UI 顯示的實際 chunk；完成後再評估 Streamlit Community Cloud 的 ChromaDB 安裝與記憶體限制。
- 在 Python 3.12 的全新虛擬環境安裝 `week12/week12_vision_app/requirements.txt`，執行 `sample_data/create_demo_receipt.py` 後測試圖片描述、圖片問答、截圖檢查與收據／表單抽取；用清楚圖片、小字／模糊圖片、圖片沒有答案與超限圖片核對錯誤分流。再以測試用 `OPENAI_API_KEY` 檢查真實 Vision 回應、structured output、detail 差異與 usage，並於 Colab、瀏覽器及 Community Cloud 驗證；全程只用無敏感資料。

## 第13週教材規劃（2026-11-09）

- 新增 `week13/生成式AI應用開發_第13週_Function_Calling與Skill-like模組設計_教材規劃.md`。課堂核心150分鐘，採有標籤的虛構會議筆記，以本機唯讀函式串接單次工具執行與結果回傳。規劃含方法比較、學生A/B、案例、配套及驗收，第14週沿用工具契約發展Agent迴圈。
- 本次已核對官方工具呼叫文件、課時合計、專案來源連結與UTF-8。Notebook、App、API、Colab及試教待教材實作後驗證。
