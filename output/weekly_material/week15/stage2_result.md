首版教材已產生，但**尚未全部驗收通過**：環境禁止連線 PyPI，MCP SDK 無法安裝，因此真正 stdio 整合與預錄備援仍未完成。

新增19個檔案：

- `scripts/build_week15.py`、`scripts/verify_week15.py`
- `scripts/templates/week15_mcp_client.py`、`week15_mcp_server.py`
- 第15週學生／教師 Notebook及同名閱讀版 Markdown，共4檔
- [教師導讀](<E:/Git Repos/115_1_GenAI-App-Development-Tutorial/week15/第15週_教師導讀與驗證紀錄.md>)、上線驗收表、B判讀與測試紀錄
- `week15/mcp_demo/`：`client.py`、`client_student.py`、`server.py`、`fixture.json`、`requirements.txt`、`README.md`、`.gitignore`、`protocol_illustration.json`

驗證結果：

- 雙版各 **21格：14文字、7程式**；僅A答案與B提示不同。
- build成功；離線verify通過 **156項檢查**，包含AST一致、A錯解攔截與子程序網路隔離。
- 完整verify因缺SDK退出碼1；真正SDK整合 **0次**，Mock API **0次**，真實付費API **0次**。
- 固定目標為 `mcp==1.26.0`，**尚未安裝實測**；手寫協定示意未冒稱預錄。
- 未驗證：真正MCP傳輸及預錄、Colab、真人瀏覽器、Cloud／Secrets、Render與試教。

課綱入口及 `PROJECT_MEMORY.md` 最前方紀錄已更新；原規劃、其他週教材與共用模組未修改，未commit或push。

