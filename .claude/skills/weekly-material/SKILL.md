---
name: weekly-material
description: 本課程一週教材的「Codex產生 → Claude修訂」半自動流程。Claude用codex exec讓Codex寫規劃與首版，再依修訂檢查清單檢視、另存修訂版、重建驗證並更新記憶；中間有兩個關卡等使用者決定。使用者說「/weekly-material NN」、「跑第NN週流程」、「讓Codex先做第NN週再修訂」時使用。
---

# 每週教材流程：Codex產生 → Claude修訂

一週教材分五個階段。⏸ 是關卡：結束這一輪，等使用者回覆後才往下做，不能自己跳過。

| 階段 | 誰做 | 產出 |
|---|---|---|
| 0 盤點 | Claude | 判斷從哪一階段開始 |
| 1 規劃 | Codex | `weekNN/…_教材規劃.md` |
| ⏸ 關卡一 | 使用者 | 同意規劃，或提出修改 |
| 2 首版 | Codex | 雙版Notebook／Markdown、App、build／verify、Codex教師導讀 |
| 3 檢視 | Claude | 修訂建議清單 |
| ⏸ 關卡二 | 使用者 | 選要做的修訂項目 |
| 4 修訂版 | Claude | `_revised`的build／verify、修訂版產物、手寫導讀與README |
| 5 收尾 | Claude | 兩份MEMORY、回報；不commit |

引數是週次（例如`15`）。下文的`NN`是兩位數週次。執行紀錄放在`output/weekly_material/weekNN/`。

## 全程規則

- 依專案`CLAUDE.md`：原版不改、修訂版另存、付費開關預設`False`、測試前清空`OPENAI_*`、不印金鑰。
- **不呼叫真實付費API**。需要實測時，先問使用者。
- **不commit、不push**。Codex的提示也要寫明這一點。
- Codex登入ChatGPT帳號，使用的是方案額度，不會另外按token計費。不過一次首版可能要跑數十分鐘，所以一律在背景執行。
- Codex的沙箱固定用`-s workspace-write`。Codex回報沙箱或權限錯誤時，停下來問使用者，不要自己改成`danger-full-access`或加上bypass參數。
- Codex回報需要網路（例如查官方文件、pip安裝）時，也要問使用者，同意後才加`-c sandbox_workspace_write.network_access=true`重跑。
- Codex寫的`PROJECT_MEMORY.md`章節由Codex負責。Claude只新增自己的章節，不改Codex那一節。
- 每完成一個階段，更新`output/weekly_material/weekNN/status.md`：完成了哪個階段、日期、下一步、待使用者決定的事。換電腦或換session時，從這個檔接續。

## 階段0：盤點

1. 依`CLAUDE.md`的「開工前」：讀`PROJECT_MEMORY.md`前面幾節，確認記憶同步，看`git status`。工作區有未commit的改動時，先告訴使用者，因為Codex也會寫檔。
2. 讀課綱`生成式AI應用開發_16周課程大綱.md`中第NN週的內容，以及第NN-1週現行版本（修訂版優先）的教師導讀。
3. 看`weekNN/`與`status.md`決定起點：
   - 沒有`weekNN/`或沒有規劃檔 → 階段1
   - 有規劃、沒有Notebook → 先確認規劃是否已經被使用者同意（看`status.md`或直接問）→ 階段2
   - 已有Codex首版、沒有修訂版 → 階段3
   - 已有修訂版 → 不跑這個流程，改成在既有修訂版上續改

## 執行Codex（階段1、2共用）

1. 從`references/codex-prompts.md`取出對應的範本，替換NN、週名與使用者補充，存成`output/weekly_material/weekNN/stageX_prompt.md`。
2. 記下執行前的狀態：`git status --short > output/weekly_material/weekNN/stageX_before.txt`。
3. 在背景執行（Bash工具，`run_in_background: true`，在Repo根目錄）：

   ```bash
   codex exec -C . -s workspace-write \
     -o output/weekly_material/weekNN/stageX_result.md \
     - < output/weekly_material/weekNN/stageX_prompt.md \
     > output/weekly_material/weekNN/stageX.log 2>&1
   ```

   跑完會自動通知，不要輪詢。等待期間，告訴使用者正在等Codex，並說明大約需要的時間。
4. 跑完後：
   - 讀`stageX_result.md`，這是Codex的最後回報。
   - 跑`git status --short`，與執行前比對，列出新增和修改的檔案。
   - **確認Codex沒有改到其他週的檔案**。如果改到了，停下來回報使用者，不要自己還原。
   - `stageX.log`可能很大，只在除錯時用`tail`或`grep`查看，不要整份讀進來。

## 階段1：規劃

用`codex-prompts.md`的「規劃」範本執行Codex。完成後向使用者摘要以下幾點：

- 主線，以及放到選讀的項目
- 與第NN-1週的銜接，以及往第NN+1週的鋪路
- 150分鐘時間表
- 學生要做的A／B
- 請求次數上限
- App的形式

然後依`references/revision-checklist.md`的「規劃階段」條目，指出Claude看到的風險，例如主線太多、防呆過多、App太複雜。

⏸ **關卡一**：用wrap_up問「規劃可以進入首版嗎？」，按鈕給「進入首版」和「要修改」。

- 使用者要修改：用「規劃修改」範本再跑一次Codex，然後回到這個關卡。
- 使用者同意：在`status.md`記下同意的日期。

## 階段2：首版

用「首版」範本執行Codex。完成後Claude自己做以下驗證，不能只看Codex的回報：

1. 清空`OPENAI_*`後，執行`.\.venv\Scripts\python.exe -X utf8 scripts/verify_weekNN*.py`。
2. 確認Notebook可解析、輸出已清空、雙版格數一致。用`grep`確認所有`RUN_*`和`SAVE_TEACHER_RECORD`都是`False`。
3. 檢查有沒有疑似金鑰的字串（`sk-`），並跑`git diff --check`。

處理方式：

- verify沒通過：用「首版修正」範本把錯誤摘要交給Codex，最多重試2次。仍沒通過就停下來回報使用者。
- 全部通過：直接進入階段3，這兩個階段之間不設關卡。

## 階段3：檢視（Claude）

逐條套用`references/revision-checklist.md`檢視首版，必要時讀Notebook的程式格與App。

產出`output/weekly_material/weekNN/review.md`，內容依優先順序分成三類：

- **必修**：錯誤，或違反使用者既定規則。
- **建議**：連貫性、說明文字、精簡程度。
- **可不改**

每一條都要寫出位置（格ID或檔案:行）、問題、建議改法，以及影響範圍（Notebook／App／verify／導讀）。

向使用者摘要必修與建議項目。⏸ **關卡二**：問「要依哪些項目做修訂版？」，按鈕給「全部照建議」和「我來挑」。

## 階段4：修訂版（Claude）

依專案`CLAUDE.md`的「修訂版的建置與驗證」：

1. 複製build、verify腳本與模板，檔名加上`_revised`。產物檔名加「修訂版」，App放在`weekNN/weekNN_*_revised/`，格ID前綴用`wNNr-`。
2. **改build腳本後重建，不手改產物**。新增程式格時，要在`CELL_NOUNS`補上名稱。
3. 修改verify，讓它涵蓋本次的修改。反覆執行build和verify，直到全部通過。
4. 確認原版產物與原版的build／verify都沒有被改到，原版verify重跑仍要通過。
5. 手寫修訂版的教師導讀`weekNN/第NN週_修訂版_教師導讀與修訂紀錄.md`，內容包含與首版的差異表、格數、格號、時間表、驗證結果與未測項目。同時更新App的`README.md`。
6. 跑`git diff --check`。

## 階段5：收尾

1. 在`PROJECT_MEMORY.md`和`PROJECT_MEMORY_claude.md`的最前面，各新增一節「第NN週修訂版（日期，Claude Code依使用者要求）」。內容寫做了什麼、主要決策、驗證結果、真實API次數（應為0）、未測項目，以及沒有commit。
2. 更新使用者的自動記憶：新增`weekNN-*.md`，並在`MEMORY.md`加上索引。
3. 更新`status.md`為「完成」。
4. 回報使用者：說明真實API呼叫次數，以及哪些沒測（Colab、Cloud、真人瀏覽器、試教）。用wrap_up提供commit的選項，由使用者決定。

## 使用者中途要求修改

- 規劃階段：交給Codex，用「規劃修改」範本。
- 首版完成、修訂版還沒開始：先記進`review.md`，在階段4一併處理。
- 修訂版已存在：直接在修訂版上續改，不再交回Codex。
