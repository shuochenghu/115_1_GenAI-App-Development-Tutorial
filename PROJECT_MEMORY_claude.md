# 專案工作記憶（Claude 版）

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

## 與 Codex 記憶的關係（2026-10-13 同步）

- **`PROJECT_MEMORY.md`（Codex 維護）是專案現況的權威來源**；本檔與其同步現況、講義製作原則與待辦，另外保存 Claude Code 產出的替代版本（`_claude`／`Claude生成`）紀錄。兩檔衝突時以 `PROJECT_MEMORY.md` 與實際檔案為準，並回頭修正本檔。
- 本次同步基準：分支 `Home_Test`、提交 `842f212`（Update PROJECT_MEMORY.md），已核對 `week01/`～`week12/` 實際檔案、`skills/course-material-authoring/` 與各週修訂／比較紀錄。
- Claude Code 開始工作時：先讀 `PROJECT_MEMORY.md`（尤其「公司電腦接續摘要」「講義製作原則」），再讀本檔的 Claude 版紀錄；修改教材後兩檔都要更新，避免再次落差。
- 教材製作 skill：`skills/course-material-authoring/SKILL.md` 與 `references/conventions.md`（Codex 建立，Claude 製作教材時同樣遵守）。

## 目前接續摘要（2026-10-13，同步自 Codex「公司電腦接續摘要」）

若較舊紀錄提到第 5、6 週語音銜接，以 10 月 13 日「已刪除」為現行決策。

### 工作區

- 家裡專案位置 `K:\115_1_GenAI-App-Development-Tutorial`；本機（另一台電腦）為 `E:\Git Repos\115_1_GenAI-App-Development-Tutorial`。以實際專案位置為準，不沿用其他電腦的絕對路徑或 Python 環境。
- 換電腦接續前先確認 Git 狀態與遠端是否含最新提交，不能只靠聊天歷史。

### 現行修訂版本（後續在這些檔案續改，不另建重複修訂版）

| 週次 | 現行版本 | 現況 |
|---|---|---|
| 第 1 週 | `week01/生成式AI應用開發_第01週教材_語音增補修訂版.md`、`生成式AI應用開發_第01週投影片_語音增補修訂版.md`／`.html` | 23 頁；STT→確認文字→文字回答→TTS 概念、10 分鐘預錄示範腳本與設備調查。評量 40／20／25／10／5%，期末至少 RAG 或 Function Calling。原始三檔保留，尚未製作實際音檔。 |
| 第 4 週 | `week04/..._Prompt_Engineering實作教材_150分鐘修訂版_學生版／教師版.ipynb` | 各 72 cells（43 Markdown、29 code）；G、A 必做，B/C 擇一，v3 延伸。詳見 `week04/第04週_150分鐘修訂版_修訂與驗證紀錄.md`。 |
| 第 5 週 | `week05/..._對話狀態_Streaming與聊天機器人實作教材_150分鐘修訂版_學生版／教師版.ipynb` | 各 63 cells；%pip、Secrets 與重啟順序、套件版本顯示、`max_retries=0`、可調 60 秒 timeout；已刪除語音預告；固定活動規劃 15 次請求。 |
| 第 6 週 | `week06/..._Structured_Outputs_JSON_Schema與資料抽取實作教材_150分鐘修訂版_學生版／教師版.ipynb` | 各 70 cells；JSON Schema 先教，G 與 A 必做、B/C 擇一，主線 7 次請求、選讀另 1 次；事件欄位驗證、A2 六項離線契約、Colab 提示與 60 秒 timeout；已刪除語音預告。 |

第 4～6 週原始版與 Claude 參考版保留。學生 TODO 與教師答案分工、ID、順序、付費旗標預設 False 均保留。

### 使用者已確認的教學取捨

- 第 5、6 週沒有語音 API 範例或練習，不得只因「未來可以整合」就加入 STT／TTS 預告；更新與重建腳本也不會加回。
- 第 6 週 Schema 版本管理、巢狀會議模型、重試 R 保留為課後延伸；第 7／8 週 App 銜接保留。
- 語音概念保留在第 1 週；第 12 週增補語音輸入與輸出是後續規劃，目前第 12 週仍是 Vision 教材與 App，尚未修改第 12 週、主課綱或第 7 週 App。
- 60 秒是待課前實測的網路等待起始值，不是串流總時間上限；套件版本顯示供紀錄，Colab 驗證後再固定安裝版本，不可直接套用 Windows 完整快照。

### 腳本入口（Codex 建立）

- `scripts/update_colab_runtime_guidance.py`（第 5、6 週更新）、`scripts/verify_colab_runtime_guidance.py`（共同離線驗證）。
- `scripts/build_week06_revision.py`、`scripts/verify_week06_revision.py`（第 6 週重建／檢查）；`scripts/build_week01_voice_revision.py`（第 1 週來源）。
- `scripts/verify_classroom_environment.py`（第 7–12 週 App 課堂環境離線檢核）。
- 上述第 5、6 週檢查以假 OpenAI 模組替代 SDK；未執行真實 API、Colab 或 150 分鐘試教，不得把離線通過寫成真實驗證成功。

### 下一步

下一個要修改的週次尚未指定。候選：「第 12 週語音實作及主課綱同步規劃」或「第 5、6 週 Colab 課前實測」；不把規劃視為已完成或自動開始。

## 專案定位

本資料夾是 115 學年度上學期課程大綱與教材工作區，主要正在製作「生成式AI應用開發」課程教材。課程主線以 Python、OpenAI API、Google Colab、Streamlit 為核心；Claude API 與 Gemini API 作為比較或補充版本，不作為主要教學主線。

## 講義製作原則（2026-10-06 確認，後續製作與修訂必須沿用；與 `PROJECT_MEMORY.md` 同文）

適用本專案各週Notebook、實作講義與學生／教師教材。開始工作時先讀本節，規劃與交付前逐項核對；使用者當次明確指示優先。第四、第五周150分鐘修訂版為本次做法的參考，應依各週目標調整，不機械複製題型或cell數量。

1. **先確認課程銜接與時間安排。** 檢視前周先備、本周目標、後續應用與實際教材；150分鐘包含講解、示範、實作、除錯與討論，明確區分必做、擇一、選讀與延伸，不把所有內容列為必做。
2. **依理解與操作順序編排。** 採「概念→完整示範→引導練習→學生實作→結果檢查→反思」；新概念先解釋再使用，練習緊接相關主題。完整示範不依賴學生尚未完成的TODO；若有依賴，須明確標示先備及可用替代示範。
3. **文字cell與code cell緊密對應。** 程式前交代目的、輸入、回傳值、資料流與責任；程式後交代預期結果、判讀與常見錯誤。長程式依責任拆格，維持清楚的定義與執行順序，不為湊數增加cells。
4. **語法／細節選讀必須連回正式程式。** 新增或修訂教材時主動盤點兩版所有code cells中的非基礎Python語法，先對照前週實際教材確認已教內容；只有本週新出現、對完成核心任務有必要且難以從簡短註解理解的語法才新增選讀，不等使用者逐一指出。已教語法以一兩句用途提示或前週回查處理，基礎語法不另加長選讀；共用語法集中解釋，避免每種語法都變成獨立選讀或小示範。指明對應函式、變數與原程式片段，提供「離線小示範→正式程式」對照、逐步讀法、預期觀察與限制；讀完能回到指定code cell理解用途。不要只孤立介紹Python語法，也不要用選讀示範揭露整題學生答案。
5. **程式註解解釋目的與原因。** 使用繁體中文，說明區塊責任、API與資料流、函式傳入／執行時機、狀態更新與錯誤處理。語法選讀配套code cells也必須有註解，標明正式程式的對應位置；避免只翻譯明顯語法或只在文字cell解釋。
6. **每項TODO都有具體規格。** 列出情境、已提供內容、學生負責項目、輸入型別、回傳值、結果保存變數、執行順序與完成條件；編號與說明逐項對應。指出哪些helper、資料及固定測試器不需修改。區分return、print、回傳物件與副作用，避免學生只顯示結果卻未保存。
7. **學生版與教師版同步製作。** 同章節、活動、程式責任及執行順序；學生版保留必要骨架、提示與TODO，教師版提供完整實作、預期結果及判讀標準。共用helper與固定測試器直接提供，練習集中在本周學習目標；未完成處明確提示，不以空值冒充完成。
8. **實驗與檢查條件明確。** 比較時固定資料與規則，指出操弄因素，測試題不混入few-shot範例。區分格式／標籤合法、答案正確、契約錯誤與API／回應失敗；不預設few-shot一定改善，也不以偶然回答證明記憶或reset。說清楚程式檢查、人工核對與測試限制。
9. **執行開關放在使用位置。** 真實API旗標與對應if操作放在同一code cell，預設False；同格標示先備、開啟方式與請求數。不同活動可獨立開啟與重跑，避免集中在環境cell宣告。互動CLI預設不啟動，先提供離線示範與檢查；新增解說不應無故增加付費呼叫。
10. **驗證、繳交與紀錄一致。** 列明交件、實際input／輸出、測試證據與反思；交付前檢查JSON、唯一ID、輸出、語法、執行順序、版本分工及必要的成功／失敗行為。區分靜態、離線、真實API、Colab與試教，未執行項目明確標記；假回應不能充當真實成果。保留原始教材，首次修訂另存，後續在使用者指定修訂版繼續修改；同步修訂紀錄及本專案記憶，不自動改動其他週次。

後續交付自查：學生是否知道改哪裡、傳入什麼、回傳／保存什麼、依序執行哪格、如何證明完成？選讀是否指出正式程式位置？API開關是否緊鄰活動？教師答案與學生規格是否一致？

## 版本主線與命名規則（重要）

- **正式主線一律為 Codex 版**（skill 規定「Prefer the formal Codex track unless the user explicitly names another variant」）；最早於 2026-07-21 確立第 5–7 週，之後第 8–12 週沿用。Claude 版為比較／備援，不是預設對齊對象。
- 新教材延續時，以 Codex 版的檔案結構、helper 命名、函式簽名為基準。課堂第 7 週使用 `week07/week07_streamlit_app/`，helper：`get_secret()`、`create_client()`、`ask_ai(user_input, system_prompt=...)`、`stream_ai(...)`。`extract_structured()` 源自第 6 週結構化輸出。
- 檔名：`..._Claude生成.ipynb`、`*_claude/`、`..._Claude生成.md` ＝ Claude Code 產出；`...實作教材_....ipynb` ＝ Codex 產出；`..._150分鐘修訂版_...`／`..._語音增補修訂版...` ＝ 在 Codex 正式版上的修訂版（目前的續改對象）。
- 正式課程 starter／範例專案（如 `week08_midterm_starter/`）與 Codex 新產出不加工具後綴；`_claude`／`Claude生成` 只保留給既有 Claude 參考檔，正式新產出不使用。
- 所有教材位於 `week01/`～`week12/` 週資料夾（2026-07-21 重整），引用請用 `weekNN/...` 路徑。
- 專案中沒有 repo 層 `CLAUDE.md`；Claude Code 的入口是本檔與 auto-memory。Codex 另有 `.codex/config.toml`（`workspace-write`、`approval_policy = "never"`）。

## 目前教材狀態

課程主大綱：`生成式AI應用開發_16周課程大綱.md`（實際 18 週，含 16 週授課與第 17、18 週自主學習）。Notebook 只保留「學生版」與「教師版」。

### 第 1 週（`week01/`）
- 原始：`生成式AI應用開發_第01週教材.md`、`生成式AI應用開發_第01週投影片.md`／`.html`（21 頁）。
- **現行**：語音增補修訂版三檔（23 頁 Marp），紀錄 `第01週_語音增補修訂與Colab檢視紀錄.md`。

### 第 2 週（`week02/`）
- `..._第02週_Python複習_學生版／教師版.ipynb`：各 63 cells；含 with／context manager、type hints 快速讀法、「3-3 用函式指定排序規則與 lambda」。教師版保留 18 個既有已執行／含輸出 cells。

### 第 3 週（`week03/`）
- OpenAI／Gemini／Claude API 入門學生版／教師版（OpenAI 為主線；Gemini 各 33 cells）。
- `生成式AI應用開發_第03週投影片.md`（25 頁 Marp，OpenAI 主線，不提第 4 週）與 `.pdf`。

### 第 4 週（`week04/`）
- Codex：`..._Prompt_Engineering實作教材_學生版／教師版.ipynb`（40 cells）、`..._實作教材_修訂版_...`、**`..._實作教材_150分鐘修訂版_...`（現行，72 cells）**，紀錄 `第04週_150分鐘修訂版_修訂與驗證紀錄.md`。
- Claude：`..._Prompt_Engineering_學生版／教師版_Claude生成.ipynb`（35 cells）。

### 第 5 週（`week05/`）
- Codex：`..._對話狀態_Streaming與聊天機器人實作教材_學生版／教師版.ipynb`（現為 42 cells）、**`..._150分鐘修訂版_...`（現行，63 cells）**，紀錄 `第05週_150分鐘修訂版_修訂與驗證紀錄.md`。
- Claude：`..._對話與Streaming_學生版／教師版_Claude生成.ipynb`（33 cells）。

### 第 6 週（`week06/`）
- Codex：`..._Structured_Outputs_JSON_Schema與資料抽取實作教材_學生版／教師版.ipynb`（40 cells）、**`..._150分鐘修訂版_...`（現行，70 cells）**，紀錄 `第06週_150分鐘修訂版_修訂與驗證紀錄.md`。
- Claude：`..._Structured_Outputs與資料抽取_學生版／教師版_Claude生成.ipynb`（31 cells）。

### 第 7 週（`week07/`）
- Codex（正式）：`..._Streamlit_Web_App入門實作教材_學生版／教師版.ipynb`（各 40 cells）＋ `week07_streamlit_app/`。
- Claude：`..._Streamlit_Web_App入門_學生版／教師版_Claude生成.ipynb`（40 cells）＋ `week07_streamlit_app_claude/`。
- `生成式AI應用開發_第07週_Git實作教材.md`：GitHub Desktop／GitHub／Community Cloud 部署補充講義。

### 第 8 週（`week08/`，期中個人小專題）
- 規劃：`..._第08週_期中個人小專題_內容規劃.md`（七項決策定案）。
- Codex（正式）：`..._專題說明書.md`、`week08_midterm_starter/`、`week08_midterm_example_summarizer/`（JSON Schema + `strict`）。
- Claude：`..._專題說明書_Claude生成.md`、`week08_midterm_starter_claude/`、`week08_midterm_example_summarizer_claude/`（Pydantic `responses.parse()` + `output_parsed`）。

### 第 9 週（`week09/`）
- Codex（正式）：`..._文件處理與資料前處理實作教材_學生版／教師版.ipynb`（各 36 cells）＋ `week09_document_processor/`。
- Claude：`..._文件處理與資料前處理_學生版／教師版_Claude生成.ipynb`（36 cells）＋ `week09_document_processor_claude/`。
- 比較：`..._第09週_文件處理_Claude與Codex版比較.md`。

### 第 10 週（`week10/`）
- Codex（正式，**已產出**）：`..._Embedding與語意搜尋實作教材_學生版／教師版.ipynb`（各 34 cells）＋ `week10_semantic_search_app/`（`requirements-chroma.txt` 為 ChromaDB 選讀安裝入口）。
- Claude：`..._Embedding與語意搜尋_學生版／教師版_Claude生成.ipynb`（31 cells）＋ `week10_semantic_search_claude/`。
- 比較：`..._第10週_Embedding與語意搜尋_Claude與Codex版比較.md`（2026-08-04）。

### 第 11 週（`week11/`）
- Codex（正式）：`..._RAG基礎與文件問答實作教材_學生版／教師版.ipynb`（各 40 cells）＋ `week11_rag_app/`。
- Claude：`..._RAG基礎與改良_學生版／教師版_Claude生成.ipynb`（32 cells）＋ `week11_rag_qa_claude/`。
- 比較：`..._第11週_RAG_Claude與Codex版比較.md`。

### 第 12 週（`week12/`，已於 2026-09-18 提交 `ed000e8`）
- Codex（正式）：`..._多模態應用_Vision_API與圖片理解實作教材_學生版／教師版.ipynb`（各 40 cells）＋ `week12_vision_app/`。
- Claude：`..._Vision_API與圖片理解_學生版／教師版_Claude生成.ipynb`（40 cells）＋ `week12_vision_app_claude/`。
- 比較：`..._第12週_Vision_Claude與Codex版比較.md`。`sample_data/*.png` 未納入版控（由 `create_demo_receipt.py` 產生）。

### 共用
- `docs/課堂環境與部署指南.md`、`environments/classroom-windows-py312.txt`、`scripts/`（見上方腳本入口）、`skills/course-material-authoring/`。

## 已完成的重要決策（各週主線，同步自 Codex）

- **第 1 週**：API 費用由學生自行負擔，課程不提供免費額度；教師開課前依預計呼叫、token 與當時官方價格公告預估與建議上限，作業與專題另訂上限；區分消費提醒與硬性上限。課綱第十八節同步，移除固定新台幣估算。
- **第 2 週**：API 開發前的 Python 快速複習（函式、f-string、list／dict、type hints、with、lambda／sorted key、JSON、例外處理、API key 管理、公開 API 呼叫）；with 只講入門心智模型；第六節含 Colab Secrets、PowerShell、`setx`、`export` 等金鑰設定方式。
- **第 3 週**：OpenAI Responses API（`client.responses.create()`、`response.output_text`、`previous_response_id`）；預設模型 `gpt-5.4-mini`。Gemini 用 `google-genai`、`client.interactions.create()`、`previous_interaction_id`（2026-09-15 補明 `system_instruction` 每輪重送、`store=false` 不能用前次 ID）；Claude 用 `client.messages.create()` 並送完整 history。練習 A 批改助教、B usage 與費用、C 自訂角色。
- **第 4 週**：OpenAI 主線；system prompt、任務拆解、格式控制、few-shot、`compare_prompts()`，四大功能 summarize／classify／rewrite／answer_question（只依參考資料回答，為第 11 週 RAG 雛形）。150 分鐘修訂版見上表。
- **第 5 週**：獨立請求、`previous_response_id`、手動 history、有限視窗、重要事實記憶、usage、reset、Streaming（處理 `response.output_text.delta`、`response.completed`、`error`；完成事件後才更新 ID 與 transcript）；`run_console_chat()` 預設註解。
- **第 6 週**：JSON Schema first（`text.format` + `json_schema` + `strict` + `json.loads()`），Pydantic `responses.parse()` 為補充，不採 Claude 版 Pydantic-first；helper 含 refusal／空輸出檢查；保留三層讀法等可讀性橋接。
- **第 7 週**：Streamlit Web App 入門（非 Git）；notebook 講解 + VS Code 專案；聊天採手動有限 history（最近五輪、每輪重送 instructions），只在完成且非空時保存訊息配對，串流辨識 completed／error／failed／incomplete（2026-09-15 修正）。
- **第 8 週**：說明書 + starter + 教師 demo；七項決策（2026-07-21）：①對齊 Codex 第 7 週；②Claude 產出加 `_claude`；③部署只加分、期末才強制；④結構化輸出為硬性最低要求；⑤三題目＋開放自訂；⑥rubric 30/25/20/10/15、API key 外洩一票否決；⑦專題設計表內嵌說明書。2026-09-15 兩個 Codex `app.py` 補 refusal → incomplete（區分長度限制／內容過濾）→ 其他非完成狀態 → 空輸出／`json.loads()` 的失敗分流。
- **第 9 週**：六層管線（輸入→格式路由→抽取→清理→chunking→應用），本機確定性處理、AI 摘要按鈕觸發；字元滑動視窗 + overlap 為基礎，段落優先切割為必做練習；先複習 type hints；上傳上限 8 MB（`.streamlit/config.toml`）。
- **第 10 週**：Codex 正式主線為 `list[dict]` + NumPy + cosine 的最小索引，OpenAI Embeddings 為主動開啟的付費模式；ChromaDB 只作 preview／選讀、FAISS 只作概念比較，皆非必要依賴（Claude 版為 ChromaDB-first 參考）。
- **第 11 週**：ChromaDB 為必要向量庫（`EphemeralClient()`），教 Retrieval、context、來源引用、證據不足拒答、基本評估；索引與生成是兩個明確操作；文件內容視為不可信任資料。2026-08-11 加入 `evaluate_retrieval()`（檢索層）與 `evaluate_rag_answer()`（生成層）區分。FAISS、持久化、hybrid、reranking 留進階。
- **第 10、11 週 ChromaDB 設定（2026-09-15）**：Codex 正式版改用 `configuration={"hnsw": {"space": "cosine"}}`，來源存於 `metadatas`；Claude 參考版未改（見「Claude 版與 Codex 已知差異」）。
- **第 12 週**：Responses API `input_image` + Base64 data URL；本機 signature + Pillow 驗證格式、尺寸、像素、非動態 GIF，8 MB 上限；表單按鈕觸發 API；收據／表單沿用 JSON Schema strict；detail 只提供 `auto`／`low`／`high`；`store=False` 不代表圖片未傳送；所有文字數字需人工回看原圖。

## 課堂環境（2026-09-16，Codex 建立）

- 第 7–12 週正式 App 的 requirements 固定直接依賴，基準 Windows x86_64／Python 3.12.13、Streamlit 1.63.0、OpenAI SDK 2.49.0、python-dotenv 1.2.3、NumPy 2.5.3、pandas 3.0.5、pypdf 6.18.1、python-docx 1.2.0、ChromaDB 1.5.9。
- 完整快照 `environments/classroom-windows-py312.txt`，不可直接當 Linux 雲端 lock。Streamlit 1.46 起支援入口程式旁的 `.streamlit/config.toml`，從 repo 根目錄或 App 目錄啟動皆可載入。
- 第 12 週在現有 Windows／Python 3.14 `.venv` 實跑；課堂 Python 3.12 乾淨環境尚未對第 12 週建立。
- Claude 版專案的 requirements 未依此固定（僅 Codex 正式版同步）。

## Claude 版專屬紀錄

### 第 3 週投影片
- `week03/生成式AI應用開發_第03週投影片.md`：25 頁 Marp，Claude 產出；內文移除第 4 週前向指涉，擴充 Gemini／Claude API 差異（對照表、程式寫法、多輪對話、選用建議）。

### 第 4～6 週 Claude 版
- 第 4 週：35 cells，四大功能與課堂練習（A 會議記錄、B few-shot 垃圾郵件、C 選做 prompt 測試）保留 TODO。
- 第 5 週：33 cells，方法 A／B 比較、`ChatSession`（`_trim()`、`reset()`）、`stream_reply`、`chat_bot()`（教師版預設註解）；練習 A 英文練習夥伴、B `max_turns=1` 遺忘、C 累計 token。2026-07-14 比較結論：Claude 版需補 API 失敗不污染 history、空白輸入驗證、Streaming 接上 history；正式主線已定為 Codex 版，這三項修正僅在需要備援版時套用。
- 第 6 週：31 cells，Pydantic-first；練習 A `ResumeInfo`、B 巢狀 `OrderInfo`、C `extract_with_retry()`；demo cell 用 `print(model)` 避免學生未完成 TODO 時連鎖錯誤。其優點（欄位驗證表、`MeetingMinutes`、`extract_structured()`、refusal 提醒）已被 Codex 正式版吸收。

### 第 7 週 Claude 版
- `%%writefile` 漸進產生 `app_1_hello.py`→`app_4_chat.py`，含 Colab localtunnel 備援；secrets 雙軌 `.env` + `st.secrets`（`get_secret()`）；練習 A 側邊欄 system prompt、B 翻譯／分類表單、C 累計成本。`week07_streamlit_app_claude/` 通過 `py_compile`，付費 API／實跑未執行。

### 第 8 週 Claude 版
- 說明書反映七項定案；兩專案 helper 對齊 Codex 第 7 週（`get_secret`／`create_client`／`ask_ai`／`stream_ai`），結構化輸出改用 Pydantic；Codex 正式版已吸收其「真 structured output」要求、安全紅線、optional `stream_ai()`、檔案上傳與串流摘要示範。

### 第 9 週 Claude 版（2026-07-31）
- helper 對齊 Codex：`decode_text_bytes`（utf-8-sig/utf-8/cp950）、`extract_pdf_text`（`[第 N 頁]`）、`extract_docx_text`、`extract_csv_text`（限 200 列）、`extract_text`、`clean_text`、`chunk_text`、`get_secret`、`summarize_document`。
- 學生版 6 TODO（`clean_text`／`chunk_text`／`summarize_document` + A `chunk_by_paragraph`／B `build_document_report`／C `challenge_plan`），graceful degradation；`RUN_PAID_API=False` 守門。教師版本機程式實跑通過。

### 第 10 週 Claude 版（2026-08-04）
- helper：`get_embedding(text, offline=)`、`embed_texts`、`cosine_similarity`、`search_chunks`、`build_chroma_collection`、`query_chroma`；ChromaDB-first（Codex 正式版改為 NumPy-first）。
- 差異化：離線假 embedding `local_demo_embed()`（字元 + bigram + 空白斷詞雜湊），明確標註「非真語意」；Codex 正式版已吸收此概念。
- 學生版 6 TODO（`cosine_similarity`、`get_embedding` 真 API 分支、`search_chunks`、A `build_chroma_collection`、B `query_chroma`、C `challenge_plan`）。

### 第 11 週 Claude 版（2026-08-11）
- helper 依使用者裁示 (a) 對齊 Codex `rag_utils`：`build_rag_context`(→str)／`build_rag_prompt`／`generate_rag_answer`／`format_sources`(→list)／`evaluate_rag_answer`／`answer_from_hits`，常數 `DEFAULT_GENERATION_MODEL`／`INSUFFICIENT_EVIDENCE_MESSAGE`；hits 為扁平結構。
- TODO：核心 `build_rag_context`／`answer_from_hits`（graceful）+ 練習 A `evaluate_retrieval`／B `filter_hits_by_score`（`NotImplementedError`）／C `challenge_plan`。
- 品質修正（2026-08-11）：第 9–11 週 notebook `cell_type` 由 `"md"` 改 `"markdown"`；學生版 `run_local_checks()` 改為註解；`app.py` 索引簽章用 `hashlib.sha256(file_bytes)`；按「建立／更新索引」按鈕才建索引；README 更新。`build_rag_context` 只對實際保留的非空片段連續編號。

### 第 12 週 Claude 版（2026-09-16）
- helper 一開始即對齊 Codex `vision_utils.py`：`detect_image_mime`／`validate_image`／`image_to_data_url`／`build_task_prompt(mode, question)`／`get_refusal_reason`／`require_completed_response`／`analyze_image(file_bytes, *, mode, question, detail, model)`／`RECEIPT_SCHEMA`／`get_secret`／`create_client`；Notebook 的 given helper 由 builder 以 `inspect.getsource` 從專案取出。
- 學生版 6 TODO（核心 `validate_image`／`build_task_prompt` graceful + A `choose_detail`／B `normalize_receipt`／C `evaluate_vision_answer` 用 `NotImplementedError` + D `challenge_plan`）。
- 差異化：離線示範模式 `analyze_image(..., offline=True)`（`OFFLINE_DEMO_NOTICE`）、`build_request`／`preview_request`、模糊旋轉收據、練習 helper 放進專案、Claude API 圖片輸入對照表（選讀）。
- 驗證：兩版全部 code cell 離線依序執行 0 錯誤、3 個 .py `py_compile`、`vision_utils` 煙霧測試、Streamlit `AppTest`。**本機已設定 `OPENAI_API_KEY`，曾意外真實呼叫一次 `analyze_image`；之後測試一律清空金鑰。**

### Claude 版與 Codex 已知差異（未同步，僅記錄）
- 第 10、11 週 Claude 版 `embedding_utils.py:183` 仍用 `create_collection(name, metadata={"hnsw:space": "cosine"})`；Codex 正式版已改 `configuration={"hnsw": {"space": "cosine"}}`。
- 第 11 週 Claude 版 embedding 層函式名保留 `build_chroma_collection`／`query_chroma`，未改成 Codex 的 `build_chroma_index`／`query_chroma_index`（刻意維持與第 10 週 Claude 版一致）。
- 第 12 週 Codex 版 Notebook 與專案函式名不一致（`validate_upload`／`analyze_image_bytes`／`extract_receipt` vs `validate_image`／`analyze_image`）；比較文件建議 Codex 統一並吸收模糊測試圖、練習 helper 放進專案。
- Claude 版各週 App requirements 未固定版本、未納入 `scripts/verify_classroom_environment.py`。
- 第 2、5、10 週 Codex 正式版的 2026-09-22 lambda／callback／sorted 補強、第 7 週 history 修正、第 8 週失敗分流等，均未回補至 Claude 版。

## 編輯與驗證原則（同步 Codex 現行規則）

- 修改 notebook 時用 Python `json` 模組讀寫 `.ipynb`，不用全文字串替換。
- **輸出 notebook 使用 `json.dumps(..., ensure_ascii=False, indent=1)`**，保留可讀繁體中文；寫入後必須重新解析 JSON 並檢查亂碼（取代早期為避免 Colab／Windows 中文變 `?` 而使用的 `ensure_ascii=True`）。
- 修改學生版時保留 TODO，不貼回教師版答案；教師版可保留完整答案與示範程式，不殘留真正待完成的 TODO。
- 生成或修改程式碼時加入繁體中文教學型註解與結構化 docstring（目的、參數、回傳、可能錯誤、教學重點）；避免逐行翻譯明顯語法。
- Markdown 可用少量 emoji、HTML 提示框與 `<font color="..."><b>…</b></font>`（Colab 對 CSS `style` 支援不穩），避免過度裝飾；callout 只放安全／成本／幻覺等紅線。
- 每次生成或修改某一週教材後，同步更新 `PROJECT_MEMORY.md` 與本檔的教材狀態、進度、決策與下一步，並保留原始教材、不自動改動其他週次。
- 每次修改 notebook 後至少檢查：
  - JSON 可解析；每個 cell 的 `cell_type` 只能是 `"markdown"` 或 `"code"`（曾因 builder 寫成 `"md"` 導致第 9–11 週 Claude notebook 失效）。
  - cell ID 存在且唯一；`outputs` 清空、`execution_count` 為 `null`（另有要求除外）。
  - 普通 Python code cell 通過 `ast.parse()`（排除 magic 與寫入非 Python 檔的 cell），無 SyntaxWarning。
  - 無大量 `?`、`�` 等亂碼；無疑似 API key 或個資。
  - 學生版主要練習保留 TODO 且無答案洩漏；學生版「Run All」不中斷（`run_local_checks()` 等自我檢查要註解並附說明）。
- Streamlit 專案：`.py` 通過 `py_compile`；requirements／`.env.example`／`.gitignore`／README／secrets 範例一致；表單或按鈕避免 rerun 重複觸發付費 API；無金鑰能做的 import／啟動檢查就執行，真實金鑰測試未執行要如實標示。
- 本機有真實 `OPENAI_API_KEY`：離線測試前先清空該環境變數。

## 模型與環境變數

- OpenAI 預設模型：`gpt-5.4-mini`（`OPENAI_MODEL` 可覆蓋）；Embeddings：`text-embedding-3-small`。
- Gemini 預設模型：`gemini-3.5-flash`（`GEMINI_MODEL`）。
- Claude 預設模型：`claude-haiku-4-5`（`CLAUDE_MODEL`）。
- 若任一預設模型在上課帳號不可用，課前改成實際可用模型。

## 最近工作進度（新→舊，同步自 Codex；細節見 `PROJECT_MEMORY.md` 與各週紀錄）

- 2026-11-10：Claude 另存第 12 週「圖片理解與Vision_課堂簡化版_修訂版」（雙版各 33 格、`week12_vision_revised/`、修訂版導讀、build／verify_week12_revised.py）。
  - 內容：接第 11 週，方法比較改選讀；Notebook 自動找到範例圖；送出前預覽與共用 ask_vision；示範改為問答 2 題＋抽取 2 張；教師實測紀錄；B 逐欄對照人工基準；App 收據抽取不顯示問題欄；金鑰本機與雲端皆可。
  - 狀態：原版未改；離線驗證通過，真實 API 0 次。
- 2026-11-10：依使用者要求補強第 10、11、13 週修訂版金鑰讀取：App 為 Secrets 優先、再讀環境變數，啟動時載入 App 資料夾與入口資料夾的 `.env`；Notebook 先讀 App 資料夾 `.env` 再往上找；第 10、11 週入口同層加 requirements；第 11 週 File Search 無紀錄檔時改讀 Secrets／.env 三個值。三週 verify 通過。
- 2026-11-10：Claude 依相同原則檢視並另存第 11 週「RAG文件問答_課堂簡化版_修訂版」（雙版各 39 格、`week11_rag_revised/`含 resources.py、修訂版導讀、build／verify_week11_revised.py）；資料與 4 題沿用第 10 週修訂版並重用第 10 週三函式、補 RAG 直覺與送出前預覽、離線依問題取證據、引用接受全形與不足句變化、教師實測紀錄、Notebook 與 App 共用 .env 與資源紀錄、resources.py 加 --document。原版未改；離線驗證通過，真實 API 0 次。
- 2026-11-10：依使用者反映「code cell 間相互關係太緊密」，第 11 週修訂版改為 45 格：offline_evidence／real_evidence 同格式、context_result 判斷 A、open_client()、自行建置拆 8-1 找證據／8-2 回答、File Search 拆 9-1 確認索引／9-2 問答、教師紀錄跑一路也能存；格首名稱加短說明、先備只寫直接需要的格子（notebook_cell_notes 的 glossary／direct_prereq 選項，僅第 11 週啟用）。App 未改；第 9～13 週 verify 全過，0 次真實 API，未 commit。
- 2026-11-10：依使用者「內容太複雜，請重新規劃」與「只留離線與自行建置、少防呆」，第 11 週修訂版重寫為 39 格（程式約 240 行、11 函式）：主線只教自行建置 RAG，File Search 改第 12 節選讀概念比較，移除 resources.py 與 File Search 程式；check_answer 四種判斷；App 約 220 行。verify 重寫全過，0 次真實 API，未 commit。
- 2026-11-10：Claude 依相同原則檢視並另存第 10 週「課堂簡化版_修訂版」（雙版各 32 格、`week10_semantic_search_revised/`、修訂版導讀、build／verify_week10_revised.py）；資料改用第 9 週 sample.txt 清理後文字並統一 4 題、補語意直覺、離線改寫題對照、教師實測紀錄。原版未改；離線驗證通過，真實 API 0 次。
- 2026-11-10：Claude 依第 13 週相同原則檢視並另存第 9 週「課堂簡化版_修訂版」（雙版各 49 格、`week09_document_revised/`、修訂版導讀、build／verify_week09_revised.py）；更新第 10／11 週銜接、統一範例檔、A 改 re.sub 小示範、新增下載清理後文字。原版未改；離線驗證通過，真實 API 0 次。詳見 `PROJECT_MEMORY.md` 同日段落。
- 2026-11-10：Claude 檢視 Codex 第 13 週課堂簡化版並依使用者要求另存「課堂簡化版_修訂版」（雙版各 32 格、`week13_web_tools_revised/`、修訂版導讀、build／verify_week13_revised.py）；模型改填 search_query、離線協定範例、Skill 對照、來源比對放寬、用語與排版修正。原版未改；離線驗證通過，真實 API 0 次。詳見 `PROJECT_MEMORY.md` 同日段落。注意：本檔其餘段落仍停在 2026-10-13，尚未與 Codex 11 月記憶全面同步。
- 2026-10-13：Claude 依使用者要求同步本檔與 auto-memory 至 Codex 記憶（`842f212`）；第 12 週比較文件更新提交狀態。未改動任何教材內容。
- 2026-10-13：Codex 於 `PROJECT_MEMORY.md` 開頭建立「公司電腦接續摘要」；依使用者指示移除第 5、6 週 150 分鐘雙版的語音銜接預告（code cells 完全不變，各只改一格 Markdown），並移除學生教材中的修訂作業說明。
- 2026-10-12：第 5、6 週 150 分鐘雙版補 Colab 操作、`API_TIMEOUT_SECONDS=60.0`、SDK 版本顯示、Secrets 授權與 runtime 重啟順序；第 5 週 `max_retries=0` 與 `%pip`。第 1 週另存語音增補修訂版（21→23 頁）。第 6 週 150 分鐘修訂版建立（64 cells）後再改善為 70 cells。
- 2026-10-06：確認「講義製作原則」；第 4 週 150 分鐘修訂版 72 cells；第 5 週經全面展開語法（75 cells）後依第 4 週精簡為 63 cells。
- 2026-09-22：第 2 週補 lambda 先備（各 63 cells）；第 5 週補 callback 建立／呼叫時機；第 10 週補 sort／sorted 與 top-k 排序複習。
- 2026-09-16：Codex 與 Claude 各自完成第 12 週；Codex 固定課堂環境並建立部署指南與檢核腳本（2026-09-18 提交）。
- 2026-09-15：第 1 週 API 費用政策與課綱第十八節；第 3 週 Gemini 多輪說明；第 7 週聊天 history／串流完成事件修正；第 8 週 Structured Outputs 失敗分流；第 10、11 週 ChromaDB `configuration` 寫法。
- 2026-08-11：Codex 完成第 11 週並補 `evaluate_retrieval()`；Claude 完成第 11 週並對齊 Codex `rag_utils`，修正第 9–11 週 `cell_type` 與 Run All 中斷。
- 2026-08-04／08-05：Codex 完成第 10 週並寫比較文件；第 9 週註解繁中化、吸收 Claude callout；第 2、9 週補 type hints。Claude 完成第 10 週。
- 2026-07-28～07-31：第 2 週 with 橋接；第 7、8 週程式註解補強；第 8 週虛擬環境步驟；Codex 建立 `skills/course-material-authoring/` 與第 9 週；Claude 完成第 9 週。
- 2026-07-21／07-22：週資料夾重整；第 5–7 週 Codex 主線確立；第 6 週可讀性與 Pydantic 補強；第 7 週 Streamlit 概念導入；第 8 週七項決策定案，兩版產出。
- 2026-07-14／07-15：第 4、5 週兩版比較與整合；第 7 週定位為 Streamlit。

## 下一步建議（同步 Codex，另附 Claude 版項目）

- 第 5、6 週 150 分鐘雙版：在新的 Colab runtime 驗證安裝、Secrets 授權／重啟、一般與串流回應、Structured／Pydantic 成功與失敗及逾時處理，記錄 OpenAI SDK／Pydantic 版本後固定安裝指令，依實測調整 60 秒設定；以教學帳號確認第 6 週 G、A、B/C 流程與授課時間。
- 第 12 週語音輸入與輸出增補及主課綱同步規劃（尚未開始，需使用者指定）。
- 上傳第 3、4、6 週學生版到 Colab 測試顯示與 API 執行；產生第 3、4、6 週投影片或講義版 Markdown；整理 OpenAI／Gemini／Claude 三版一頁對照表。
- 第 7 週：以測試用 key 啟動 `week07/week07_streamlit_app/`，用兩輪追問、清空紀錄、串流／非串流切換確認真實行為。
- 第 8 週：分別執行 starter 與 example summarizer，確認 structured output 與畫面。
- 第 9 週：以文字型 PDF、掃描 PDF、含表格 DOCX、UTF-8／CP950 CSV 測 reader 與錯誤訊息，再測 Streamlit chunk 參數、預覽、JSON 下載與按鈕式摘要。
- 第 10 週：先用 `sample_data/ai_course_faq.md` 跑離線索引與 top-k，再關閉離線模式測真實 Embeddings；ChromaDB preview 需安裝 `requirements-chroma.txt`。
- 第 11 週：依 `docs/課堂環境與部署指南.md` 用 Python 3.12，先用 `sample_data/course_handbook.md` 測離線 embedding、ChromaDB、有答案／無答案／提示注入三種問題，再測真實 API，確認 `[來源 n]` 對應 UI 實際 chunk；再評估 Community Cloud 的 ChromaDB 安裝與記憶體。
- 第 12 週：在 Python 3.12 新環境安裝 `week12_vision_app/requirements.txt`，產生示範收據後測四種模式與錯誤分流，再以測試 key 檢查真實 Vision 回應、detail 差異與 usage；Colab、瀏覽器與 Community Cloud 驗證；只用無敏感資料。
- （Claude 版，選做）若要讓 Claude 參考版與正式版一致：第 10、11 週 ChromaDB 改 `configuration` 寫法、固定 requirements 版本；第 12 週建議 Codex 吸收的項目見比較文件第五節。Claude 版目前只作比較／備援，未經使用者指示不主動改動。
- 產生第 4～12 週投影片。
