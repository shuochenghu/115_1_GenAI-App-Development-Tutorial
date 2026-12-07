# 給Codex的提示範本

使用前替換`{NN}`（兩位數週次）、`{週名}`（課綱上的週主題）與`{使用者補充}`（沒有就刪掉那一行）。存成`output/weekly_material/weekNN/stageX_prompt.md`後，用stdin傳給`codex exec`。

Codex會自己讀`AGENTS.md`，所以範本只寫本次任務與界線，不重複專案規則。

---

## 規劃（stage1）

```text
請製作第{NN}週「{週名}」的教材規劃，目前只做規劃，不製作Notebook、App或build／verify。

開工前依AGENTS.md：讀PROJECT_MEMORY.md、skills/course-material-authoring/SKILL.md與references/conventions.md、課綱第{NN}週，以及第{NN-1}週現行修訂版（有修訂版先看修訂版）的教師導讀與Notebook。

產出：week{NN}/生成式AI應用開發_第{NN}週_{週名}_教材規劃.md，內容包含：
- 學習目標、與第{NN-1}週的銜接、往第{NN+1}週的鋪路
- 一條課堂主線；替代做法放選讀
- 150分鐘時間表（必做／擇一／選讀分開）
- 學生A（唯一程式TODO）與B（判讀活動）
- 每個活動的真實API請求次數與上限
- App形式、下載紀錄與Notebook的N-1讀回格
- 預計程式規模，並與第{NN-1}週比較
- 驗證計畫

完成後在PROJECT_MEMORY.md最前面新增一節「第{NN}週教材規劃（日期，Codex）」。

界線：不呼叫真實付費API；不修改其他週的教材與共用模組；不commit、不push。若需要網路查官方文件卻無法連線，請在最後回報中列出沒查到的項目。
{使用者補充}

最後回報請列出：新增或修改的檔案、主要設計決策、驗證過的項目、沒驗證的項目。
```

## 規劃修改（stage1b）

```text
第{NN}週教材規劃需要修改。請讀week{NN}/生成式AI應用開發_第{NN}週_{週名}_教材規劃.md與PROJECT_MEMORY.md中的第{NN}週規劃一節，依下列意見修改規劃檔，並在PROJECT_MEMORY.md那一節補上修改紀錄：

{使用者意見，逐條列出}

界線同前：只改規劃，不呼叫真實付費API，不改其他週，不commit、不push。最後回報改了什麼。
```

## 首版（stage2）

```text
請依week{NN}/生成式AI應用開發_第{NN}週_{週名}_教材規劃.md（使用者已同意）製作第{NN}週教材首版。

開工前依AGENTS.md讀PROJECT_MEMORY.md、教材製作技能與慣例，並參考第{NN-1}週現行修訂版的build／verify寫法。

產出：
- scripts/build_week{NN}.py（必要時加scripts/templates/下的共用核心）與scripts/verify_week{NN}.py
- 由build產生的學生版／教師版Notebook與同名閱讀版Markdown（穩定ID前綴w{NN}-，清空輸出）
- week{NN}/week{NN}_*/雙版App、requirements.txt、.env與Secrets範本、README
- 手寫的week{NN}/第{NN}週_教師導讀與驗證紀錄.md
- 課綱第{NN}週入口連結

要求：
- 程式格首行寫「# 用途：…；先備：…；N次API」；跨格名稱用scripts/notebook_cell_notes.py產生
- Notebook與App共用的函式AST相同，並由verify檢查
- App讀本機.env與Streamlit Secrets；Notebook讀App資料夾.env與Colab Secrets
- App有下載時，Notebook加N-1讀回格（0次API、自帶import、讀拖進Colab檔案窗格的Path）
- 測試時清空OPENAI_*，用真實SDK加httpx.MockTransport離線驗證；App用AppTest

完成後執行build與verify直到全部通過，並在PROJECT_MEMORY.md最前面新增一節「第{NN}週…首版（日期，Codex）」。

界線：不呼叫真實付費API；不修改其他週的教材與第9～13週共用模組；不commit、不push。
{使用者補充}

最後回報請列出：新增的檔案、雙版格數、verify結果（模擬API次數）、真實API次數、沒驗證的項目。
```

## 首版修正（stage2-fix）

```text
第{NN}週首版的驗證沒有通過。請只修正下列問題，修改build／verify或模板後重建，再跑verify到通過，並在PROJECT_MEMORY.md第{NN}週首版一節補上修正紀錄：

{錯誤摘要：指令、失敗的檢查、錯誤訊息的關鍵行}

界線同前：不呼叫真實付費API，不改其他週，不commit、不push。最後回報改了什麼，以及verify結果。
```
