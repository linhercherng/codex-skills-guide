# 工具與服務使用手冊

更新日期：2026-12-05。共 37 項。

本機網址指使用者自己的電腦；本網站沒有代管這些應用服務。各項版本與結果依其註明日期的安裝紀錄。

## ToolJet 3.21.101-ee-lts：本機應用建置平台

用視覺化介面建立內部工具、表單與資料儀表板；本次安裝官方 EE LTS 本機體驗映像。

**使用情境**

在本機啟動可保存資料的應用建置平台，先完成管理員與工作區設定，再由使用者決定要連接的資料來源。

```powershell
& '~/ToolJet/Start-ToolJet.cmd'
```

**操作步驟**

1. 先啟動 Docker Desktop，再雙擊 Start-ToolJet.cmd，開啟 http://127.0.0.1:18195/。
2. 按 Set up ToolJet，自己填寫姓名、Email、密碼並確認條款後建立管理員；本次沒有代填或送出。
3. 完成工作區設定後再使用編輯器；AI、企業授權、SMTP 與 MCP 需另外設定。
4. Stop-ToolJet.cmd 只停止服務；保留 .env 與 tooljet-local-data，勿用 down -v 刪除資料。

**預期得到**

本機設定介面與持久化 PostgreSQL 16；管理員建立與登入後功能尚待使用者完成及驗證。

**安裝與驗證紀錄**

2026-12-05：健康檢查、資料庫、快取與重啟保存通過，Chrome 可顯示管理員表單。未登入的設定階段觀察到一次 Object 錯誤及 session 403／login-configs 404；未測註冊提交與編輯器。尚無有效企業授權，AI／MCP 未設定。

**安裝位置參考**

- 本機安裝位置：`~\ToolJet`

**官方來源**

https://github.com/ToolJet/ToolJet

## Impeccable 4.13.2：設計技能與本機偵測器

用自然語言進行介面審查、改善與設計品質檢查；CLI 偵測器不需要 API Key。

**使用情境**

先手動檢查 HTML 的設計問題，再讓 Codex 以 critique 或 audit 整理建議；只有明確交辦改善時才修改介面。

```powershell
impeccable detect --json ./index.html
```

**操作步驟**

1. 在實際專案內用 $impeccable init 整理背景；它會建立 PRODUCT.md。
2. 用 $impeccable critique 或 audit 指定頁面及檢查範圍，先讀報告再決定修改。
3. 終端可執行 impeccable detect --json ./index.html；退出碼 2 表示有發現，1 才是目標無法掃描。
4. Codex 自動檢查須在 /hooks 信任 Impeccable；本次只確認 hook 設定，沒有代替使用者信任。

**預期得到**

具體的設計問題清單或依交辦範圍改善的介面；模型審查仍需 Codex 執行。

**安裝與驗證紀錄**

2026-12-05：技能與 CLI 4.13.2、引擎 0.1.36；62 條規則可讀，測試樣本 2 項、對照樣本 0 項。引擎雜湊符合官方 manifest，原有 hook 與 config.toml 保留。自動信任、模型審查、URL 掃描及 live 未驗證。

**安裝位置參考**

- 本機安裝位置：`~\Impeccable`
- Codex 全域技能：`~\.agents\skills\impeccable`

**官方來源**

https://github.com/pbakaus/impeccable

原始碼版本：`179c3919db60d1b097268e241c96cd198698a929`

## Microsoft JARVIS／HuggingGPT Lite

由語言模型規劃任務並協調專家模型的研究系統；本機採 Lite 安裝，尚未具備完整雲端推論。

**使用情境**

研究任務規劃與多模型協作架構，先確認本機控制器與網頁，實際推論需補齊憑證及舊介面的遷移。

```powershell
& '~/JARVIS/Start-JARVIS.ps1' -Mode Web
```

**操作步驟**

1. 以 Start-JARVIS.ps1 -Mode Web 開啟網頁，預設 http://127.0.0.1:5188/。
2. 按本機說明在私人設定填入 OpenAI 與 Hugging Face 憑證，不要把金鑰貼進文件或聊天。
3. 後端使用 -Mode Server；原專案的舊 Hugging Face 推論與狀態介面需先遷移。
4. 本機 API 模擬測試只證明控制流程；尚不能據此宣稱影像、語音或真實 AI 推論已可用。

**預期得到**

可啟動的研究環境；真實多模型推論仍需設定與相容性工作。

**安裝與驗證紀錄**

2026-12-01 安裝紀錄：Python 依賴、前端建置與 Chrome 載入通過，/tasks 與 /hugginggpt 使用本機模擬回覆驗證。未設定雲端憑證、未下載專家權重，真實推論未測；本次更新文件沒有重啟重測。

**安裝位置參考**

- 本機安裝位置：`~\JARVIS`

**官方來源**

https://github.com/microsoft/JARVIS

原始碼版本：`7624cf388b47334ff8a0868e7d862dde18cfda86`

## reveal.js 6.0.2：HTML 簡報與週會實作

用 HTML 或 Markdown 製作瀏覽器簡報，展示流程、程式碼與逐步內容，並在講者視窗查看備註。

**使用情境**

在開發週會向協作者介紹股票掃描器改版目標、示意流程與驗收方式；未讀取或修改股票程式，未執行選股或交易。

```powershell
& "~/codex-workspace/outputs/revealjs-demo-20261205/Start-Demo.cmd"
```

**操作步驟**

1. 雙擊 Start-Demo.cmd；已啟動則直接開啟本機介面 http://127.0.0.1:5190/slides.html。
2. 按右方向鍵到第二頁，再按三次 Space 逐項顯示改版條件；繼續播放流程與程式碼頁。
3. 按 Esc 查看總覽，按 S 查看講者備註；備註視窗請使用 HTTP 模式並允許本機彈窗。
4. 複製整個範例資料夾，編輯 slides.html 的 section、內嵌 Markdown 與 aside.notes，樣式放在 theme.css。
5. 分享時保留 assets 和授權檔；基本播放支援直接開 HTML，PDF 可依說明另行匯出但本次未實測。

**預期得到**

得到七頁可播放、可編輯的 HTML 簡報，具備流程、逐步顯示、程式碼與講者備註；不需要 API Key。

**安裝與驗證紀錄**

Chrome 已確認七頁、鍵盤翻頁、逐步顯示、程式碼上色、Markdown、Esc 總覽及 S 視窗中文備註；file 模式可基本播放，操作說明於 1440px／390px 沒有整頁橫向溢出。沒有外部請求。

**安裝位置參考**

- 官方原始碼、依賴與建置產物：`~\reveal.js`
- 可編輯範例與本機資源：`~/codex-workspace\outputs\revealjs-demo-20261205`

**官方來源**

https://github.com/hakimel/reveal.js

原始碼版本：`75dff6f515d2d08df0c32cf2b7328b89425c6f25`

## Windows-MCP 0.8.9＋本機 Unicode 修補

讓 Codex 用自然語言交辦 Windows 視窗、欄位及檔案操作，再讀回結果確認完成。

**使用情境**

升級或重裝後檢查 Unicode 修補是否仍在；需要時只對識別的原版重新套用，留下備份與驗證紀錄。

```powershell
& '~\WindowsMCP\patch-manager\Repair-WindowsMCP.ps1'
```

**操作步驟**

1. 雙擊下方 Repair-WindowsMCP.cmd，或在 PowerShell 執行上方指令；只檢查可加 -CheckOnly。
2. 先核對套件版本、路徑與完整雜湊；已知修補版不重寫，未知版本或內容停止。
3. 需要修補時先備份並核對修補後雜湊，再執行 5 項輸入回歸與新 MCP 唯讀驗證。
4. 查看終端顯示的 report.json；healthy 或 repaired 表示該次驗證通過，其他狀態依完整說明處理。
5. 若實際套用，或剛升級／重裝過套件，請重新連接 windows-mcp；現有 Codex 連線不會由此腳本重啟。

**預期得到**

healthy：已修補並驗證通過；repaired：已重新套用及驗證，需重連 MCP。needs_patch（退出碼 2）需執行修補模式；unsupported（退出碼 3）停止且不覆寫。每次保存 JSON 報告與測試紀錄。

**安裝與驗證紀錄**

8 項防護測試、隔離副本重裝修補、5 項輸入路徑測試及 MCP 21 工具握手／中文檔案讀回通過；PowerShell 5.1 與 CMD 入口均實際跑過。實際安裝已是 healthy，重複執行未改內容或時間戳記。本次沒有重做 GUI；原有記事本、Chrome 與中文標點測試保留。

**安裝位置參考**

- 本機說明與測試資料：`~/WindowsMCP`
- 隔離 Python 環境：`~/AppData/Roaming/uv/tools/windows-mcp`
- CLI 入口：`~/.local/bin/windows-mcp.exe`
- 一鍵維護工具目錄：`~\WindowsMCP\patch-manager`

**官方來源**

https://github.com/CursorTouch/Windows-MCP

原始碼版本：`63f6c09e4c3138262a93fc5f1121f3ef6ec7f37c`

## TUIOSimulator 1.2

為支援 TUIO／OSC 的互動應用產生游標與標記資料；是獨立應用程式。

**使用情境**

在本機為理解 TUIO 的互動應用提供游標與標記封包；不會直接變成 Windows 觸控事件。

```powershell
& '~/TUIOSimulator/Start-TUIOSimulator.ps1'
```

**操作步驟**

1. 啟動 TUIO 接收端，讓它監聽 UDP 3333，再執行上方啟動指令。
2. 設定 Server IP=127.0.0.1、Server Port=3333、Local Port=33333，按播放。
3. 在中央操作區產生游標，或把右側標記拖入；確認接收端收到 /tuio/2Dcur 或 /tuio/2Dobj。

**預期得到**

接收端收到 TUIO 1.1／OSC 封包；傳送與接收埠需分開，座標會依中央操作區換算。

**安裝與驗證紀錄**

2026-11-09 原生畫面與本機 UDP 測試通過，合成游標與 3 號標記確實轉送；實體多點觸控、手動旋轉、第三方接收應用及原始碼重建未測。

**安裝位置參考**

- 安裝主目錄：`~/TUIOSimulator`
- Windows 執行檔：`~/TUIOSimulator/v1.2/TUIOSimulator_win_x86_64/TUIOSimulator.exe`

**官方來源**

https://github.com/gregharding/TUIOSimulator

原始碼版本：`c32a536e9165be56eb2c67dddc06974a642b5364`

## Pake CLI 3.18.0

把網站、單一 HTML 或靜態資料夾包成使用系統 WebView 的 Windows 桌面程式。

**使用情境**

將包含 168 個技能、31 項工具的 HTML 使用手冊包成 SkillsGuideDemo 桌面版，離線閱讀與搜尋；只內嵌單一 HTML，沒有把連結指向的安裝檔或收據一起打包。

```powershell
& '~/codex-workspace\outputs\pake-skills-guide-demo-20261109\artifacts\SkillsGuideDemo.exe'
```

**操作步驟**

1. 開啟下方「手冊桌面版 EXE」，或複製上面的 PowerShell 指令執行。
2. 按 / 前往搜尋欄，輸入 pake，展開 Pake 技能查看操作提示；按「重設」恢復清單。
3. 點左側「深色模式」切換主題；點「03 範例展示」查看內嵌圖表與頁籤。
4. 原手冊更新後，在 PowerShell 執行下方連結的 Build-SkillsGuide.ps1；它會複製最新 HTML，再重新產生同名 EXE／MSI。完整可複製指令見「操作／重做說明」。
5. 這些操作功能已在相同 HTML 的 Chrome 快照驗證；此次原生視窗互動未完成，請依這個範圍解讀結果。

**預期得到**

產生 SkillsGuideDemo.exe 與 SkillsGuideDemo.msi。程式內是 2026-11-09 的手冊快照，原手冊改動不會自動同步，需重打包；收據與安裝檔連結仍指向原本的本機路徑。

**安裝與驗證紀錄**

手冊桌面版已實際建置：EXE 9,639,936 bytes、MSI 4,222,976 bytes，原生 WebView2 已確認載入「168 個技能」手冊。搜尋、重設、深色模式及重載保留、內嵌圖表與鍵盤頁籤，通過同一 HTML 的 Chrome 測試；原生互動未完成驗證，原因包含視窗最小化與偵測到人工操作。首次安裝的 PakeLocalDemo 小頁面另有原生按鈕互動通過紀錄，兩個範例分開標示。重打包腳本僅通過 PowerShell 5.1 語法解析，未再用重做腳本完整編譯一次。

**安裝位置參考**

- CLI 套件：`~\AppData\Roaming\npm\node_modules\pake-cli`
- PowerShell 命令入口：`~/AppData/Roaming/npm/pake.cmd`
- 官方 Codex 技能：`~/.codex/skills/pake/SKILL.md`
- 本機說明與範例：`~\Pake`
- 打包設定 JSON：`~\Pake\examples\demo-app.json`
- 技能手冊桌面版範例資料夾：`~/codex-workspace\outputs\pake-skills-guide-demo-20261109`

**官方來源**

https://github.com/tw93/Pake

原始碼版本：`b90eb3114ea0bb18cbaf77fdb5576a1ff95b565c`

## Scrapling 0.5.1

將商品頁轉成可供 Excel 使用的結構化資料，並用 CSS selector 擷取指定欄位。

**使用情境**

把 Books to Scrape 首頁的商品目錄整理成書單，包含書名、英鎊價格、評分、庫存與商品連結，再挑出最便宜的五本。該站價格與評分為練習資料。

```powershell
& '~/codex-workspace\outputs\scrapling-demo-20261108\Run-Demo.ps1'
```

**操作步驟**

未留存逐步紀錄，請參閱官方來源。

**預期得到**

產生 20 筆資料的 books.csv（UTF-8 BOM，方便 Excel 開啟）、books.json、原始 HTML 快照與可離線開啟的成果頁。重跑腳本需網路，會更新同一個範例資料夾。

**安裝與驗證紀錄**

2026-11-08：HTTP 200，實際取得 20 筆；8 本至少四星，最低價 £13.99，最便宜的五本已排序。只向首頁取得一頁 HTML，沒有翻頁或請求商品詳情。PowerShell 5.1 真實執行通過；完整擷取時間與來源 SHA-256 保存在範例收據。

**安裝位置參考**

- 本機說明與自建範例：`~\Scrapling`
- 隔離 Python 環境：`~\AppData\Roaming\uv\tools\scrapling`
- CLI：`~\.local\bin\scrapling.exe`
- 官方 Codex 技能：`~\.codex\skills\scrapling-official\SKILL.md`
- 這次的展示與重做腳本：`~/codex-workspace\outputs\scrapling-demo-20261108`

**官方來源**

https://github.com/D4Vinci/Scrapling

原始碼版本：`3a4bb5b0a008233c85269a0a38a6d08edd4ce329`

## nanobot 0.4.1

使用本機 Ollama 整理工作區檔案，從網頁查看對話與產出的摘要。

**使用情境**

把自己建立的安裝筆記整理成三點摘要；先執行啟動腳本，使用它開啟的登入頁，再將上面的提示詞貼入 nanobot WebUI。

```powershell
& '~\Nanobot\Start-Nanobot.ps1'
# 在開啟的 WebUI 輸入：
# 讀取 install-demo/notes.txt，整理成三個繁體中文重點，寫入 install-demo/summary.md。
```

**操作步驟**

未留存逐步紀錄，請參閱官方來源。

**預期得到**

在 workspace/install-demo/summary.md 得到繁體中文三點摘要，並在網頁預覽檔案。啟動腳本會處理本機登入入口。

**安裝與驗證紀錄**

2026-11-08：實際 read_file → write_file，約 24.5 秒完成三點摘要；內容保留 0.4.1、gemma4:latest 與本機 8765 連接埠。預設 4096 token 曾截斷提示，成功測試採啟動腳本的 8192 token 設定。

**安裝位置參考**

- 主目錄與啟動腳本：`~\Nanobot`
- 隔離 Python 執行環境：`~\AppData\Roaming\uv\tools\nanobot-ai`
- 命令入口：`~\.local\bin\nanobot.exe`
- 檔案工作區：`~\Nanobot\workspace`

**官方來源**

https://github.com/HKUDS/nanobot

原始碼版本：`3404fe83e22b7b2cb3edae1348ed45dd9b8ad051`

## RuView｜CLI 0.9.3／感測服務 0.3.5

先用合成資料熟悉 WiFi 感測儀表板、API 與硬體部署流程。

**使用情境**

不接硬體，啟動模擬儀表板觀察 presence、RSSI 與姿態資料；首次進入先 Skip tour，再依個別指南設定 API Access。

```powershell
& '~\RuView\Start-RuView.ps1' -Action Start
& '~\RuView\Get-RuViewDemo.ps1'
```

**操作步驟**

未留存逐步紀錄，請參閱官方來源。

**預期得到**

API 輸出明確標記 SYNTHETIC／simulated，畫面顯示 SIMULATED — NO HARDWARE；資料只用來學習操作。

**安裝與驗證紀錄**

2026-11-08：已觀察熱圖與兩條 WebSocket 的 simulated 資料；MCP claim-check 會拒絕無依據的 100% 準確率說法。官方字型載入有一個 404，替代字型仍可顯示。來源提交連結對應技能版本，映像版本另見收據。

**安裝位置參考**

- 主目錄：`~\RuView`
- CLI／MCP 套件：`~\RuView\tools\node_modules\@ruvnet\ruview`
- Docker Compose：`~\RuView\deployment\compose.yml`
- 快速開始技能：`~\.codex\skills\ruview-quickstart\SKILL.md`

**官方來源**

https://github.com/ruvnet/RuView

原始碼版本：`1ec7f3a5e009915dc05456553c0d2f6f89ea33be`

## Craft Anything 0.5.0

以證據追查已發佈程式的行為，儲存分析專案、發現與可分享的報告。

**使用情境**

分析自己建立的 41 bytes WebAssembly 加法模組，確認輸入、輸出與指令，而不執行檔案。

```powershell
使用 $craft-anything 靜態分析 ~\CraftAnything\examples\add.wasm，展示 add 的函式簽章與 WAT，引用證據；不要執行目標，也不要重建程式。
```

**操作步驟**

未留存逐步紀錄，請參閱官方來源。

**預期得到**

取得 add(i32, i32) → i32、local.get 0／local.get 1／i32.add，以及可追溯的證據與分析報告。

**安裝與驗證紀錄**

2026-11-08：內建解析引擎確認簽章與 WAT，發現和交接內容已存入 .cany；實際報告在 Chrome 可讀且證據可見。未配置 AI 供應者或外部分析引擎；使用 MCP 前需讓 Codex 重新連接。

**安裝位置參考**

- Windows portable 程式：`~\CraftAnything\craft-anything-0.5.0-windows-x64-portable`
- CLI 入口：`~\.local\bin\craft-anything-cli.cmd`
- Codex 可讀取的技能：`~\.agents\skills\craft-anything\SKILL.md`
- 分析專案：`~\CraftAnything\examples\install-demo.cany`

**官方來源**

https://github.com/storytold/craft-anything

原始碼版本：`622d023cdfdb91c00df8b9a37c486a2a18fb0917`

## Sim｜Docker 本機版

用畫布建立工作流程，先以不需模型的資料計算測試執行、儲存與重啟。

**使用情境**

把一份訂單交給 Start → Function 流程：筆記本一份 80 元、原子筆兩份各 35 元，計算品項、數量與總額。

```powershell
& '~\SimStudio\Start-SimStudio.ps1' -Action Start
# 開啟 http://127.0.0.1:8093，依個別指南登入，執行「本機訂單摘要示範」。
```

**操作步驟**

未留存逐步紀錄，請參閱官方來源。

**預期得到**

itemKinds=2、totalQuantity=3、totalAmount=150，並輸出「Sim 本機流程驗證成功」。

**安裝與驗證紀錄**

2026-11-07：真實瀏覽器執行成功、SSE 回應 200，重啟後重新登入與再執行成功。流程 JSON 已匯出；重新匯入未測。範例沒有使用 LLM；啟動時應沿用 Start-SimStudio.ps1 的本機覆寫設定。

**安裝位置參考**

- 主目錄與啟動腳本：`~\SimStudio`
- 本機 Compose 設定：`~\SimStudio\deployment\compose.local.yml`
- 安裝工具：`~\SimStudio\tools`

**官方來源**

https://github.com/simstudioai/sim

## agent-desktop 1.2.0

用可存取性樹定位視窗與控制項，填入文字、按按鈕並用新快照確認結果。

**使用情境**

在隔離 WinForms 視窗驗證自動填表：先讀取語意樹、填入文字、按 Verify，再讀取顯示結果。

```powershell
使用 $agent-desktop 操作 ~\AgentDesktop\Demo-Window.ps1 建立的獨立測試視窗，輸入測試文字、按 Verify，重新 snapshot 確認 Verified 結果；只操作此測試視窗，完成後關閉。
```

**操作步驟**

未留存逐步紀錄，請參閱官方來源。

**預期得到**

新快照能讀到 Verified 與輸入文字；點擊送達後仍需檢查結果。

**安裝與驗證紀錄**

2026-11-07：set-value 為 delivered_verified；click 回應 delivered_unverified，隨後新快照實際看到「Verified: Agent desktop local demo 2026-11-07」，最後確認視窗關閉。

**安裝位置參考**

- npm 套件與 native binary：`~\AppData\Roaming\npm\node_modules\agent-desktop`
- Codex 技能：`~\.codex\skills\agent-desktop\SKILL.md`
- 自有測試視窗：`~\AgentDesktop\Demo-Window.ps1`

**官方來源**

https://github.com/vercel-labs/agent-desktop

原始碼版本：`2b0a7334fc111730454b726e6800aa41cdafc093`

## Whisper.net 1.9.1

透過 PowerShell 將音檔轉成附時間段的逐字稿；已備妥 multilingual tiny 模型。

**使用情境**

先將官方 20.991 秒英文範例轉成三段逐字稿；要試中文，可改用 audio/mandarin-16k.wav 並設定 -Language zh。

```powershell
& '~\WhisperNet\Transcribe.ps1' -AudioPath '~\WhisperNet\audio\kennedy-16k.wav' -Language en
```

**操作步驟**

未留存逐步紀錄，請參閱官方來源。

**預期得到**

英文範例輸出登月演說與時間區間。中文範例只證明可執行，逐字稿需與原音比對。

**安裝與驗證紀錄**

2026-11-07：英文三段辨識完成；中文合成語音將「語音辨識」辨成「與英便室」，將「程式」辨成「城市」。已保留原始結果，沒有把測試成功等同辨識準確。

**安裝位置參考**

- PowerShell 入口：`~\WhisperNet\Transcribe.ps1`
- 已發佈的 .NET 程式：`~\WhisperNet\app\WhisperNetDemo.dll`
- tiny 多語言模型：`~\WhisperNet\models\ggml-tiny.bin`
- 固定版本原始碼：`~\WhisperNet\source`

**官方來源**

https://github.com/sandrohanea/whisper.net

原始碼版本：`98278acc38ae23590cdfa9859f78f089abae52a7`

## Answer me with HTML 0.5.11

把技術解說、流程與比較整理為一頁可離線閱讀的 HTML。

**使用情境**

以 TCP 三向交握說明用戶端與伺服器如何交換序號，讓讀者對照封包方向與各自狀態。

```powershell
使用 $answer-me-with-html，以繁體中文解釋 TCP 三向交握，產生一頁 HTML，附時序圖、旗標表與雙方的狀態轉換。
```

**操作步驟**

未留存逐步紀錄，請參閱官方來源。

**預期得到**

四個面板、三張圖與一張旗標表，內容依 RFC 9293 第 3.5 節與圖 6。

**安裝與驗證紀錄**

已產生繁體中文 TCP 頁面，嚴格文字檢查為零警告。1440／1024／760／390px 排版、深色模式與圖表展開／關閉通過，載入頁面時 HTTP 請求為零。驗證範圍為 HTML 產生與閱讀。

**安裝位置參考**

- Codex 技能：`~\.codex\skills\answer-me-with-html`
- 內附 CLI：`~\.codex\skills\answer-me-with-html\scripts\am.mjs`
- 產生的離線頁面：`~\.answer-me-with-html\pages`

**官方來源**

https://github.com/QingYunA/answer-me-with-html

原始碼版本：`053619b917c6bf2e17eae5496d05eb08e10fe889`

## ChartDB 1.21.0

匯入資料庫結構，編輯資料表與外鍵關聯，並匯出可攜的圖表備份。

**使用情境**

將客戶、訂單、訂單明細三張表的 SQLite DDL 匯入，查看一對多的業務關係。

```powershell
# 本機介面：http://127.0.0.1:8092/
# 服務停止後，在 PowerShell 啟動：
& '~\ChartDB\Start-ChartDB.ps1'
# 初次畫面選 Import from File，開啟：
# ~\ChartDB\order-erd.json
```

**操作步驟**

未留存逐步紀錄，請參閱官方來源。

**預期得到**

customers、orders、order_items 三張表，以及 orders.customer_id → customers.id 和 order_items.order_id → orders.id 兩條外鍵。

**安裝與驗證紀錄**

SQL 匯入後顯示三張表與兩條關係，JSON 備份中的端點與欄位逐一相符。重新整理後圖表仍保留，匯出的 JSON 可在全新瀏覽器資料環境還原。測試使用合成 SQLite 結構。

**安裝位置參考**

- 官方原始碼與依賴：`~\ChartDB\source`
- 正式建置結果：`~\ChartDB\source\dist`
- PowerShell 啟動入口：`~\ChartDB\Start-ChartDB.ps1`

**官方來源**

https://github.com/chartdb/chartdb

原始碼版本：`ee95448d154cfdcf65264c45745f440c0480ef84`

## CodeGraph 1.6.2

將程式碼建立為本機索引，查詢符號、跨檔案呼叫流程與變更相依關係。

**使用情境**

查詢獨立 Python 示範中的 run_demo → create_report → calculate_total，取得各檔案的函式內容與呼叫路徑。

```powershell
& '~\CodeGraph\Run-Demo.ps1'
# 在 Codex 中查詢已建立的示範索引：
# 使用 CodeGraph 查詢 ~\CodeGraph\demo
# 追蹤 run_demo、create_report、calculate_total 的呼叫流程。
```

**操作步驟**

未留存逐步紀錄，請參閱官方來源。

**預期得到**

三個函式的完整來源與跨檔案流程；codegraph_explore 可指定已有索引的 projectPath。

**安裝與驗證紀錄**

示範有 3 個檔案、8 個節點、10 條關係。新增測試函式約 1.516 秒進入索引，還原後約 1.266 秒移除。真實 Codex MCP 已回傳三段呼叫流程與三份來源碼。已建立索引的專案可直接查詢，其他專案由使用者決定何時初始化。

**安裝位置參考**

- 正式安裝與內附 Node：`~\AppData\Local\codegraph\current`
- PowerShell 命令入口：`~\.local\bin\codegraph.cmd`
- 官方來源碼：`~\CodeGraph\source`
- 獨立示範索引：`~\CodeGraph\demo\.codegraph`

**官方來源**

https://github.com/colbymchenry/codegraph

原始碼版本：`6560052a6f856855d3f71eee838fd66ccfa4285d`

## RTK 1.1.0

精簡 Git、搜尋與測試等命令的輸出，減少 AI 讀入的文字。

**使用情境**

在 Codex 中查看股票篩選程式的 Git 修改；以獨立合成專案示範，不操作真正的股票程式。

```powershell
& '~\RTK\Run-Demo.ps1'
# Codex 內可直接要求：查看 Git 狀態與差異，不要修改檔案。
# 已實測 git status → rtk git status；git diff → rtk git diff。
rtk gain
```

**操作步驟**

未留存逐步紀錄，請參閱官方來源。

**預期得到**

自動精簡輸出，同時保留 scanner.py 的修改；可對照正式 RTK 紀錄確認有改寫。

**安裝與驗證紀錄**

真實 Codex 對話已驗證兩項自動改寫，沒有手動加入 rtk 前綴或模擬 hook。保留 price > 100 改成 price > 120 的內容。估算輸出 token 323 → 236（約 26.9%）；以 bytes/4 估算，不能當成帳單節省比例。示範檔案 SHA-256 不變。

**安裝位置參考**

- PATH 中的原生執行檔：`~\.local\bin\rtk.exe`
- 原始碼：`~\RTK\source`
- Codex hook 登錄：`~\.codex\hooks.json`
- 獨立合成示範：`~\RTK\demo`

**官方來源**

https://github.com/rtk-ai/rtk

原始碼版本：`753a3b0e939f2e4490fc24e3a1984010f40a103c`

## Spec Kit 1.2.6

針對新功能或既有專案的單一變更，先定規格，再規劃任務與實作。

**使用情境**

對既有專案新增「將目前操作紀錄匯出 CSV」：先保留基線、初始化 Spec Kit，再讓 Codex 提出有範圍限制的規格。完整的既有專案指令見使用說明。

```powershell
& '~\.local\bin\specify.exe' --version
Set-Location -LiteralPath '~\SpecKit\demo'
specify integration status
# 用 Codex 開啟此資料夾後，依序使用：
# $speckit-constitution → $speckit-specify → $speckit-plan → $speckit-tasks → $speckit-implement
```

**操作步驟**

未留存逐步紀錄，請參閱官方來源。

**預期得到**

專案 .specify 與 .agents/skills、規格、計畫與任務；憲章要依現有架構與規範整理，不推倒重寫。

**安裝與驗證紀錄**

本機 clean demo 已建立，integration status 無缺檔或修改檔。獨立中文路徑驗證了 dry-run、建立 spec 模板、缺 plan/tasks 的預期失敗、建立 plan 與保留既有 plan。這是模板與腳本驗證，不是完成的 CSV 匯出功能。

**安裝位置參考**

- Specify 執行檔：`~\.local\bin\specify.exe`
- 隔離 Python 工具環境：`~\AppData\Roaming\uv\tools\specify-cli`
- 官方來源碼：`~\SpecKit\source`
- 10 個專案技能（非全域）：`~\SpecKit\demo\.agents\skills`

**官方來源**

https://github.com/github/spec-kit

原始碼版本：`9eacc24ffe47eadf035a3af601e4dabfb15b8fde`

## Ponytail 5.3.3

用最小完整變更完成任務，進行程式審查、全專案稽核與技術債整理。

**使用情境**

審查既有股票分析程式的改善分支，先檢查資料遺失風險、測試與多餘程式，再提出最小修正建議。

```powershell
使用 $ponytail:ponytail-review 審查目前分支相對 main 的變更。先閱讀專案規範，列出有檔案位置、可重現條件與影響的問題；這次只提出建議，不修改程式。
```

**操作步驟**

未留存逐步紀錄，請參閱官方來源。

**預期得到**

按影響排序的問題、程式位置與可驗證的修正方向；未授權時保留原始檔。

**安裝與驗證紀錄**

安裝與隔離 hook 的載入、模式切換及 off 行為已測試；本卡的股票程式審查是可複製的使用情境，未另外執行該股票程式或產生稽核報告。

**安裝位置參考**

- 已登錄的外掛版本：`~\.codex\plugins\cache\ponytail\ponytail\5.3.3`
- 六個技能：`~\.codex\plugins\cache\ponytail\ponytail\5.3.3\skills`
- 來源碼副本：`~\Ponytail\source`

**官方來源**

https://github.com/DietrichGebert/ponytail

原始碼版本：`96608e078b2d5ea607c5c3b8b5a54d1c1fba6846`

## DeerFlow 2.3.0-dev

設定語言模型後，在獨立網頁中安排研究與檔案處理任務。

**使用情境**

在設定模型後，要求 DeerFlow 研究一個軟體工具，整理官方來源、使用限制與一份 Markdown 摘要。

```powershell
& '~\DeerFlow\Start-DeerFlow.ps1' -Action Status
# 要使用時啟動，再於 Settings → Models 設定至少一個模型：
& '~\DeerFlow\Start-DeerFlow.ps1' -Action Start
# 啟動後網址：http://127.0.0.1:2026
# 結束使用：
# & '~\DeerFlow\Start-DeerFlow.ps1' -Action Stop
```

**操作步驟**

未留存逐步紀錄，請參閱官方來源。

**預期得到**

模型可用時產生有引用的研究報告與工作檔案；實際任務能力需登入／設定後測試。

**安裝與驗證紀錄**

已在 --network none 暫存容器確認後端套件與 Gateway 匯入，以及前端 Next.js 依賴；未進行真實網頁登入、模型研究任務或報告品質驗證。

**安裝位置參考**

- 官方專案與本機設定：`~\DeerFlow`
- PowerShell 啟停入口：`~\DeerFlow\Start-DeerFlow.ps1`
- Docker Compose 設定：`~\DeerFlow\docker\docker-compose-dev.yaml`

**官方來源**

https://github.com/bytedance/deer-flow

原始碼版本：`51f0e2de1cf7d402adb32ccefb99210f9857ba64`

## Engram 3.6.0

按專案保存決策、開發規則與已驗證經驗，讓後續工作階段搜尋並讀取完整記錄。

**使用情境**

記住股票程式專案「先分析、提出建議，未授權前不修改原始檔」的規則，結束程序，再由新程序找回。

```powershell
& '~\Engram\Run-Demo.ps1'
```

**操作步驟**

未留存逐步紀錄，請參閱官方來源。

**預期得到**

專案範圍、記憶 ID、完整規則、跨程序保留，以及另一專案的搜尋結果。

**安裝與驗證紀錄**

stocklab-demo 儲存規則後，新 MCP 程序以「唯讀」找回同一筆記錄並讀取完整內容。stocklab-other-demo 有自己的排版記憶，搜尋「唯讀」為 0 筆。沒有呼叫模型，也未讀取或修改股票程式。專案搜尋篩選不是跨專案權限邊界。

**安裝位置參考**

- 原生 Windows 執行檔：`~\Engram\bin\engram.exe`
- PowerShell 入口：`~\.local\bin\engram.ps1`
- 正式記憶資料目錄：`~\.engram`
- Codex MCP 設定檔（不含內容）：`~\.codex\config.toml`
- 可重跑的獨立示範：`~\Engram\Run-Demo.ps1`

**官方來源**

https://github.com/Gentleman-Programming/engram

## Cindy 0.1.115

將 Codex、Claude Code、模型與工具整合在本機桌面介面中。

**使用情境**

從桌面程式選擇登入或本機模式，設定可用代理後，在指定資料夾提出程式分析任務。

```powershell
開啟開始功能表的 Cindy，自行選擇登入或跳過登入。完成模型設定後，在獨立測試資料夾要求代理先做唯讀程式分析，列出有檔案位置的改善建議；不要修改或執行程式。
```

**操作步驟**

未留存逐步紀錄，請參閱官方來源。

**預期得到**

可使用的代理工作介面與分析回覆；實際模型及授權狀態依選擇的設定決定。

**安裝與驗證紀錄**

已實測安裝與啟動，透過 Windows Computer Use 確認「歡迎使用 Cindy」及「跳過登入」按鈕。這不是已完成的代理分析範例，對話與模型功能尚未驗證。

**安裝位置參考**

- 桌面程式：`~\AppData\Local\Programs\Cindy\Cindy.exe`

**官方來源**

https://github.com/makecindy/cindy

原始碼版本：`b212fc9cadc206efa262ef690ddd6c563ab20879`

## Orca 1.4.238

管理專案、Git worktree、終端機與代理工作階段，讓每項修改有自己的工作區。

**使用情境**

替股票清單 CSV 工具新增 --json，保留文字輸出、繁體中文與 0050 前導零，將修改放在另一個 Orca 工作區。

```powershell
使用 orca-cli 檢查本機 Orca 狀態，列出 demo-stock-csv 專案與 csv-json-demo 工作區，開啟 stock_list.py 差異。先讀取版本相符的 CLI 指南；本次只查詢，不另外啟動代理。
```

**操作步驟**

未留存逐步紀錄，請參閱官方來源。

**預期得到**

獨立 Git worktree、程式差異、可解析 JSON 與測試紀錄；主目錄保留基礎版本。

**安裝與驗證紀錄**

已建立 demo-stock-csv 專案與 csv-json-demo 工作區；三項測試通過，終端機畫面確認 ORCA_DEMO_CHECKS_PASSED。

**安裝位置參考**

- 桌面程式：`~\AppData\Local\Programs\orca\Orca.exe`
- 原生 CLI：`~\AppData\Local\Programs\orca\resources\bin\orca.exe`
- PowerShell 命令入口：`~\.local\bin\orca.ps1`
- Codex 技能：`~\.agents\skills\orca-cli`
- 實作示範工作區：`~\Orca\workspaces\demo-stock-csv\csv-json-demo`

**官方來源**

https://github.com/stablyai/orca

## shadcn/ui 4.22.1

建立與管理 React 元件，包含表單、Dialog、Tabs 與主題切換。

**使用情境**

啟動本機元件展示，填寫表單、開啟確認 Dialog、用鍵盤切換 Tabs，切換深色模式並重新整理。

```powershell
& '~\ShadcnUI\Start-Demo.ps1'
```

**操作步驟**

未留存逐步紀錄，請參閱官方來源。

**預期得到**

可操作的元件展示；Dialog 焦點、表單驗證、Tabs 鍵盤操作與主題保存正常。

**安裝與驗證紀錄**

建置與 lint 通過；375／768／1024／1440px 的 Chrome 操作檢查通過。本機網址需要先啟動展示，沒有公開部署。

**安裝位置參考**

- 全域 CLI 套件：`~\AppData\Roaming\npm\node_modules\shadcn`
- PowerShell 命令入口：`~\.local\bin\shadcn.ps1`
- Codex 技能：`~\.agents\skills\shadcn`
- React 示範專案：`~\ShadcnUI\demo`

**官方來源**

https://github.com/shadcn-ui/ui

原始碼版本：`e55b60b1014cccfb9ac62f97e0d20b5b649f4a54`

## Vercel Agent Skills（9 個）

改善 React 元件與效能，審查介面及文字，準備 Vercel 部署與成本檢查。

**使用情境**

針對 React 專案檢查資料瀑布與重複渲染，再整理介面問題；需要部署時另外選擇對應技能與目標環境。

```powershell
使用 vercel-react-best-practices 檢查指定的 React 頁面，再用 web-design-guidelines 審查介面；依影響列出問題。本次先做唯讀審查，不部署或呼叫雲端。
```

**操作步驟**

未留存逐步紀錄，請參閱官方來源。

**預期得到**

有程式位置與依據的改善清單；本機檢查、部署與正式環境 metrics 分開描述。

**安裝與驗證紀錄**

離線 Hobby／Pro gate 與官方測試已通過；本次未用這組技能重構其他專案，也沒有實際雲端成本改善結果。

**安裝位置參考**

- vercel-composition-patterns：`~\.agents\skills\composition-patterns`
- deploy-to-vercel：`~\.agents\skills\deploy-to-vercel`
- vercel-react-best-practices：`~\.agents\skills\react-best-practices`
- vercel-react-native-skills：`~\.agents\skills\react-native-skills`
- vercel-react-view-transitions：`~\.agents\skills\react-view-transitions`
- vercel-cli-with-tokens：`~\.agents\skills\vercel-cli-with-tokens`
- vercel-optimize：`~\.agents\skills\vercel-optimize`
- web-design-guidelines：`~\.agents\skills\web-design-guidelines`
- writing-guidelines：`~\.agents\skills\writing-guidelines`

**官方來源**

https://github.com/vercel-labs/agent-skills

原始碼版本：`063bee94c3f4df8453406c830b0a7df0f2860278`

## Hallmark 2.0.0

替新網站決定視覺方向、主題、排版與圖片，再用官方工具檢查畫面。

**使用情境**

先重跑隨附的合成按鈕與版面檢查，了解主題與檢查工具，再將完整設計流程用於新頁面。

```powershell
& '~\Hallmark\Run-Demo.ps1'
```

**操作步驟**

未留存逐步紀錄，請參閱官方來源。

**預期得到**

可重跑的合成素材與 Chrome 截圖；完整新網站另需正式 brief、設計與審查。

**安裝與驗證紀錄**

官方參考檢查、48 主題、抽選與 gate fixture 通過；合成元件渲染最後 0 FAIL／REFLEX／WARN，按鈕回饋通過。

**安裝位置參考**

- Codex 技能與 48 個主題：`~\.agents\skills\hallmark`
- 可重跑合成測試：`~\Hallmark\Run-Demo.ps1`

**官方來源**

https://github.com/nutlope/hallmark

原始碼版本：`7ec868225c6caa040558c321ee0fefa0e73f83a8`

## UI/UX Pro Max 2.15.0

查詢風格、色彩、字體、UX 與技術棧規則，協助設計或檢查介面。

**使用情境**

替內部股票儀表板搜尋 UX、Tailwind 與設計系統建議，逐一檢查是否符合實際用途。

```powershell
使用 ui-ux-pro-max 為繁體中文股票研究儀表板提出風格、配色、字體與 UX 建議；逐項說明適用性，不要直接套用銷售 Landing Page 模式。
```

**操作步驟**

未留存逐步紀錄，請參閱官方來源。

**預期得到**

可追溯的搜尋結果與適用性判斷；生成的建議仍需人工判斷，不保證全部適用。

**安裝與驗證紀錄**

UX、Tailwind 搜尋與設計系統產生正常；類別與風格吻合，但 Enterprise Gateway 頁型不適合內部儀表板，因此未採納或保存為 MASTER。

**安裝位置參考**

- Codex 技能與資料：`~\.agents\skills\ui-ux-pro-max`

**官方來源**

https://github.com/nextlevelbuilder/ui-ux-pro-max-skill

原始碼版本：`d14efff8ed1faa4187f004f79926f428c8074ec7`

## Hindsight 1.0.0

使用既有 Ollama 模型儲存與回想指定記憶。

**使用情境**

記住虛構專案 Cedar 的備份時間，再詢問何時備份。

```powershell
使用 hindsight-docs 說明本機記憶庫的 retain 與 recall；先確認服務，僅以虛構資料測試。
```

**操作步驟**

未留存逐步紀錄，請參閱官方來源。

**預期得到**

retain 儲存指定事實，recall 找回 Cedar 每週二 14:30 UTC 備份；測試請使用獨立記憶庫。

**安裝與驗證紀錄**

安裝時已做記憶寫入、回想及重啟保留測試；不是自動記住所有 Codex 對話。

**安裝位置參考**

- Docker 專案與啟動設定：`~\Hindsight`
- Codex 技能：`~\.codex\skills\hindsight-docs`

**官方來源**

https://github.com/vectorize-io/hindsight

原始碼版本：`39c65ffe2f140d0c84cee58566cad8900c5b9908`

## GenOffice 0.11.919

建立、轉換、讀取並檢查本機 Office 文件。

**使用情境**

把一頁繁體中文會議摘要整理成 Word，檢查文件並輸出圖片預覽。

```powershell
使用 genoffice 將會議摘要製成 Word，檢查格式並渲染預覽，回報輸出檔。
```

**操作步驟**

未留存逐步紀錄，請參閱官方來源。

**預期得到**

產生 DOCX、格式檢查結果與逐頁 PNG；交付前檢查中文排版。

**安裝與驗證紀錄**

安裝時合成文件完成 10 項檢查，0 個問題，渲染 1 頁；下方為當時產物。

**安裝位置參考**

- 桌面程式：`~\AppData\Local\Programs\GenOffice\GenOffice.exe`
- CLI 入口：`~\.local\bin\genoffice.ps1`
- Codex 技能：`~\.codex\skills\genoffice`

**官方來源**

https://github.com/genspark-ai/genoffice

原始碼版本：`2cd8d48e387827e7b9a1688b56253aad93f3992a`

## Our Free Model v2.5.8

透過本機 OpenAI 相容介面呼叫可用的上游模型。

**使用情境**

在 PowerShell 向本機模型服務提問：用繁體中文說明 try／except 與 CSV 讀取。

```powershell
& '~\OurFreeModel\Start-OurFreeModel.ps1'
& '~/codex-workspace\outputs\our-free-model-demo\Invoke-Demo.ps1' -Prompt '請用繁體中文解釋 Python try、except，並給一個讀取 CSV 的範例。'
```

**操作步驟**

未留存逐步紀錄，請參閱官方來源。

**預期得到**

啟動本機代理後，由 Invoke-Demo.ps1 送出提示詞，回傳文字並保存回覆；可用模型依當次上游狀態決定。

**安裝與驗證紀錄**

留存真實模型回覆；示範腳本已修正 PowerShell 5.1 的中文編碼與 here-string 問題。

**安裝位置參考**

- 原始碼：`~\dsh-our-free-model`
- 啟動腳本：`~\OurFreeModel\Start-OurFreeModel.ps1`

**官方來源**

https://github.com/Ebony-Vinyl/dsh-our-free-model

原始碼版本：`3b78248304301d4e22e336dd826df62bffc58739`

## prompts.chat

找提示詞／技能範本，再交給 Codex 配合實際需求使用。

**使用情境**

找 code review 範本，改成繁體中文 CSV 審查提示詞，再交給 Codex 檢查範例程式。

```powershell
使用 prompt-lookup 搜尋 code review 提示詞，改成繁體中文 CSV 審查範本；保留作者與來源，不寫入雲端。
```

**操作步驟**

未留存逐步紀錄，請參閱官方來源。

**預期得到**

保留範本作者與來源，列出問題嚴重度、重現輸入與修正建議。

**安裝與驗證紀錄**

已取得 Senior Code Reviewer 範本並改寫。示範程式將「1,234.5」加 20 誤算為 0，正確結果應為 1254.5；審查由 Codex 執行。

**安裝位置參考**

- CLI 入口：`~\.local\bin\prompts-chat.ps1`
- 提示詞查找技能：`~\.codex\skills\prompt-lookup`
- 技能查找技能：`~\.codex\skills\skill-lookup`

**官方來源**

https://github.com/f/prompts.chat

## CrewAI 1.15.28

讓多位代理依任務分工，透過 Crew 或 Flow 協作。

**使用情境**

兩位代理處理虛構客服回報 DEMO-42：先整理問題，再撰寫繁體中文回覆。

```powershell
& '~\CrewAI\Run-Demo.ps1'
```

**操作步驟**

未留存逐步紀錄，請參閱官方來源。

**預期得到**

使用已啟動的 Ollama gemma4:latest，執行兩個任務並保存客服回覆。

**安裝與驗證紀錄**

實測回覆：收到錯誤代碼 DEMO-42；重新啟動仍無法解決；請提供應用程式版本與作業系統資訊。

**安裝位置參考**

- 隔離 Python 工具環境：`~\AppData\Roaming\uv\tools\crewai`
- 示範專案：`~\CrewAI\local_smoke`
- 啟動示範：`~\CrewAI\Run-Demo.ps1`

**官方來源**

https://github.com/crewAIInc/crewAI

## Harness² 0.1.0

以可重複的工具執行與回饋評估代理流程。

**使用情境**

執行官方 accounting demo，觀察代理工具操作、任務結果與可重複的執行紀錄。

```powershell
& '~\Harness2\Run-Demo.ps1'
```

**操作步驟**

未留存逐步紀錄，請參閱官方來源。

**預期得到**

在 Linux 原生工作目錄執行，完成後將 demo.json 與 artifacts.tar.gz 匯回 Windows。

**安裝與驗證紀錄**

官方示範完成 2／2 個任務、0 失敗，實際執行 Python 28 次、編輯器呼叫 32 次；這是確定性示範。

**安裝位置參考**

- Windows 操作入口：`~\Harness2\Run-Demo.ps1`
- Ubuntu WSL2 原始碼（Linux 路徑）：`~/.local/share/harness2/source`

**官方來源**

https://github.com/google-research/harness2

原始碼版本：`1cfe254e8d25b15f37048c3730134686abe60335`

## Graphify 0.9.96

把程式碼整理成可查詢的函式呼叫與流程圖。

**使用情境**

保留既有股票掃描器範例，並追查 GITGUI 的啟動、重新整理、Git 寫入、快照與 Diff 流程。

```powershell
& '~\Graphify\Run-Demo.ps1'
# 對已建立的股票程式圖查詢：
graphify query 'main stock market evaluate gate execution' --graph '~/codex-workspace\outputs\graphify-stock-scanner-20261022\graphify-out\graph.json'
```

**操作步驟**

未留存逐步紀錄，請參閱官方來源。

**預期得到**

帶程式碼依據的主要流程、函式呼叫關係與查詢結果；保留推定邊與 DI／框架動態綁定的限制。

**安裝與驗證紀錄**

GITGUI：196 個程式碼檔案、2,758 個節點、9,932 條關係、127 群；6 條主要流程與 14 條圖上關係。原始碼 SHA-256 未變。這是靜態分析，不是應用程式執行測試；522 條原始未解析邊等警告另見收據。

**安裝位置參考**

- 隔離 Python 工具環境：`~\AppData\Roaming\uv\tools\graphifyy`
- PowerShell 命令入口：`~\.local\bin\graphify.ps1`
- Codex 技能：`~\.codex\skills\graphify`
- 示範專案：`~\Graphify\demo`

**官方來源**

https://github.com/Graphify-Labs/graphify

## PrintFilm 0.2.0

從主題、劇本、分鏡到圖片、影片與成片的創作平台。

**使用情境**

啟動服務、登入網站，建立一份影片企劃草稿，再從歷史清單開啟它。

```powershell
& '~\PrintFilm\Start-PrintFilm.ps1'
```

**操作步驟**

未留存逐步紀錄，請參閱官方來源。

**預期得到**

在 ARK_MOCK=true 模式查看模板與草稿流程。真實影像／影片生成另需 API 金鑰與模型設定。

**安裝與驗證紀錄**

已登入使用者與管理後台，建立 PrintFilm-local-install-smoke 草稿；API 重啟後仍可讀取。沒有產生真實 AI 影片。

**安裝位置參考**

- 原始碼與本機設定：`~\PrintFilm`
- Docker Compose 入口：`~\PrintFilm\compose.local.yml`
- 啟動腳本：`~\PrintFilm\Start-PrintFilm.ps1`

**官方來源**

https://github.com/yi1108/printfilm

原始碼版本：`62f8d95d7ee6a5af9543351040e6183e9dcbbe65`

## Logo Design

建立、評析、改版 Logo，檢查小尺寸與單色辨識，輸出 SVG、PNG 與圖示素材。

**使用情境**

替虛構品牌「山嶼咖啡」提出三個黑白 SVG Logo 概念，比較 16px 辨識度後選方向。

```powershell
使用 logo-design 替「山嶼咖啡」設計 Logo，風格溫暖、簡潔、容易辨識。先提供三個黑白 SVG 概念與總覽，檢查 16px 小尺寸效果，再推薦方向；我選定後再做完整品牌套件。
```

**操作步驟**

未留存逐步紀錄，請參閱官方來源。

**預期得到**

先比較三個黑白 SVG 概念、小尺寸效果與推薦方向；選定後才延伸完整品牌套件。

**安裝與驗證紀錄**

已完成「山嶼咖啡」A／B／C 三個黑白概念、兩輪 SVG 稽核與桌面／手機展示；推薦 B，但尚未選定方向，也未製作完整品牌套件。

**安裝位置參考**

- Codex 技能與 SVG 參考庫：`~\.codex\skills\logo-design`
- 技能指示檔：`~\.codex\skills\logo-design\SKILL.md`

**官方來源**

https://github.com/kaankiziltug/logo-design-skill

原始碼版本：`734090317a2155c5bf1ae8bd4cc85c6848a0128f`
