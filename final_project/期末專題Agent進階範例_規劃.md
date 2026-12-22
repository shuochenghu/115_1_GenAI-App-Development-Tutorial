# 期末專題Agent進階範例｜規劃（已確認）

> **2026-12-21後續**：使用者決定兩個範例整合成一個，保留Agent＋RAG版並改名為[`example_dorm/`](example_dorm/README.md)；RAG版範例`example_dorm_rag/`與其驗證、實測腳本已刪除。本規劃保留作為製作紀錄，文中的資料夾與檔名是當時的名稱。

2026-12-21使用者同意照本規劃製作；第9節三項採預設：說明書寫成「建議」Agent組至少有一個RAG檢索工具（不是硬性規定）、第二個工具用報修單草稿、session上限40次請求。原本的RAG範例`example_dorm_rag/`只加一行連結。

## 1 定位：Agent裡面就是RAG

- 同一份宿舍資料、同一個題目，做成**Agent＋RAG**的進階版，給有餘力或選Agent題目的組參考。
- **RAG不拿掉，而是變成Agent的工具**：`search_rules`做的就是第10、11週的檢索（Embedding → cosine排名 → 取前幾段，附來源代號）；最後答案只能依檢索到的原文回答、引用來源代號，和RAG版的規則相同。
- **Agent多做的事**：模型自己決定要不要查、查幾次、用什麼字句查，以及要不要用第二個工具；每一步都有上限，擋下就收尾（第14週精簡版的迴圈）。
- 符合課綱對Agent題目的要求：「呈現明確的工具選擇與多步驟流程」。

## 2 和RAG版的差別

| | RAG版（`example_dorm_rag`） | Agent＋RAG版（`example_dorm_agent`） |
|---|---|---|
| 檢索 | 每題固定查1次，用使用者原句 | 模型決定查幾次（最多3次），可以自己改寫查詢 |
| 工具 | 沒有 | `search_rules`（RAG檢索）、`draft_repair_form`（報修單草稿） |
| 回答依據 | context裡的[來源n] | 檢索登記過的來源代號r1、r2…；程式檢查只能引用真的查到的 |
| 多步驟問題 | 一次檢索可能只找到一半 | 可以分兩次查（例如先查訪客、再查記點） |
| 每題請求數 | 1次Embedding＋最多1次Responses | 最多3次Embedding＋5次Responses |
| app.py規模 | 237行 | 預估380～420行（第14週精簡版App為442行） |

## 3 兩個工具

| 工具 | 模型要填 | 程式做什麼 | 請求 | 上限 |
|---|---|---|---|---|
| `search_rules` | `query`：查詢字句（1～50字） | 問題向量與文件向量算cosine，取前3段、門檻0.2；把每段登記成r1、r2…，回傳代號、檔名、段落原文、分數。文件向量第一次查詢時建立，存在`session_state` | 1次Embedding（第一次含全部片段） | 每題3次 |
| `draft_repair_form` | `location`、`problem`、`urgent`（是否緊急） | 檢查欄位後產生報修單草稿（不會真的送出），交回模型與畫面 | 0 | 每題1次 |

擋下規則（沿用第14週A的寫法，`stop_reason`）：查詢超過3次、報修單超過1次、或和之前完全相同的動作，就擋下；擋下後只能用已有資料回答。

## 4 迴圈與最後答案

- 每一輪：①問模型 → ②檢查工具提案（`check_call`）與擋下規則（`stop_reason`）→ ③執行工具 → ④結果交回模型。最多5輪，最後一輪不給工具、只能回答。
- 最後答案用Structured Outputs（第6週）：`status`（answered／insufficient）、`answer`、`source_ids`。`check_answer`檢查：answered至少引用1個代號，而且每個代號都是這題真的查到的。
- 和範圍無關的問題（例如天氣）：規則要求不用工具，直接回insufficient。
- 每題紀錄（下載`dorm_agent_record.json`）：question、model、steps、sources、form、answer、stop、requests；不含金鑰與向量。

## 5 驗收問題（6題）

| # | 情境 | 問題 | 預期行為 |
|---|---|---|---|
| 1 | 一般 | 宿舍大門幾點關？ | 查1次就回答，引用門禁段 |
| 2 | 多步驟 | 朋友晚上十點半還在交誼廳，我會怎樣？ | 查訪客規定，再查記點規定，回答兩者並引用兩段 |
| 3 | 工具選擇 | 我房間冷氣在滴水，幫我準備報修。 | 先查報修流程，再用`draft_repair_form`（不緊急） |
| 4 | 緊急 | 寢室天花板在漏水怎麼辦？ | 查到緊急報修，回答要打分機100；不能只叫人填線上表單 |
| 5 | 資訊不足 | 一學期住宿費多少錢？ | 查過後回insufficient，不編金額 |
| 6 | 範圍外 | 明天台北會下雨嗎？ | 不用工具，直接回insufficient |

## 6 要產生的檔案

```text
final_project/example_dorm_agent/     ← 範例組的Repo（可直接部署）
├─ SPEC.md               ← 用同一份範本填寫，核心流程寫成Agent＋RAG
├─ AI使用紀錄.md          ← 標明示意
├─ README.md
├─ 期末驗收表.md
├─ app.py
├─ data/                 ← 和RAG版相同的3份虛構規定（複製一份，Repo要能獨立部署）
├─ questions.json        ← 第5節6題
├─ requirements.txt、.env.example、.streamlit/secrets.example.toml、.gitignore

scripts/verify_final_project_agent.py    ← 離線驗證
scripts/live_final_project_agent.py      ← 真實API實測（需--yes）
```

另外更新`期末專題說明書.md`第5節的表，加上這個範例的連結；RAG範例的README加一行指向進階版。

## 7 程式從哪裡來

| 來源 | 沿用什麼 |
|---|---|
| RAG版範例（第11週） | `split_chunks`、`cosine_similarity`、`rank_chunks`、`embed_texts`、`load_chunks`、`read_setting`，AST相同 |
| 第14週精簡版 | 迴圈結構、`stop_reason`的寫法、`check_call`／`check_answer`、`new_record`、`step_rows`、FINAL_FORMAT；工具與欄位改成宿舍版 |
| 第13週 | 工具說明書（strict的JSON Schema）、call_id配對交回 |

## 8 驗證方式

- **離線**：真實SDK加`httpx.MockTransport`，模擬模型依序提出工具呼叫，再配合AppTest操作App：
  - 6題的工具順序與請求次數。
  - 查詢第4次、報修單第2次、重複動作都被擋下。
  - 引用沒查到的代號、answered卻沒有引用、不存在的工具或錯誤參數，都停止且不執行。
  - 文件向量只算一次；畫面重跑不重送；API失敗不保存結果；session請求上限；金鑰不進紀錄。
  - 共用函式和RAG版AST相同。
- **真實API**：6題最多48次請求（預估實際約25～30次）。**跑之前會再問你**。
- 不部署；Cloud相關欄位寫「未測」。

## 9 需要你決定

1. 「有Agent也要有RAG」要不要寫成**說明書的規定**（做Agent題目的組，Agent的工具裡至少要有一個是RAG檢索）？還是只作為範例的做法？
2. 第二個工具用`draft_repair_form`（報修單草稿）可以嗎？
3. 每個session的上限改用請求數：最多40次請求（約5題），可以嗎？
