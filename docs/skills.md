# 技能使用手冊

更新日期：2026-12-05。共 169 個技能。

以下是使用提示詞與前置條件，不代表每個範例都已執行。~ 代表使用者家目錄。

## AnySearch 網路搜尋

識別名稱：`anysearch`　分類：工具

搜尋網頁、垂直領域資料與擷取文章內容。

```text
用 anysearch 搜尋台積電最近一季法說會的官方資料，先探索適用的垂直領域，再列出來源、發布日期與重點。
```

**預期得到**

含來源連結與日期的搜尋摘要；不是憑記憶產生的答案。

**使用條件與驗證範圍**

使用已設定的 PowerShell runtime；垂直搜尋前先查 get_sub_domains。一般匿名搜尋可用，配額與服務可用性以當次回應為準。

**安裝位置參考**

- `~\.codex\skills\anysearch\SKILL.md`

**官方來源**

https://github.com/anysearch-ai/anysearch-skill

## REA 軟體逆向分析

識別名稱：`reverse-engineer-anything`　分類：工具

檢查已發布的程式、套件或執行行為，追溯功能與證據。

```text
用 reverse-engineer-anything 分析我指定的 Electron 安裝目錄，找出搜尋功能的入口、資料流與限制。先確認目標路徑，不執行未知程式。
```

**預期得到**

帶 Evidence 與限制說明的功能分析；原始碼專案架構可直接讀碼。

**使用條件與驗證範圍**

本機 REA 6.7.0、配套技能 42；最近收據記錄 MCP 207 工具／6 prompts 驗證通過。這次文件編製未重新測試目前對話連線。原生反編譯需另備支援的分析引擎。

**安裝位置參考**

- `~\.agents\skills\reverse-engineer-anything\SKILL.md`

**官方來源**

https://github.com/morluto/rea

## VoiceStudio 本機配音

識別名稱：`voicestudio`　分類：影音

透過已啟動的本機服務產生語音、轉錄與管理配音工作。

```text
用 voicestudio 把「歡迎收聽今天的產業研究摘要。」轉成繁體中文旁白。先檢查已安裝的引擎與聲音，輸出 WAV 並回報時長。
```

**預期得到**

可播放的音檔與實際格式；聲音 ID 由服務查詢取得。

**使用條件與驗證範圍**

需先啟動既有 VoiceStudio 後端（預設 localhost:3900），再查健康狀態、引擎與聲音；已安裝模型和聲音能力由服務決定。OmniVoice 的非商業授權需配合實際用途。

**安裝位置參考**

- `~\.codex\skills\voicestudio\SKILL.md`

**官方來源**

https://github.com/debpalash/VoiceStudio

## Herdr 終端工作區控制

識別名稱：`herdr`　分類：工具

在 Herdr 管理的 pane 內查看工作區、代理與執行狀態。

```text
使用 herdr，先確認 HERDR_ENV=1，再列出目前工作區的 panes 與 agents，回報哪些仍在工作。這次只讀取狀態。
```

**預期得到**

帶 pane／agent 識別碼的狀態摘要。

**使用條件與驗證範圍**

必須在 Herdr 管理的 pane 中，且 HERDR_ENV=1。一般 Codex 對話不能因為技能已安裝就控制 Herdr；兩個技能目錄的同名副本在本手冊合併列示。

**安裝位置參考**

- `~\.codex\skills\herdr\SKILL.md`
- `~\.agents\skills\herdr\SKILL.md`

**官方來源**

https://github.com/herdrdev/herdr

## 堆疊分支與 PR

識別名稱：`gh-stack`　分類：工程

把有相依性的改動拆成多層分支與容易審閱的 PR。

```text
用 gh-stack 將資料層、API、畫面改動規劃成三層 stack，先顯示分層與各層 diff 範圍，再建立本機分支；這次不要提交遠端 PR。
```

**預期得到**

主幹 → 資料層 → API → UI 的分支關係與局部差異。

**使用條件與驗證範圍**

需在 Git 儲存庫內操作；遠端 PR 需 gh 登入。建立本機分支、提交 PR 與合併是不同動作，例子已明確限制範圍。

**安裝位置參考**

- `~\.codex\skills\gh-stack\SKILL.md`

**官方來源**

https://github.com/github/gh-stack

## Archify 互動架構圖

識別名稱：`archify`　分類：圖表

將架構、時序、流程與資料關係做成可探索的獨立 HTML。

```text
用 archify 畫出 ~/tw-breakout-cli 的系統架構。依程式碼標記使用者命令、儲存結果、隔離後端與 JSON 輸出，保留來源證據並執行驗證。
```

**預期得到**

可探索、可切換主題的 HTML 圖表與檢查結果。

**使用條件與驗證範圍**

本機安裝紀錄為 3.1.0；支援架構與關係圖，數值圖表請選 Diagram Design 或其他圖表工具。真實專案圖需先追查程式碼。

**安裝位置參考**

- `~\.codex\skills\archify\SKILL.md`

**官方來源**

https://github.com/tt-a1i/archify

## CLI-Anything 指令包裝

識別名稱：`cli-anything`　分類：工具

替現有軟體或原始碼建立代理可操作的 CLI harness。

```text
用 cli-anything 將我指定的 Python 圖片工具包成支援 --json 的命令。先找出實際後端與副作用，再實作並驗證一次真實呼叫，保留原始程式。
```

**預期得到**

可執行 CLI、說明文件與真實後端驗證。

**使用條件與驗證範圍**

技能是建立 harness 的方法；不是所有桌面軟體都已具備 CLI，也不代表每個目標應用已安裝。包裝必須呼叫真正後端。

**安裝位置參考**

- `~\.codex\skills\cli-anything\SKILL.md`

**官方來源**

https://github.com/HKUDS/CLI-Anything

## CLI-Hub 工具探索

識別名稱：`cli-hub-meta-skill`　分類：工具

查找現成 CLI 與跨工具能力，安裝前確認缺少的依賴。

```text
用 cli-hub-meta-skill 找出適合編輯 SVG 的現成 CLI，先比較能力與本機需求，列出一個最小安裝方案，暫時不要安裝。
```

**預期得到**

工具候選、能力與前置條件比較。

**使用條件與驗證範圍**

CLI-Hub 已安裝；搜尋目錄需要網路。找到 CLI 不等於本機依賴已齊全，先做能力與前置檢查，再安裝必要項目。

**安裝位置參考**

- `~\.codex\skills\cli-hub-meta-skill\SKILL.md`

**官方來源**

https://github.com/HKUDS/CLI-Anything

## 分析股票 本機命令

識別名稱：`cli-anything-tw-breakout`　分類：研究

查詢台股突破掃描器已完成的全市場結果，保留資料日期與最後門檻。

```text
使用 cli-anything-tw-breakout 執行「分析股票 2317 --json」。請說明 as_of、mode、是否有訊號、最後門檻與資料品質，不要把歷史結果說成即時報價。
```

**預期得到**

具來源與日期的 JSON；沒有訊號是正常結果。

**使用條件與驗證範圍**

預設讀已完成的全市場儲存結果，沒有下載新價格。--refresh 是完整市場重掃，可能耗時數十分鐘；NO_SIGNAL 不代表命令失敗。

**安裝位置參考**

- `~\.codex\skills\cli-anything-tw-breakout\SKILL.md`

**官方來源**

未留存可核對的上游網址，不推測來源。

## Diagram Design 簡報圖表

識別名稱：`diagram-design`　分類：圖表

以 HTML／SVG 呈現品牌化架構、流程與各式資料圖表。

```text
用 diagram-design 畫一張「蒐集資料 → 交叉驗證 → 研究報告 → 人工檢查」流程圖。這個範例明確使用預設樣式，輸出 HTML 與 SVG 並執行 self_check。
```

**預期得到**

適合簡報與文件的單頁圖表；首次專案可先選品牌樣式。

**使用條件與驗證範圍**

目前是 standalone skill，未安裝其原生外掛的 slash commands。新專案首次製圖需選樣式或明確選預設；範例已明確指定預設。

**安裝位置參考**

- `~\.codex\skills\diagram-design\SKILL.md`

**官方來源**

https://github.com/cathrynlavery/diagram-design

## 供應鏈瓶頸獵手

識別名稱：`bottleneck-hunter`　分類：研究

研究產業供需、產能與供應鏈瓶頸，區分資料與投資假說。

```text
用 bottleneck-hunter 研究 AI 伺服器電力供應鏈的瓶頸，使用有日期的一手資料，區分已證實限制、替代方案與尚待驗證的假說。
```

**預期得到**

瓶頸地圖、關鍵證據、受益條件與反證。

**使用條件與驗證範圍**

需要指定標的或提供資料。研究應核對原始來源、期間與單位；此處是使用提示詞，沒有執行研究、給出即時報價或建立排程。

**安裝位置參考**

- `~\.codex\skills\bottleneck-hunter\SKILL.md`

**官方來源**

https://github.com/xbtlin/ai-berkshire

## 看懂一家公司系列

識別名稱：`deep-company-series`　分類：研究

將複雜企業拆成數篇可連續閱讀的深度文章。

```text
用 deep-company-series 規劃一組「看懂台積電」文章，先提出篇目與各篇問題，再研究商業模式、競爭力、財務與估值假設。
```

**預期得到**

有共同主線的分篇研究；篇數依資料與需求決定。

**使用條件與驗證範圍**

需要指定標的或提供資料。研究應核對原始來源、期間與單位；此處是使用提示詞，沒有執行研究、給出即時報價或建立排程。

**安裝位置參考**

- `~\.codex\skills\deep-company-series\SKILL.md`

**官方來源**

https://github.com/xbtlin/ai-berkshire

## 段永平思考框架

識別名稱：`dyp-ask`　分類：研究

以商業理解、能力圈與機會成本整理問題。

```text
用 dyp-ask 的思考框架檢視這份公司研究，列出我是否理解生意、長期競爭力與價格的缺口，明確標示這是框架分析而非本人發言。
```

**預期得到**

核心問題清單、能力圈缺口與需要補證的地方。

**使用條件與驗證範圍**

需要指定標的或提供資料。研究應核對原始來源、期間與單位；此處是使用提示詞，沒有執行研究、給出即時報價或建立排程。

**安裝位置參考**

- `~\.codex\skills\dyp-ask\SKILL.md`

**官方來源**

https://github.com/xbtlin/ai-berkshire

## 財報精讀

識別名稱：`earnings-review`　分類：研究

依原始財報檢查收入、獲利、現金流與會計品質。

```text
用 earnings-review 讀我提供的最新年報與前一年年報，比較成長來源、毛利、營運資金與自由現金流，附頁碼或原始連結。
```

**預期得到**

可追溯到財報的比較表與需要追問的項目。

**使用條件與驗證範圍**

需要指定標的或提供資料。研究應核對原始來源、期間與單位；此處是使用提示詞，沒有執行研究、給出即時報價或建立排程。

**安裝位置參考**

- `~\.codex\skills\earnings-review\SKILL.md`

**官方來源**

https://github.com/xbtlin/ai-berkshire

## 財報多角色分析

識別名稱：`earnings-team`　分類：研究

以多個研究觀點檢查同一份財報並整合分歧。

```text
用 earnings-team 分析我指定公司的季度財報，分別檢查生意品質、財務品質、風險與估值，最後整合一致結論與分歧；先留成本機報告。
```

**預期得到**

多角色分析與分歧表；發佈文章需另行指示。

**使用條件與驗證範圍**

需要指定標的或提供資料。研究應核對原始來源、期間與單位；此處是使用提示詞，沒有執行研究、給出即時報價或建立排程。 技能包含多角色協作，實際可用的代理與外部整合依當次環境而定。

**安裝位置參考**

- `~\.codex\skills\earnings-team\SKILL.md`

**官方來源**

https://github.com/xbtlin/ai-berkshire

## 時代成長機會框架

識別名稱：`era-alpha`　分類：研究

研究高成長產業的核心資產、驗證指標與持有假設。

```text
用 era-alpha 檢查先進封裝需求的成長假說，列出需求驅動、供給限制、必須追蹤的指標及可能失效的條件。
```

**預期得到**

成長論點、驗證指標與失效條件。

**使用條件與驗證範圍**

需要指定標的或提供資料。研究應核對原始來源、期間與單位；此處是使用提示詞，沒有執行研究、給出即時報價或建立排程。

**安裝位置參考**

- `~\.codex\skills\era-alpha\SKILL.md`

**官方來源**

https://github.com/xbtlin/ai-berkshire

## 財務數據交叉驗證

識別名稱：`financial-data`　分類：研究

取得並核對財務數字的期間、單位、口徑與來源。

```text
用 financial-data 核對我提供公司的年度營收、淨利與營業現金流。先用公司原始財報，再找第二來源，逐項標明單位與期間。
```

**預期得到**

含來源、單位、期間與差異說明的資料表。

**使用條件與驗證範圍**

需要指定標的或提供資料。研究應核對原始來源、期間與單位；此處是使用提示詞，沒有執行研究、給出即時報價或建立排程。

**安裝位置參考**

- `~\.codex\skills\financial-data\SKILL.md`

**官方來源**

https://github.com/xbtlin/ai-berkshire

## 收益型投資研究

識別名稱：`income-investment`　分類：研究

分析股息或分配的來源、可持續性及削減風險。

```text
用 income-investment 分析我提供標的的現金分配，區分營運現金、借款與資本返還，檢查覆蓋率與分配削減情境。
```

**預期得到**

分配品質、覆蓋情況與風險情境。

**使用條件與驗證範圍**

需要指定標的或提供資料。研究應核對原始來源、期間與單位；此處是使用提示詞，沒有執行研究、給出即時報價或建立排程。

**安裝位置參考**

- `~\.codex\skills\income-investment\SKILL.md`

**官方來源**

https://github.com/xbtlin/ai-berkshire

## 產業漏斗篩選

識別名稱：`industry-funnel`　分類：研究

由產業範圍逐步收斂到值得深入研究的公司。

```text
用 industry-funnel 對我提供的十家工業公司逐層篩選，先定義排除規則，再留下三家值得進一步研究的候選，保留淘汰理由。
```

**預期得到**

每一層的條件、候選與淘汰紀錄。

**使用條件與驗證範圍**

需要指定標的或提供資料。研究應核對原始來源、期間與單位；此處是使用提示詞，沒有執行研究、給出即時報價或建立排程。

**安裝位置參考**

- `~\.codex\skills\industry-funnel\SKILL.md`

**官方來源**

https://github.com/xbtlin/ai-berkshire

## 產業全景研究

識別名稱：`industry-research`　分類：研究

建立產業鏈、需求、競爭、獲利模式與關鍵風險的全貌。

```text
用 industry-research 研究台灣功率半導體產業，依供應鏈位置整理公司、應用需求與競爭格局，將事實與推論分開。
```

**預期得到**

產業鏈地圖、商業模式比較與待驗證問題。

**使用條件與驗證範圍**

需要指定標的或提供資料。研究應核對原始來源、期間與單位；此處是使用提示詞，沒有執行研究、給出即時報價或建立排程。

**安裝位置參考**

- `~\.codex\skills\industry-research\SKILL.md`

**官方來源**

https://github.com/xbtlin/ai-berkshire

## 投資前檢查清單

識別名稱：`investment-checklist`　分類：研究

在形成決策前檢查生意、管理層、財務、價格與反面論點。

```text
用 investment-checklist 檢查這份研究備忘錄，逐項標明通過、未通過或資料不足；不要因資料缺漏而自行補成通過。
```

**預期得到**

可稽核的檢查表與尚未解決的決策缺口。

**使用條件與驗證範圍**

需要指定標的或提供資料。研究應核對原始來源、期間與單位；此處是使用提示詞，沒有執行研究、給出即時報價或建立排程。

**安裝位置參考**

- `~\.codex\skills\investment-checklist\SKILL.md`

**官方來源**

https://github.com/xbtlin/ai-berkshire

## 投資備忘錄寫作

識別名稱：`investment-memo-craft`　分類：研究

將研究整理成易讀、有證據與條件式行動框架的報告。

```text
用 investment-memo-craft 重整這份研究，先說明公司如何賺錢，再連結財務、反面論點與估值情境。保留原始數字與不確定性。
```

**預期得到**

可閱讀的投資備忘錄；結論由資料與假設支持。

**使用條件與驗證範圍**

需要指定標的或提供資料。研究應核對原始來源、期間與單位；此處是使用提示詞，沒有執行研究、給出即時報價或建立排程。

**安裝位置參考**

- `~\.codex\skills\investment-memo-craft\SKILL.md`

**官方來源**

https://github.com/xbtlin/ai-berkshire

## 公司綜合投資研究

識別名稱：`investment-research`　分類：研究

綜合商業品質、管理層、財務與價格研究公司。

```text
用 investment-research 研究我指定的公司，以公司公告與財報為主，分析護城河、資本配置、財務品質與估值情境，先列資料日期。
```

**預期得到**

有來源與反證的完整公司研究。

**使用條件與驗證範圍**

需要指定標的或提供資料。研究應核對原始來源、期間與單位；此處是使用提示詞，沒有執行研究、給出即時報價或建立排程。

**安裝位置參考**

- `~\.codex\skills\investment-research\SKILL.md`

**官方來源**

https://github.com/xbtlin/ai-berkshire

## 投研團隊

識別名稱：`investment-team`　分類：研究

將公司研究拆成不同角色並整合成共同結論。

```text
用 investment-team 檢視我提供的公司，分別研究商業模式、財務、競爭與風險，整合證據衝突與下一步查證問題，輸出本機文件。
```

**預期得到**

角色研究、衝突清單與整合報告。

**使用條件與驗證範圍**

需要指定標的或提供資料。研究應核對原始來源、期間與單位；此處是使用提示詞，沒有執行研究、給出即時報價或建立排程。 技能包含多角色協作，實際可用的代理與外部整合依當次環境而定。

**安裝位置參考**

- `~\.codex\skills\investment-team\SKILL.md`

**官方來源**

https://github.com/xbtlin/ai-berkshire

## 管理層縱深研究

識別名稱：`management-deep-dive`　分類：研究

檢查管理層的承諾、行動、資本配置與股東利益。

```text
用 management-deep-dive 研究這家公司的管理層，對照三年的法說承諾、實際投資與結果，檢查薪酬、持股及資本配置。
```

**預期得到**

承諾與結果對照表、利益一致性與治理問題。

**使用條件與驗證範圍**

需要指定標的或提供資料。研究應核對原始來源、期間與單位；此處是使用提示詞，沒有執行研究、給出即時報價或建立排程。

**安裝位置參考**

- `~\.codex\skills\management-deep-dive\SKILL.md`

**官方來源**

https://github.com/xbtlin/ai-berkshire

## 公司新聞脈搏

識別名稱：`news-pulse`　分類：研究

整理股價或公司事件的時間線，辨別消息、傳聞與推論。

```text
用 news-pulse 調查我指定股票最近的異動，分別核對公司公告、產業消息與市場背景，列出事件發生日與報導日，標示無法證實的傳聞。
```

**預期得到**

有時間軸與來源的歸因分析；不是僅靠價格推測原因。

**使用條件與驗證範圍**

需要指定標的或提供資料。研究應核對原始來源、期間與單位；此處是使用提示詞，沒有執行研究、給出即時報價或建立排程。 技能包含多角色協作，實際可用的代理與外部整合依當次環境而定。

**安裝位置參考**

- `~\.codex\skills\news-pulse\SKILL.md`

**官方來源**

https://github.com/xbtlin/ai-berkshire

## 投資組合檢視

識別名稱：`portfolio-review`　分類：研究

依持股、產業與風險檢查組合集中及論點重疊。

```text
用 portfolio-review 檢查我提供的去識別化持股表，整理產業曝險、集中度與重複風險，不自行發出交易指令。
```

**預期得到**

組合曝險表與需要決策的問題。

**使用條件與驗證範圍**

需要指定標的或提供資料。研究應核對原始來源、期間與單位；此處是使用提示詞，沒有執行研究、給出即時報價或建立排程。

**安裝位置參考**

- `~\.codex\skills\portfolio-review\SKILL.md`

**官方來源**

https://github.com/xbtlin/ai-berkshire

## 未上市公司研究

識別名稱：`private-company-research`　分類：研究

以可取得的一手證據研究未上市公司的生意與限制。

```text
用 private-company-research 研究我指定的未上市公司，區分公開證實資訊、管理層說法與估計，明列缺乏財報造成的限制。
```

**預期得到**

來源分級的公司研究與資料缺口。

**使用條件與驗證範圍**

需要指定標的或提供資料。研究應核對原始來源、期間與單位；此處是使用提示詞，沒有執行研究、給出即時報價或建立排程。 技能包含多角色協作，實際可用的代理與外部整合依當次環境而定。

**安裝位置參考**

- `~\.codex\skills\private-company-research\SKILL.md`

**官方來源**

https://github.com/xbtlin/ai-berkshire

## 企業品質快篩

識別名稱：`quality-screen`　分類：研究

依企業品質指標快速辨認問題與值得深入研究的候選。

```text
用 quality-screen 篩選我提供的五家公司，逐項列數據口徑、排除原因與資料不足，不用缺漏數字替候選加分。
```

**預期得到**

篩選結果、依據與需要進一步研究的候選。

**使用條件與驗證範圍**

需要指定標的或提供資料。研究應核對原始來源、期間與單位；此處是使用提示詞，沒有執行研究、給出即時報價或建立排程。

**安裝位置參考**

- `~\.codex\skills\quality-screen\SKILL.md`

**官方來源**

https://github.com/xbtlin/ai-berkshire

## 投資論點漂移檢查

識別名稱：`thesis-drift`　分類：研究

對照原始論點與新事實，辨別基本面變化及措辭改寫。

```text
用 thesis-drift 對照我的原始研究與這季更新，分開列出新事實、原假設失效、只是措辭改變的地方，以及是否要重做研究。
```

**預期得到**

論點差異、失效條件與重新研究的觸發點。

**使用條件與驗證範圍**

需要指定標的或提供資料。研究應核對原始來源、期間與單位；此處是使用提示詞，沒有執行研究、給出即時報價或建立排程。

**安裝位置參考**

- `~\.codex\skills\thesis-drift\SKILL.md`

**官方來源**

https://github.com/xbtlin/ai-berkshire

## 投資論點追蹤

識別名稱：`thesis-tracker`　分類：研究

將買入後需要追蹤的指標、門檻與資訊來源具體化。

```text
用 thesis-tracker 把這份研究轉為追蹤清單，列出指標、原始基準、下次公告時間與觸發重審的條件。這次先不要建立排程。
```

**預期得到**

可持續更新的論點追蹤表。

**使用條件與驗證範圍**

需要指定標的或提供資料。研究應核對原始來源、期間與單位；此處是使用提示詞，沒有執行研究、給出即時報價或建立排程。

**安裝位置參考**

- `~\.codex\skills\thesis-tracker\SKILL.md`

**官方來源**

https://github.com/xbtlin/ai-berkshire

## 研究文章編輯

識別名稱：`wechat-article`　分類：研究

以作者、編輯與讀者觀點將研究轉為可閱讀文章。

```text
用 wechat-article 把這份研究改寫成繁體中文文章，保留來源與風險，再從編輯和讀者角度檢查，先輸出本機草稿供我看。
```

**預期得到**

經多角度修訂的文章草稿；不自動對外發送。

**使用條件與驗證範圍**

需要指定標的或提供資料。研究應核對原始來源、期間與單位；此處是使用提示詞，沒有執行研究、給出即時報價或建立排程。 技能包含多角色協作，實際可用的代理與外部整合依當次環境而定。

**安裝位置參考**

- `~\.codex\skills\wechat-article\SKILL.md`

**官方來源**

https://github.com/xbtlin/ai-berkshire

## API 與模組介面

識別名稱：`api-and-interface-design`　分類：工程

設計穩定的輸入輸出、錯誤語意與模組邊界。

```text
使用 api-and-interface-design 設計股票查詢 API，定義成功、沒有訊號、找不到股票與下載失敗的不同回應，附上 JSON 範例。
```

**預期得到**

介面契約、錯誤格式與使用例。

**使用條件與驗證範圍**

在指定的專案或檔案上使用；實際工具、框架與前置條件以本機 SKILL.md 及當次環境為準。這份文件未替每個例子重新執行一次。

**安裝位置參考**

- `~\.codex\skills\api-and-interface-design\SKILL.md`

**官方來源**

未留存可核對的上游網址，不推測來源。

## 瀏覽器實際驗證

識別名稱：`browser-testing-with-devtools`　分類：工程

在真實瀏覽器檢查畫面、DOM、錯誤及互動行為。

```text
用 browser-testing-with-devtools 驗證本機這個頁面的搜尋、手機版排版與空結果狀態，回報瀏覽器實際觀察及尚未驗證的範圍。
```

**預期得到**

可重現的瀏覽器檢查結果。

**使用條件與驗證範圍**

在指定的專案或檔案上使用；實際工具、框架與前置條件以本機 SKILL.md 及當次環境為準。這份文件未替每個例子重新執行一次。

**安裝位置參考**

- `~\.codex\skills\browser-testing-with-devtools\SKILL.md`

**官方來源**

未留存可核對的上游網址，不推測來源。

## CI／CD 與自動化

識別名稱：`ci-cd-and-automation`　分類：工程

建立建置、測試與部署流程的必要檢查。

```text
用 ci-cd-and-automation 為這個專案加入 GitHub Actions，執行既有型別、測試與建置。先建立可審查的流程，不部署正式環境。
```

**預期得到**

CI 設定與本機驗證；正式部署另列結果。

**使用條件與驗證範圍**

在指定的專案或檔案上使用；實際工具、框架與前置條件以本機 SKILL.md 及當次環境為準。這份文件未替每個例子重新執行一次。

**安裝位置參考**

- `~\.codex\skills\ci-cd-and-automation\SKILL.md`

**官方來源**

未留存可核對的上游網址，不推測來源。

## 程式碼品質審查

識別名稱：`code-review-and-quality`　分類：工程

從正確性、可維護性、風險與測試檢查改動。

```text
用 code-review-and-quality 審查目前 diff，依嚴重程度列出可操作問題，附檔案位置、觸發條件與影響，不為湊數提出風格偏好。
```

**預期得到**

依風險排序的審查發現。

**使用條件與驗證範圍**

在指定的專案或檔案上使用；實際工具、框架與前置條件以本機 SKILL.md 及當次環境為準。這份文件未替每個例子重新執行一次。

**安裝位置參考**

- `~\.codex\skills\code-review-and-quality\SKILL.md`

**官方來源**

未留存可核對的上游網址，不推測來源。

## 程式碼簡化

識別名稱：`code-simplification`　分類：工程

在維持行為的前提下降低分支、重複與理解成本。

```text
用 code-simplification 簡化這個函式，保留外部行為與資料格式，說明刪除了哪些不必要的複雜度，執行相關測試。
```

**預期得到**

較簡單的實作與行為保持證據。

**使用條件與驗證範圍**

在指定的專案或檔案上使用；實際工具、框架與前置條件以本機 SKILL.md 及當次環境為準。這份文件未替每個例子重新執行一次。

**安裝位置參考**

- `~\.codex\skills\code-simplification\SKILL.md`

**官方來源**

未留存可核對的上游網址，不推測來源。

## 代理工作脈絡整理

識別名稱：`context-engineering`　分類：工程

整理規則、入口與必要背景，減少代理反覆搜尋。

```text
用 context-engineering 檢查這個專案的代理說明，找出過時、互相矛盾與缺少的入口，先提出最小調整清單。
```

**預期得到**

精簡的脈絡改善建議。

**使用條件與驗證範圍**

在指定的專案或檔案上使用；實際工具、框架與前置條件以本機 SKILL.md 及當次環境為準。這份文件未替每個例子重新執行一次。

**安裝位置參考**

- `~\.codex\skills\context-engineering\SKILL.md`

**官方來源**

未留存可核對的上游網址，不推測來源。

## 系統化除錯

識別名稱：`debugging-and-error-recovery`　分類：工程

先重現、定位及縮小問題，再修正根因與驗證。

```text
用 debugging-and-error-recovery 調查這份錯誤日誌，先建立最小重現，區分環境、輸入與程式問題，再提出有證據的修正。
```

**預期得到**

根因、最小重現及修正驗證。

**使用條件與驗證範圍**

在指定的專案或檔案上使用；實際工具、框架與前置條件以本機 SKILL.md 及當次環境為準。這份文件未替每個例子重新執行一次。

**安裝位置參考**

- `~\.codex\skills\debugging-and-error-recovery\SKILL.md`

**官方來源**

未留存可核對的上游網址，不推測來源。

## 淘汰與遷移

識別名稱：`deprecation-and-migration`　分類：工程

規劃舊系統到新介面的相容、資料遷移與回復。

```text
用 deprecation-and-migration 規劃把舊 JSON 格式遷移到新版，列出相容期、資料檢查、回復方法與驗收條件，先不更動正式資料。
```

**預期得到**

分階段遷移與回復計畫。

**使用條件與驗證範圍**

在指定的專案或檔案上使用；實際工具、框架與前置條件以本機 SKILL.md 及當次環境為準。這份文件未替每個例子重新執行一次。

**安裝位置參考**

- `~\.codex\skills\deprecation-and-migration\SKILL.md`

**官方來源**

未留存可核對的上游網址，不推測來源。

## 文件與架構決策紀錄

識別名稱：`documentation-and-adrs`　分類：工程

記錄架構選擇、替代方案、取捨及後續影響。

```text
用 documentation-and-adrs 替這次選擇 SQLite 而不是雲端資料庫寫一份 ADR，記錄需求、替代方案、取捨與重新評估條件。
```

**預期得到**

能讓後續維護者理解原因的 ADR。

**使用條件與驗證範圍**

在指定的專案或檔案上使用；實際工具、框架與前置條件以本機 SKILL.md 及當次環境為準。這份文件未替每個例子重新執行一次。

**安裝位置參考**

- `~\.codex\skills\documentation-and-adrs\SKILL.md`

**官方來源**

未留存可核對的上游網址，不推測來源。

## 前端介面工程

識別名稱：`frontend-ui-engineering`　分類：工程

建立結構清楚、可存取且能在手機運作的介面。

```text
用 frontend-ui-engineering 製作這個工具的操作頁，使用真實內容、清楚狀態與鍵盤焦點，完成後測試桌面和手機尺寸。
```

**預期得到**

可操作的介面與畫面驗證。

**使用條件與驗證範圍**

在指定的專案或檔案上使用；實際工具、框架與前置條件以本機 SKILL.md 及當次環境為準。這份文件未替每個例子重新執行一次。

**安裝位置參考**

- `~\.codex\skills\frontend-ui-engineering\SKILL.md`

**官方來源**

未留存可核對的上游網址，不推測來源。

## Git 工作流程

識別名稱：`git-workflow-and-versioning`　分類：工程

整理分支、提交、版本及多人變更的安全邊界。

```text
用 git-workflow-and-versioning 檢查目前 Git 狀態，保留已有修改，將這次已驗證的改動整理成一個具體可讀的提交。
```

**預期得到**

清楚的 diff、分支與提交紀錄。

**使用條件與驗證範圍**

在指定的專案或檔案上使用；實際工具、框架與前置條件以本機 SKILL.md 及當次環境為準。這份文件未替每個例子重新執行一次。

**安裝位置參考**

- `~\.codex\skills\git-workflow-and-versioning\SKILL.md`

**官方來源**

未留存可核對的上游網址，不推測來源。

## 點子收斂

識別名稱：`idea-refine`　分類：工程

透過發散與收斂把模糊想法整理成實際需求。

```text
用 idea-refine 幫我收斂一個單手可操作的記帳工具，先整理三個方向與差異，再選出最小可用範圍。
```

**預期得到**

可比較的方向與收斂後需求。

**使用條件與驗證範圍**

在指定的專案或檔案上使用；實際工具、框架與前置條件以本機 SKILL.md 及當次環境為準。這份文件未替每個例子重新執行一次。

**安裝位置參考**

- `~\.codex\skills\idea-refine\SKILL.md`

**官方來源**

未留存可核對的上游網址，不推測來源。

## 漸進式實作

識別名稱：`incremental-implementation`　分類：工程

把跨檔案改動切成能分段驗證的小步驟。

```text
用 incremental-implementation 將這個需求拆成最小可驗證切片，先完成一條端到端路徑，每一段完成後檢查結果再擴充。
```

**預期得到**

逐步可用的功能與每段驗證。

**使用條件與驗證範圍**

在指定的專案或檔案上使用；實際工具、框架與前置條件以本機 SKILL.md 及當次環境為準。這份文件未替每個例子重新執行一次。

**安裝位置參考**

- `~\.codex\skills\incremental-implementation\SKILL.md`

**官方來源**

未留存可核對的上游網址，不推測來源。

## 精準與克制的修改

識別名稱：`karpathy-guidelines`　分類：工程

保留必要假設，用最小變更達成可驗證目標。

```text
依 karpathy-guidelines 修正這個錯誤，先說明成功條件，只改相關路徑，避免順便重構其他模組。
```

**預期得到**

範圍清楚的修正與驗證。

**使用條件與驗證範圍**

在指定的專案或檔案上使用；實際工具、框架與前置條件以本機 SKILL.md 及當次環境為準。這份文件未替每個例子重新執行一次。

**安裝位置參考**

- `~\.codex\skills\karpathy-guidelines\SKILL.md`

**官方來源**

未留存可核對的上游網址，不推測來源。

## OpenSpec 執行變更

識別名稱：`openspec-apply-change`　分類：工程

依既有 OpenSpec 變更的任務逐項實作。

```text
用 openspec-apply-change 實作我指定的現有 change，先讀規格與待辦，再逐項執行，完成後更新任務狀態。
```

**預期得到**

對應規格的程式修改與完成紀錄。

**使用條件與驗證範圍**

在指定的專案或檔案上使用；實際工具、框架與前置條件以本機 SKILL.md 及當次環境為準。這份文件未替每個例子重新執行一次。

**安裝位置參考**

- `~\.codex\skills\openspec-apply-change\SKILL.md`

**官方來源**

未留存可核對的上游網址，不推測來源。

## OpenSpec 封存變更

識別名稱：`openspec-archive-change`　分類：工程

在完成條件成立後封存 OpenSpec 變更。

```text
用 openspec-archive-change 檢查這個 change 是否符合封存條件，確認未完成事項與規格同步後，再封存已完成的變更。
```

**預期得到**

可追溯的封存與規格狀態。

**使用條件與驗證範圍**

在指定的專案或檔案上使用；實際工具、框架與前置條件以本機 SKILL.md 及當次環境為準。這份文件未替每個例子重新執行一次。

**安裝位置參考**

- `~\.codex\skills\openspec-archive-change\SKILL.md`

**官方來源**

未留存可核對的上游網址，不推測來源。

## OpenSpec 探索

識別名稱：`openspec-explore`　分類：工程

在實作前探索需求、限制及替代方案。

```text
用 openspec-explore 討論這個功能的資料模型與例外情境，先留在探索階段，不直接修改實作。
```

**預期得到**

問題整理、選項與待決策事項。

**使用條件與驗證範圍**

在指定的專案或檔案上使用；實際工具、框架與前置條件以本機 SKILL.md 及當次環境為準。這份文件未替每個例子重新執行一次。

**安裝位置參考**

- `~\.codex\skills\openspec-explore\SKILL.md`

**官方來源**

未留存可核對的上游網址，不推測來源。

## OpenSpec 提案

識別名稱：`openspec-propose`　分類：工程

將清楚需求整理成 proposal、設計、規格與任務。

```text
用 openspec-propose 為匯出報表功能建立變更提案，包含行為、邊界、驗收與任務，先讓我審查再實作。
```

**預期得到**

可審查的變更文件組。

**使用條件與驗證範圍**

在指定的專案或檔案上使用；實際工具、框架與前置條件以本機 SKILL.md 及當次環境為準。這份文件未替每個例子重新執行一次。

**安裝位置參考**

- `~\.codex\skills\openspec-propose\SKILL.md`

**官方來源**

未留存可核對的上游網址，不推測來源。

## 效能優化

識別名稱：`performance-optimization`　分類：工程

根據量測找出瓶頸，並驗證改善是否成立。

```text
用 performance-optimization 調查這個頁面載入緩慢的原因，先建立基準，再改善最大瓶頸，比較同條件下的結果。
```

**預期得到**

效能基準、瓶頸證據與改善量測。

**使用條件與驗證範圍**

在指定的專案或檔案上使用；實際工具、框架與前置條件以本機 SKILL.md 及當次環境為準。這份文件未替每個例子重新執行一次。

**安裝位置參考**

- `~\.codex\skills\performance-optimization\SKILL.md`

**官方來源**

未留存可核對的上游網址，不推測來源。

## 規劃與任務分解

識別名稱：`planning-and-task-breakdown`　分類：工程

把需求拆成有順序、依賴與驗收的任務。

```text
用 planning-and-task-breakdown 將這份規格拆成可執行任務，標示依賴、每項交付物與完成條件，避免一次加入額外功能。
```

**預期得到**

任務順序、依賴與驗收清單。

**使用條件與驗證範圍**

在指定的專案或檔案上使用；實際工具、框架與前置條件以本機 SKILL.md 及當次環境為準。這份文件未替每個例子重新執行一次。

**安裝位置參考**

- `~\.codex\skills\planning-and-task-breakdown\SKILL.md`

**官方來源**

未留存可核對的上游網址，不推測來源。

## 安全性與強化

識別名稱：`security-and-hardening`　分類：工程

檢查輸入、登入、資料儲存與外部服務的風險。

```text
用 security-and-hardening 檢查這個登入 API 與檔案上傳流程，列出可實際觸發的問題，優先修正驗證與存取邊界。
```

**預期得到**

具體風險、修正與驗證。

**使用條件與驗證範圍**

在指定的專案或檔案上使用；實際工具、框架與前置條件以本機 SKILL.md 及當次環境為準。這份文件未替每個例子重新執行一次。

**安裝位置參考**

- `~\.codex\skills\security-and-hardening\SKILL.md`

**官方來源**

未留存可核對的上游網址，不推測來源。

## 正式上線準備

識別名稱：`shipping-and-launch`　分類：工程

確認部署、回復、監控與實際線上行為。

```text
用 shipping-and-launch 檢查這個網站的上線準備，列出建置、環境設定、登入、回復與正式網址驗證；不要把本機測試當成已部署。
```

**預期得到**

上線驗收、部署結果及尚未完成項目。

**使用條件與驗證範圍**

在指定的專案或檔案上使用；實際工具、框架與前置條件以本機 SKILL.md 及當次環境為準。這份文件未替每個例子重新執行一次。

**安裝位置參考**

- `~\.codex\skills\shipping-and-launch\SKILL.md`

**官方來源**

未留存可核對的上游網址，不推測來源。

## 依官方文件實作

識別名稱：`source-driven-development`　分類：工程

以當前官方規格支撐介面與函式的實作選擇。

```text
用 source-driven-development 實作這個 SDK 串接，先查目前官方介面與版本，再寫最小範例並驗證，不使用憑記憶猜的參數。
```

**預期得到**

附官方依據的實作與實測結果。

**使用條件與驗證範圍**

在指定的專案或檔案上使用；實際工具、框架與前置條件以本機 SKILL.md 及當次環境為準。這份文件未替每個例子重新執行一次。

**安裝位置參考**

- `~\.codex\skills\source-driven-development\SKILL.md`

**官方來源**

未留存可核對的上游網址，不推測來源。

## 先規格再實作

識別名稱：`spec-driven-development`　分類：工程

將不明確需求轉為行為、邊界及驗收規格。

```text
用 spec-driven-development 整理這個新功能的規格，列出正常與失敗情境、資料契約與驗收條件，先讓我確認。
```

**預期得到**

可執行且可驗收的功能規格。

**使用條件與驗證範圍**

在指定的專案或檔案上使用；實際工具、框架與前置條件以本機 SKILL.md 及當次環境為準。這份文件未替每個例子重新執行一次。

**安裝位置參考**

- `~\.codex\skills\spec-driven-development\SKILL.md`

**官方來源**

未留存可核對的上游網址，不推測來源。

## 測試驅動開發

識別名稱：`test-driven-development`　分類：工程

用能描述行為的測試引導邏輯與錯誤修正。

```text
用 test-driven-development 修正這個計算邏輯，先寫能重現錯誤的測試，確認失敗後修正，再保留回歸驗證。
```

**預期得到**

有意義的失敗到通過驗證。

**使用條件與驗證範圍**

在指定的專案或檔案上使用；實際工具、框架與前置條件以本機 SKILL.md 及當次環境為準。這份文件未替每個例子重新執行一次。

**安裝位置參考**

- `~\.codex\skills\test-driven-development\SKILL.md`

**官方來源**

未留存可核對的上游網址，不推測來源。

## 網頁動效實作

識別名稱：`animate`　分類：設計

依目的、時序與中斷方式設計網頁動態。

```text
用 animate 替這個展開面板加入短暫、可中斷的開闔動效，支援 reduced motion 並維持鍵盤操作。
```

**預期得到**

有明確用途且可降級的動效。

**使用條件與驗證範圍**

在指定的專案或檔案上使用；實際工具、框架與前置條件以本機 SKILL.md 及當次環境為準。這份文件未替每個例子重新執行一次。

**安裝位置參考**

- `~\.agents\skills\animate\SKILL.md`

**官方來源**

未留存可核對的上游網址，不推測來源。

## Expo 與原生動畫

識別名稱：`animate-expo`　分類：設計

以 React Native 動畫與手勢工具建立手機互動。

```text
用 animate-expo 替這個 Expo bottom sheet 加入拖曳、彈簧回位與 reduced motion，檢查手勢和捲動衝突。
```

**預期得到**

可操作的原生手勢與動畫。

**使用條件與驗證範圍**

在指定的專案或檔案上使用；實際工具、框架與前置條件以本機 SKILL.md 及當次環境為準。這份文件未替每個例子重新執行一次。

**安裝位置參考**

- `~\.agents\skills\animate-expo\SKILL.md`

**官方來源**

未留存可核對的上游網址，不推測來源。

## 動效效能診斷

識別名稱：`animation-performance`　分類：設計

找出動畫掉幀的重算、繪製與執行緒成本。

```text
用 animation-performance 分析這個捲動動畫掉幀的原因，量測後優先處理會觸發 layout 或 paint 的屬性。
```

**預期得到**

動畫瓶頸與修正前後比較。

**使用條件與驗證範圍**

在指定的專案或檔案上使用；實際工具、框架與前置條件以本機 SKILL.md 及當次環境為準。這份文件未替每個例子重新執行一次。

**安裝位置參考**

- `~\.agents\skills\animation-performance\SKILL.md`

**官方來源**

未留存可核對的上游網址，不推測來源。

## 動效名稱查找

識別名稱：`animation-vocabulary`　分類：設計

將描述性的動畫說法對應到正確術語。

```text
用 animation-vocabulary 說明「拖到底後像橡皮筋拉回來」的效果叫什麼，提供適用情境與一段可交給工程師的描述。
```

**預期得到**

術語、簡短說明及可重用的需求描述。

**使用條件與驗證範圍**

在指定的專案或檔案上使用；實際工具、框架與前置條件以本機 SKILL.md 及當次環境為準。這份文件未替每個例子重新執行一次。

**安裝位置參考**

- `~\.agents\skills\animation-vocabulary\SKILL.md`

**官方來源**

未留存可核對的上游網址，不推測來源。

## Apple 互動設計原則

識別名稱：`apple-design`　分類：設計

把物理感、手勢與克制的回饋運用在網頁介面。

```text
用 apple-design 檢查這個滑動操作頁，改善手勢回饋、層次與中斷行為，保留清楚的內容對比。
```

**預期得到**

手勢、動態與視覺層次改善。

**使用條件與驗證範圍**

在指定的專案或檔案上使用；實際工具、框架與前置條件以本機 SKILL.md 及當次環境為準。這份文件未替每個例子重新執行一次。

**安裝位置參考**

- `~\.agents\skills\apple-design\SKILL.md`

**官方來源**

未留存可核對的上游網址，不推測來源。

## Sonner 提示訊息

識別名稱：`ask-sonner`　分類：設計

處理 React toast 的安裝、狀態、更新與樣式。

```text
用 ask-sonner 修正這個儲存操作的 toast，處理載入、成功、失敗與重複點擊，避免同一訊息出現兩次。
```

**預期得到**

一致且可理解的操作提示。

**使用條件與驗證範圍**

在指定的專案或檔案上使用；實際工具、框架與前置條件以本機 SKILL.md 及當次環境為準。這份文件未替每個例子重新執行一次。

**安裝位置參考**

- `~\.agents\skills\ask-sonner\SKILL.md`

**官方來源**

未留存可核對的上游網址，不推測來源。

## 橫幅設計

識別名稱：`banner-design`　分類：設計

依版位、文字與品牌方向設計橫幅。

```text
用 banner-design 製作一張研究週報的橫幅，先比較兩個視覺方向，保留標題與日期的可讀性，輸出可分享尺寸。
```

**預期得到**

指定尺寸的橫幅與方向說明。

**使用條件與驗證範圍**

在指定的專案或檔案上使用；實際工具、框架與前置條件以本機 SKILL.md 及當次環境為準。這份文件未替每個例子重新執行一次。

**安裝位置參考**

- `~\.agents\skills\banner-design\SKILL.md`

**官方來源**

未留存可核對的上游網址，不推測來源。

## 品牌語氣與識別

識別名稱：`brand`　分類：設計

整理品牌定位、語氣及視覺一致性。

```text
用 brand 為這個研究工具整理品牌語氣、用字與配色原則，附上首頁標題和錯誤訊息的正反例。
```

**預期得到**

可實際套用的品牌指南。

**使用條件與驗證範圍**

在指定的專案或檔案上使用；實際工具、框架與前置條件以本機 SKILL.md 及當次環境為準。這份文件未替每個例子重新執行一次。

**安裝位置參考**

- `~\.agents\skills\brand\SKILL.md`

**官方來源**

未留存可核對的上游網址，不推測來源。

## 品牌視覺提案

識別名稱：`brandkit`　分類：設計

產生有一致方向的品牌識別與應用視覺。

```text
用 brandkit 為這個讀書 App 做一份簡潔品牌提案，包含標誌概念、色彩與兩個使用情境，不堆砌無關物件。
```

**預期得到**

品牌方向與可展示的視覺稿。

**使用條件與驗證範圍**

在指定的專案或檔案上使用；實際工具、框架與前置條件以本機 SKILL.md 及當次環境為準。這份文件未替每個例子重新執行一次。

**安裝位置參考**

- `~\.agents\skills\brandkit\SKILL.md`

**官方來源**

未留存可核對的上游網址，不推測來源。

## 介面極端資料測試

識別名稱：`break-ui`　分類：設計

用長字、空資料、多語與極端值測出畫面問題。

```text
用 break-ui 測試這個表格，加入超長公司名、空數字、中文與大量筆數，列出每個破版位置與修正。
```

**預期得到**

壓力資料展示與可重現的 UI 問題。

**使用條件與驗證範圍**

在指定的專案或檔案上使用；實際工具、框架與前置條件以本機 SKILL.md 及當次環境為準。這份文件未替每個例子重新執行一次。

**安裝位置參考**

- `~\.agents\skills\break-ui\SKILL.md`

**官方來源**

未留存可核對的上游網址，不推測來源。

## 綜合視覺設計

識別名稱：`design`　分類：設計

處理品牌、標誌、橫幅與簡報等設計任務。

```text
用 design 替這份產業報告設計封面與圖表風格，先提出方向，再製作符合相同色彩與字體的範例。
```

**預期得到**

一致的視覺方向與設計產物。

**使用條件與驗證範圍**

在指定的專案或檔案上使用；實際工具、框架與前置條件以本機 SKILL.md 及當次環境為準。這份文件未替每個例子重新執行一次。

**安裝位置參考**

- `~\.agents\skills\design\SKILL.md`

**官方來源**

未留存可核對的上游網址，不推測來源。

## 設計系統

識別名稱：`design-system`　分類：設計

定義色彩、間距、字體 token 與元件規則。

```text
用 design-system 整理這個產品的基本 token 與按鈕、欄位、狀態標籤規格，避免每個頁面自行決定數值。
```

**預期得到**

分層 token 與元件規格。

**使用條件與驗證範圍**

在指定的專案或檔案上使用；實際工具、框架與前置條件以本機 SKILL.md 及當次環境為準。這份文件未替每個例子重新執行一次。

**安裝位置參考**

- `~\.agents\skills\design-system\SKILL.md`

**官方來源**

未留存可核對的上游網址，不推測來源。

## 前端視覺設計

識別名稱：`design-taste-frontend`　分類：設計

依內容與品牌打造具有判斷的頁面風格。

```text
用 design-taste-frontend 改善這個工具首頁，先檢查現有內容與層級，再選一個符合研究用途的視覺方向並實作。
```

**預期得到**

有內容依據的頁面設計與實作。

**使用條件與驗證範圍**

在指定的專案或檔案上使用；實際工具、框架與前置條件以本機 SKILL.md 及當次環境為準。這份文件未替每個例子重新執行一次。

**安裝位置參考**

- `~\.agents\skills\design-taste-frontend\SKILL.md`

**官方來源**

未留存可核對的上游網址，不推測來源。

## 前端視覺設計 v1

識別名稱：`design-taste-frontend-v1`　分類：設計

保留舊版設計規則，供依賴舊流程的專案使用。

```text
這個舊專案明確沿用 design-taste-frontend-v1，請只依 v1 規則改善排版，保持與已完成頁面一致。
```

**預期得到**

與既有 v1 專案一致的修改。

**使用條件與驗證範圍**

僅在明確要沿用舊版時指定此技能；一般新設計選 design-taste-frontend。

**安裝位置參考**

- `~\.agents\skills\design-taste-frontend-v1\SKILL.md`

**官方來源**

未留存可核對的上游網址，不推測來源。

## 介面細節打磨

識別名稱：`emil-design-eng`　分類：設計

改善操作回饋、動畫細節與元件質感。

```text
用 emil-design-eng 打磨這個搜尋元件，檢查載入、鍵盤選取、焦點與開闔細節，避免多餘裝飾。
```

**預期得到**

細緻且一致的元件互動。

**使用條件與驗證範圍**

在指定的專案或檔案上使用；實際工具、框架與前置條件以本機 SKILL.md 及當次環境為準。這份文件未替每個例子重新執行一次。

**安裝位置參考**

- `~\.agents\skills\emil-design-eng\SKILL.md`

**官方來源**

未留存可核對的上游網址，不推測來源。

## 尋找適合的動效

識別名稱：`find-animation-opportunities`　分類：設計

唯讀盤點哪些操作值得加入動畫及其理由。

```text
用 find-animation-opportunities 檢查這個介面，列出真正有助理解的三個動效機會與應該保持靜態的地方，先不要修改程式。
```

**預期得到**

有目的、數值與優先序的動效建議。

**使用條件與驗證範圍**

在指定的專案或檔案上使用；實際工具、框架與前置條件以本機 SKILL.md 及當次環境為準。這份文件未替每個例子重新執行一次。

**安裝位置參考**

- `~\.agents\skills\find-animation-opportunities\SKILL.md`

**官方來源**

未留存可核對的上游網址，不推測來源。

## 完整輸出約束

識別名稱：`full-output-enforcement`　分類：工程

在明確需要完整內容時避免省略、佔位與片段交付。

```text
使用 full-output-enforcement 輸出這份完整設定檔，不用「其餘略」或省略號代替必要內容；若必須分段，保持能完整重組。
```

**預期得到**

沒有必要內容缺漏的交付。

**使用條件與驗證範圍**

在指定的專案或檔案上使用；實際工具、框架與前置條件以本機 SKILL.md 及當次環境為準。這份文件未替每個例子重新執行一次。

**安裝位置參考**

- `~\.agents\skills\full-output-enforcement\SKILL.md`

**官方來源**

未留存可核對的上游網址，不推測來源。

## 視覺與 GSAP 動態風格

識別名稱：`gpt-taste`　分類：設計

以強烈版面節奏及 GSAP 建立特定風格頁面。

```text
用 gpt-taste 規劃這個展示頁的版面節奏與捲動動效，先確認適用範圍，手機與 reduced motion 需提供靜態版本。
```

**預期得到**

具特定風格的展示介面。

**使用條件與驗證範圍**

在指定的專案或檔案上使用；實際工具、框架與前置條件以本機 SKILL.md 及當次環境為準。這份文件未替每個例子重新執行一次。

**安裝位置參考**

- `~\.agents\skills\gpt-taste\SKILL.md`

**官方來源**

未留存可核對的上游網址，不推測來源。

## 高質感視覺規範

識別名稱：`high-end-visual-design`　分類：設計

透過字體、間距、色彩與層次改善整體質感。

```text
用 high-end-visual-design 改善這個產品介紹頁，先建立可讀的字級與留白，再統一按鈕和圖表的視覺語言。
```

**預期得到**

一致且精緻的視覺修改。

**使用條件與驗證範圍**

在指定的專案或檔案上使用；實際工具、框架與前置條件以本機 SKILL.md 及當次環境為準。這份文件未替每個例子重新執行一次。

**安裝位置參考**

- `~\.agents\skills\high-end-visual-design\SKILL.md`

**官方來源**

未留存可核對的上游網址，不推測來源。

## 設計圖到介面

識別名稱：`image-to-code`　分類：設計

先產生並檢視設計影像，再依影像實作頁面。

```text
用 image-to-code 為這個首頁先製作可閱讀的分區設計圖，讓我確認後再依圖實作，不要跳過設計影像檢視。
```

**預期得到**

分區視覺稿與對應前端實作。

**使用條件與驗證範圍**

此技能包含先產生設計圖、檢視，再實作的流程；影像工具可用性與用量由當次環境決定。

**安裝位置參考**

- `~\.agents\skills\image-to-code\SKILL.md`

**官方來源**

未留存可核對的上游網址，不推測來源。

## 手機畫面概念圖

識別名稱：`imagegen-frontend-mobile`　分類：設計

產生符合 App 使用情境的手機畫面視覺概念。

```text
用 imagegen-frontend-mobile 畫出記帳 App 的新增紀錄與月曆畫面，採繁體中文、大字與單手操作，先提供概念稿。
```

**預期得到**

可檢視的手機 UI 視覺提案。

**使用條件與驗證範圍**

在指定的專案或檔案上使用；實際工具、框架與前置條件以本機 SKILL.md 及當次環境為準。這份文件未替每個例子重新執行一次。

**安裝位置參考**

- `~\.agents\skills\imagegen-frontend-mobile\SKILL.md`

**官方來源**

未留存可核對的上游網址，不推測來源。

## 網頁分區視覺稿

識別名稱：`imagegen-frontend-web`　分類：設計

為網頁每個區塊產生分開且可讀的設計參考圖。

```text
用 imagegen-frontend-web 製作這個網站的首頁、功能與價格三個區塊，各輸出一張獨立橫向設計圖。
```

**預期得到**

每區獨立的高可讀參考圖。

**使用條件與驗證範圍**

在指定的專案或檔案上使用；實際工具、框架與前置條件以本機 SKILL.md 及當次環境為準。這份文件未替每個例子重新執行一次。

**安裝位置參考**

- `~\.agents\skills\imagegen-frontend-web\SKILL.md`

**官方來源**

未留存可核對的上游網址，不推測來源。

## 動效改善計畫

識別名稱：`improve-animations`　分類：設計

唯讀審查現有動畫並提出可交付的改善方案。

```text
用 improve-animations 盤點這個專案的動畫，依問題優先序寫出改善計畫與驗收方式，這次只提出計畫。
```

**預期得到**

可交給實作者的動效改善清單。

**使用條件與驗證範圍**

在指定的專案或檔案上使用；實際工具、框架與前置條件以本機 SKILL.md 及當次環境為準。這份文件未替每個例子重新執行一次。

**安裝位置參考**

- `~\.agents\skills\improve-animations\SKILL.md`

**官方來源**

未留存可核對的上游網址，不推測來源。

## 機械感資料介面

識別名稱：`industrial-brutalist-ui`　分類：設計

以嚴謹網格、強烈字級與實用標記呈現資料。

```text
用 industrial-brutalist-ui 設計一個唯讀系統狀態頁，強調數據對齊、清楚標籤與可讀性，避免裝飾遮蔽資訊。
```

**預期得到**

機械感的資料展示頁。

**使用條件與驗證範圍**

在指定的專案或檔案上使用；實際工具、框架與前置條件以本機 SKILL.md 及當次環境為準。這份文件未替每個例子重新執行一次。

**安裝位置參考**

- `~\.agents\skills\industrial-brutalist-ui\SKILL.md`

**官方來源**

未留存可核對的上游網址，不推測來源。

## 極簡編輯式介面

識別名稱：`minimalist-ui`　分類：設計

用溫和單色、清楚字體與扁平版面呈現內容。

```text
用 minimalist-ui 設計這份研究文章列表，重點是標題、日期與閱讀進度，使用克制色彩與清楚留白。
```

**預期得到**

以內容閱讀為主的極簡介面。

**使用條件與驗證範圍**

在指定的專案或檔案上使用；實際工具、框架與前置條件以本機 SKILL.md 及當次環境為準。這份文件未替每個例子重新執行一次。

**安裝位置參考**

- `~\.agents\skills\minimalist-ui\SKILL.md`

**官方來源**

未留存可核對的上游網址，不推測來源。

## 網頁手機原生感

識別名稱：`mobile-native`　分類：設計

修正安全區、觸控、鍵盤與捲動等手機體驗。

```text
用 mobile-native 檢查這個 PWA 的手機體驗，處理安全區、輸入放大、固定底列與觸控狀態，分清模擬器與實機驗證。
```

**預期得到**

更適合手機操作的網頁及驗證邊界。

**使用條件與驗證範圍**

在指定的專案或檔案上使用；實際工具、框架與前置條件以本機 SKILL.md 及當次環境為準。這份文件未替每個例子重新執行一次。

**安裝位置參考**

- `~\.agents\skills\mobile-native\SKILL.md`

**官方來源**

未留存可核對的上游網址，不推測來源。

## 介面套件選擇

識別名稱：`pick-ui-library`　分類：設計

依明確元件需求選擇適合的現成工具。

```text
用 pick-ui-library 為這個有大量資料的表格比較合適套件，考慮繁體中文、鍵盤、虛擬捲動與維護成本，選一個最小方案。
```

**預期得到**

有需求依據的套件比較與選擇。

**使用條件與驗證範圍**

在指定的專案或檔案上使用；實際工具、框架與前置條件以本機 SKILL.md 及當次環境為準。這份文件未替每個例子重新執行一次。

**安裝位置參考**

- `~\.agents\skills\pick-ui-library\SKILL.md`

**官方來源**

未留存可核對的上游網址，不推測來源。

## 多版本 UI 原型

識別名稱：`prototype`　分類：設計

建立多個真正不同且可切換比較的介面方案。

```text
用 prototype 為這個新增交易面板做三個不同方案，放在同一個切換器內，使用相同真實範例資料方便比較。
```

**預期得到**

可直接切換比較的 UI 原型。

**使用條件與驗證範圍**

在指定的專案或檔案上使用；實際工具、框架與前置條件以本機 SKILL.md 及當次環境為準。這份文件未替每個例子重新執行一次。

**安裝位置參考**

- `~\.agents\skills\prototype\SKILL.md`

**官方來源**

未留存可核對的上游網址，不推測來源。

## 既有產品改版

識別名稱：`redesign-existing-projects`　分類：設計

先稽核既有介面，再提升風格與操作品質。

```text
用 redesign-existing-projects 改版這個既有首頁，保留資料、登入與功能，先列主要問題，再修改並測試原有流程。
```

**預期得到**

保留既有功能的介面改善。

**使用條件與驗證範圍**

在指定的專案或檔案上使用；實際工具、框架與前置條件以本機 SKILL.md 及當次環境為準。這份文件未替每個例子重新執行一次。

**安裝位置參考**

- `~\.agents\skills\redesign-existing-projects\SKILL.md`

**官方來源**

未留存可核對的上游網址，不推測來源。

## 動效品質審查

識別名稱：`review-animations`　分類：設計

從節奏、曲線、層級與可用性評估動畫。

```text
用 review-animations 審查這個彈出選單的動畫，指出不自然、拖慢操作或無法中斷的地方，附具體修正值。
```

**預期得到**

可操作的動效審查結果。

**使用條件與驗證範圍**

在指定的專案或檔案上使用；實際工具、框架與前置條件以本機 SKILL.md 及當次環境為準。這份文件未替每個例子重新執行一次。

**安裝位置參考**

- `~\.agents\skills\review-animations\SKILL.md`

**官方來源**

未留存可核對的上游網址，不推測來源。

## HTML 簡報

識別名稱：`slides`　分類：設計

用 HTML、圖表與內容結構製作簡報。

```text
用 slides 把這份研究整理成六頁繁體中文 HTML 簡報，每頁只有一個主張，圖表標示來源日期與單位。
```

**預期得到**

可在瀏覽器播放的簡報。

**使用條件與驗證範圍**

在指定的專案或檔案上使用；實際工具、框架與前置條件以本機 SKILL.md 及當次環境為準。這份文件未替每個例子重新執行一次。

**安裝位置參考**

- `~\.agents\skills\slides\SKILL.md`

**官方來源**

未留存可核對的上游網址，不推測來源。

## Stitch 語意設計系統

識別名稱：`stitch-design-taste`　分類：設計

建立可供 Google Stitch 理解的設計規則文件。

```text
用 stitch-design-taste 替這個 App 建立 DESIGN.md，明確定義字級、色彩角色、元件與避免事項，讓後續畫面保持一致。
```

**預期得到**

可重用的 DESIGN.md 設計規格。

**使用條件與驗證範圍**

建立 Stitch 使用的設計規則；本機有技能不代表已連接 Google Stitch 帳號或服務。

**安裝位置參考**

- `~\.agents\skills\stitch-design-taste\SKILL.md`

**官方來源**

未留存可核對的上游網址，不推測來源。

## 元件與樣式實作

識別名稱：`ui-styling`　分類：設計

以可存取元件與樣式系統建立一致介面。

```text
用 ui-styling 實作這個設定對話框，保持鍵盤操作、焦點管理與錯誤訊息清楚，配合現有專案的元件套件。
```

**預期得到**

可存取的對話框與一致樣式。

**使用條件與驗證範圍**

在指定的專案或檔案上使用；實際工具、框架與前置條件以本機 SKILL.md 及當次環境為準。這份文件未替每個例子重新執行一次。

**安裝位置參考**

- `~\.agents\skills\ui-styling\SKILL.md`

**官方來源**

未留存可核對的上游網址，不推測來源。

## UI／UX 設計檢查

識別名稱：`ui-ux-pro-max`　分類：設計

依介面用途比較風格、色彩、字體與操作原則。

```text
用 ui-ux-pro-max 檢查這個工具頁的資訊層級與可存取性，優先處理對比、標籤、觸控目標與錯誤狀態。
```

**預期得到**

有優先序的 UI／UX 問題與修改。

**使用條件與驗證範圍**

2026-10-24 確認技能 2.15.0，73 個檔案與官方來源相符；12 領域與 22 stack 資料驗證通過。設計系統的 Enterprise Gateway 建議不符合內部儀表板，本次未採納或寫入 MASTER。

**安裝位置參考**

- `~\.agents\skills\ui-ux-pro-max\SKILL.md`

**官方來源**

https://github.com/nextlevelbuilder/ui-ux-pro-max-skill

## 現代 Swift 實作

識別名稱：`write-swift`　分類：工程

以清楚資料模型與並行安全原則撰寫 Swift。

```text
用 write-swift 審查這個 Swift 6 ViewModel 的非同步資料載入，避免資料競爭，說明隔離邊界並保持介面簡單。
```

**預期得到**

清楚且具並行安全性的 Swift 修改。

**使用條件與驗證範圍**

在指定的專案或檔案上使用；實際工具、框架與前置條件以本機 SKILL.md 及當次環境為準。這份文件未替每個例子重新執行一次。

**安裝位置參考**

- `~\.agents\skills\write-swift\SKILL.md`

**官方來源**

未留存可核對的上游網址，不推測來源。

## Matt｜技能路由

識別名稱：`mattpocock-skills:ask-matt`　分類：工程

依目前問題建議適合的 Matt Pocock 技能流程。

```text
執行 Matt Pocock 的 ask-matt：我有需求但還沒寫規格，請建議下一個最合適技能，說明理由，暫不改程式。
```

**預期得到**

一個適合當前階段的入口與下一步。

**使用條件與驗證範圍**

這是使用者明確點名的流程技能。工程流程使用前，先在目標專案執行 setup-matt-pocock-skills；本次沒有替任何專案執行初始設定。

**安裝位置參考**

- `~\.codex\plugins\cache\mattpocock\mattpocock-skills\1.3.2\skills\engineering\ask-matt\SKILL.md`

**官方來源**

https://github.com/mattpocock/skills

## Matt｜問題診斷

識別名稱：`mattpocock-skills:diagnosing-bugs`　分類：工程

以回饋迴圈、最小化與假說逐步找出難解錯誤。

```text
用 mattpocock-skills:diagnosing-bugs 調查這個偶發儲存失敗，建立能變紅的回饋，再最小化、驗證假說與加入回歸測試。
```

**預期得到**

根因證據、修正與回歸檢查。

**使用條件與驗證範圍**

可明確點名使用，也能供合適的工作流程呼叫。工程流程使用前，先在目標專案執行 setup-matt-pocock-skills；本次沒有替任何專案執行初始設定。

**安裝位置參考**

- `~\.codex\plugins\cache\mattpocock\mattpocock-skills\1.3.2\skills\engineering\diagnosing-bugs\SKILL.md`

**官方來源**

https://github.com/mattpocock/skills

## Matt｜需求訪談與文件

識別名稱：`mattpocock-skills:grill-with-docs`　分類：工程

透過訪談釐清設計，同時整理共用語彙與決策。

```text
執行 Matt Pocock 的 grill-with-docs，釐清這個股票研究工具的需求與例外情境，整理 GLOSSARY 與必要 ADR，確認後再實作。
```

**預期得到**

對齊的需求、共同語彙與決策紀錄。

**使用條件與驗證範圍**

這是使用者明確點名的流程技能。工程流程使用前，先在目標專案執行 setup-matt-pocock-skills；本次沒有替任何專案執行初始設定。

**安裝位置參考**

- `~\.codex\plugins\cache\mattpocock\mattpocock-skills\1.3.2\skills\engineering\grill-with-docs\SKILL.md`

**官方來源**

https://github.com/mattpocock/skills

## Matt｜議題分類

識別名稱：`mattpocock-skills:triage`　分類：工程

依專案設定將 issues 分流到適合的處理狀態。

```text
執行 Matt Pocock 的 triage，先讀取這個專案的 issue tracker 與 labels，檢查我指定的三個議題，先提出分類理由供我審查。
```

**預期得到**

議題分類、需要補問的資訊與建議標籤。

**使用條件與驗證範圍**

這是使用者明確點名的流程技能。工程流程使用前，先在目標專案執行 setup-matt-pocock-skills；本次沒有替任何專案執行初始設定。

**安裝位置參考**

- `~\.codex\plugins\cache\mattpocock\mattpocock-skills\1.3.2\skills\engineering\triage\SKILL.md`

**官方來源**

https://github.com/mattpocock/skills

## Matt｜架構改善候選

識別名稱：`mattpocock-skills:improve-codebase-architecture`　分類：工程

找出模組可以變深、介面可以變簡單的位置。

```text
執行 Matt Pocock 的 improve-codebase-architecture，調查這個專案的模組邊界，提供 HTML 候選報告，讓我選一個再深入設計。
```

**預期得到**

架構改善候選與可閱讀的 HTML 報告。

**使用條件與驗證範圍**

這是使用者明確點名的流程技能。工程流程使用前，先在目標專案執行 setup-matt-pocock-skills；本次沒有替任何專案執行初始設定。

**安裝位置參考**

- `~\.codex\plugins\cache\mattpocock\mattpocock-skills\1.3.2\skills\engineering\improve-codebase-architecture\SKILL.md`

**官方來源**

https://github.com/mattpocock/skills

## Matt｜專案初次設定

識別名稱：`mattpocock-skills:setup-matt-pocock-skills`　分類：工程

設定 issue tracker、triage labels 與領域文件布局。

```text
在我指定的專案執行 setup-matt-pocock-skills。先檢查既有設定，依序讓我選 issue tracker 與 labels，再展示要寫入的內容供確認。
```

**預期得到**

專案的 docs/agents 設定與既有代理規則更新。

**使用條件與驗證範圍**

這是使用者明確點名的流程技能。工程流程使用前，先在目標專案執行 setup-matt-pocock-skills；本次沒有替任何專案執行初始設定。

**安裝位置參考**

- `~\.codex\plugins\cache\mattpocock\mattpocock-skills\1.3.2\skills\engineering\setup-matt-pocock-skills\SKILL.md`

**官方來源**

https://github.com/mattpocock/skills

## Matt｜TDD 垂直切片

識別名稱：`mattpocock-skills:tdd`　分類：工程

以一次一條行為的 red-green-refactor 引導實作。

```text
用 mattpocock-skills:tdd 實作這個計算功能，先釐清對外行為，逐條建立失敗測試、最小實作與重構。
```

**預期得到**

每個切片均可驗證的行為與測試。

**使用條件與驗證範圍**

可明確點名使用，也能供合適的工作流程呼叫。工程流程使用前，先在目標專案執行 setup-matt-pocock-skills；本次沒有替任何專案執行初始設定。

**安裝位置參考**

- `~\.codex\plugins\cache\mattpocock\mattpocock-skills\1.3.2\skills\engineering\tdd\SKILL.md`

**官方來源**

https://github.com/mattpocock/skills

## Matt｜對話轉規格

識別名稱：`mattpocock-skills:to-spec`　分類：工程

將已討論的需求整理為可追蹤的規格。

```text
執行 Matt Pocock 的 to-spec，將我們已對齊的需求整理成規格，沿用專案設定的 issue tracker，不重新進行整套訪談。
```

**預期得到**

行為、驗收與模組邊界清楚的規格。

**使用條件與驗證範圍**

這是使用者明確點名的流程技能。工程流程使用前，先在目標專案執行 setup-matt-pocock-skills；本次沒有替任何專案執行初始設定。

**安裝位置參考**

- `~\.codex\plugins\cache\mattpocock\mattpocock-skills\1.3.2\skills\engineering\to-spec\SKILL.md`

**官方來源**

https://github.com/mattpocock/skills

## Matt｜規格轉任務

識別名稱：`mattpocock-skills:to-tickets`　分類：工程

將規格切成端到端任務，標示阻擋依賴。

```text
執行 Matt Pocock 的 to-tickets，將這份規格拆成 tracer-bullet 任務，逐項列輸出、驗收與 blocking 關係，沿用專案的工作追蹤設定。
```

**預期得到**

可依賴順序執行的任務圖。

**使用條件與驗證範圍**

這是使用者明確點名的流程技能。工程流程使用前，先在目標專案執行 setup-matt-pocock-skills；本次沒有替任何專案執行初始設定。

**安裝位置參考**

- `~\.codex\plugins\cache\mattpocock\mattpocock-skills\1.3.2\skills\engineering\to-tickets\SKILL.md`

**官方來源**

https://github.com/mattpocock/skills

## Matt｜大型工作導航

識別名稱：`mattpocock-skills:wayfinder`　分類：工程

將跨多次對話的工作整理成需要逐步解決的決策。

```text
執行 Matt Pocock 的 wayfinder，規劃這次大型資料遷移，先建立決策地圖與阻擋關係，再逐一解決，不一次假設所有問題已有答案。
```

**預期得到**

跨階段工作的決策地圖。

**使用條件與驗證範圍**

這是使用者明確點名的流程技能。工程流程使用前，先在目標專案執行 setup-matt-pocock-skills；本次沒有替任何專案執行初始設定。

**安裝位置參考**

- `~\.codex\plugins\cache\mattpocock\mattpocock-skills\1.3.2\skills\engineering\wayfinder\SKILL.md`

**官方來源**

https://github.com/mattpocock/skills

## Matt｜實作一項工作

識別名稱：`mattpocock-skills:implement`　分類：工程

依規格或任務實作，搭配測試與完成前審查。

```text
執行 Matt Pocock 的 implement，完成我指定的任務，依事先約定的介面做 TDD，完成後審查與驗證再提交。
```

**預期得到**

可驗證、與任務對應的程式修改。

**使用條件與驗證範圍**

這是使用者明確點名的流程技能。工程流程使用前，先在目標專案執行 setup-matt-pocock-skills；本次沒有替任何專案執行初始設定。

**安裝位置參考**

- `~\.codex\plugins\cache\mattpocock\mattpocock-skills\1.3.2\skills\engineering\implement\SKILL.md`

**官方來源**

https://github.com/mattpocock/skills

## Matt｜整份規格實作

識別名稱：`mattpocock-skills:implement-spec`　分類：工程

在整合分支依任務依賴安排實作者並完成整份規格。

```text
執行 Matt Pocock 的 implement-spec，依這份已確認規格的任務圖實作，使用同一整合分支並安排獨立任務，最後整合與審查。
```

**預期得到**

依任務圖完成的整體功能與整合驗證。

**使用條件與驗證範圍**

這是使用者明確點名的流程技能。工程流程使用前，先在目標專案執行 setup-matt-pocock-skills；本次沒有替任何專案執行初始設定。

**安裝位置參考**

- `~\.codex\plugins\cache\mattpocock\mattpocock-skills\1.3.2\skills\engineering\implement-spec\SKILL.md`

**官方來源**

https://github.com/mattpocock/skills

## Matt｜設計問題原型

識別名稱：`mattpocock-skills:prototype`　分類：工程

用可丟棄的原型回答狀態、邏輯或 UI 設計問題。

```text
用 mattpocock-skills:prototype 驗證「有訊號、無訊號、資料失敗」三種狀態是否容易理解，先做單頁 HTML 原型，不連正式後端。
```

**預期得到**

用來回答特定問題的可操作原型。

**使用條件與驗證範圍**

可明確點名使用，也能供合適的工作流程呼叫。工程流程使用前，先在目標專案執行 setup-matt-pocock-skills；本次沒有替任何專案執行初始設定。

**安裝位置參考**

- `~\.codex\plugins\cache\mattpocock\mattpocock-skills\1.3.2\skills\engineering\prototype\SKILL.md`

**官方來源**

https://github.com/mattpocock/skills

## Matt｜一手來源研究

識別名稱：`mattpocock-skills:research`　分類：工程

研究技術或領域問題並把來源保存到專案文件。

```text
用 mattpocock-skills:research 查清這個 SDK 的重試與限流規則，以官方文件為主，將結論、連結與尚未確定之處存成專案 Markdown。
```

**預期得到**

有引用來源的研究文件。

**使用條件與驗證範圍**

可明確點名使用，也能供合適的工作流程呼叫。工程流程使用前，先在目標專案執行 setup-matt-pocock-skills；本次沒有替任何專案執行初始設定。

**安裝位置參考**

- `~\.codex\plugins\cache\mattpocock\mattpocock-skills\1.3.2\skills\engineering\research\SKILL.md`

**官方來源**

https://github.com/mattpocock/skills

## Matt｜領域語彙建模

識別名稱：`mattpocock-skills:domain-modeling`　分類：工程

釐清領域概念、邊界與詞彙並同步文件。

```text
用 mattpocock-skills:domain-modeling 釐清這個系統的候選、訊號與可執行三個名詞，對照真實例外更新 GLOSSARY，避免用同一詞指不同狀態。
```

**預期得到**

一致的領域詞彙與邊界。

**使用條件與驗證範圍**

可明確點名使用，也能供合適的工作流程呼叫。工程流程使用前，先在目標專案執行 setup-matt-pocock-skills；本次沒有替任何專案執行初始設定。

**安裝位置參考**

- `~\.codex\plugins\cache\mattpocock\mattpocock-skills\1.3.2\skills\engineering\domain-modeling\SKILL.md`

**官方來源**

https://github.com/mattpocock/skills

## Matt｜深模組設計

識別名稱：`mattpocock-skills:codebase-design`　分類：工程

以簡單介面包住較完整的行為，找出可測試接縫。

```text
用 mattpocock-skills:codebase-design 檢查掃描結果讀取模組，讓日期、來源與錯誤驗證集中在清楚介面後方，先比較兩個設計。
```

**預期得到**

有清楚接縫與取捨的模組設計。

**使用條件與驗證範圍**

可明確點名使用，也能供合適的工作流程呼叫。工程流程使用前，先在目標專案執行 setup-matt-pocock-skills；本次沒有替任何專案執行初始設定。

**安裝位置參考**

- `~\.codex\plugins\cache\mattpocock\mattpocock-skills\1.3.2\skills\engineering\codebase-design\SKILL.md`

**官方來源**

https://github.com/mattpocock/skills

## Matt｜標準與規格雙軸審查

識別名稱：`mattpocock-skills:code-review`　分類：工程

分別檢查程式標準與規格符合程度，整合兩軸發現。

```text
用 mattpocock-skills:code-review 審查相對 main 的差異，分開檢查專案標準與原始規格，列出可重現的問題與位置。
```

**預期得到**

標準軸、規格軸與整合後的審查結果。

**使用條件與驗證範圍**

可明確點名使用，也能供合適的工作流程呼叫。工程流程使用前，先在目標專案執行 setup-matt-pocock-skills；本次沒有替任何專案執行初始設定。

**安裝位置參考**

- `~\.codex\plugins\cache\mattpocock\mattpocock-skills\1.3.2\skills\engineering\code-review\SKILL.md`

**官方來源**

https://github.com/mattpocock/skills

## Matt｜PR 說明

識別名稱：`mattpocock-skills:pr`　分類：工程

用最小視覺、前後證據與合併風險描述改動。

```text
用 mattpocock-skills:pr 根據目前已驗證 diff 寫 PR 說明，包含問題、結果、前後證據與影響範圍，先產生草稿不要發送。
```

**預期得到**

可審查的 PR 標題與內容草稿。

**使用條件與驗證範圍**

可明確點名使用，也能供合適的工作流程呼叫。工程流程使用前，先在目標專案執行 setup-matt-pocock-skills；本次沒有替任何專案執行初始設定。

**安裝位置參考**

- `~\.codex\plugins\cache\mattpocock\mattpocock-skills\1.3.2\skills\engineering\pr\SKILL.md`

**官方來源**

https://github.com/mattpocock/skills

## Matt｜工作環境回顧

識別名稱：`mattpocock-skills:retro`　分類：工程

根據本次工作找出工具、規則及驗證環境的改善。

```text
執行 Matt Pocock 的 retro，回顧這次除錯遇到的阻礙，按嚴重度提出三個具體環境改善，不把單次失誤變成大量新規則。
```

**預期得到**

精簡且有根據的環境改善清單。

**使用條件與驗證範圍**

這是使用者明確點名的流程技能。工程流程使用前，先在目標專案執行 setup-matt-pocock-skills；本次沒有替任何專案執行初始設定。

**安裝位置參考**

- `~\.codex\plugins\cache\mattpocock\mattpocock-skills\1.3.2\skills\engineering\retro\SKILL.md`

**官方來源**

https://github.com/mattpocock/skills

## Matt｜人工步驟精靈

識別名稱：`mattpocock-skills:wizard`　分類：工程

為只有使用者能完成的設定建立互動式 bash 引導。

```text
用 mattpocock-skills:wizard 為我必須親自做的雲端授權步驟建立引導，先確認我有可用的 bash 環境，不把代理能完成的步驟推給我。
```

**預期得到**

包含人工必要步驟的 bash 精靈。

**使用條件與驗證範圍**

可明確點名使用，也能供合適的工作流程呼叫。工程流程使用前，先在目標專案執行 setup-matt-pocock-skills；本次沒有替任何專案執行初始設定。 產物是 bash 精靈，Windows 需先確認可用的 bash 環境。

**安裝位置參考**

- `~\.codex\plugins\cache\mattpocock\mattpocock-skills\1.3.2\skills\engineering\wizard\SKILL.md`

**官方來源**

https://github.com/mattpocock/skills

## Matt｜想法壓力測試

識別名稱：`mattpocock-skills:grill-me`　分類：工程

透過深入提問釐清非程式或尚未成熟的計畫。

```text
執行 Matt Pocock 的 grill-me，幫我檢查「每天整理一份產業研究摘要」這個計畫，先從目的、讀者與成功條件開始，逐步追問。
```

**預期得到**

釐清的目標、選項與未解決問題。

**使用條件與驗證範圍**

這是使用者明確點名的流程技能。工程流程使用前，先在目標專案執行 setup-matt-pocock-skills；本次沒有替任何專案執行初始設定。

**安裝位置參考**

- `~\.codex\plugins\cache\mattpocock\mattpocock-skills\1.3.2\skills\productivity\grill-me\SKILL.md`

**官方來源**

https://github.com/mattpocock/skills

## Matt｜可重用訪談方法

識別名稱：`mattpocock-skills:grilling`　分類：工程

針對計畫、決策或想法持續追問關鍵分支。

```text
用 mattpocock-skills:grilling 檢查我的資料備份方案，從復原需求、失敗情境與責任邊界逐項追問。
```

**預期得到**

逐步補齊的決策分支。

**使用條件與驗證範圍**

可明確點名使用，也能供合適的工作流程呼叫。工程流程使用前，先在目標專案執行 setup-matt-pocock-skills；本次沒有替任何專案執行初始設定。

**安裝位置參考**

- `~\.codex\plugins\cache\mattpocock\mattpocock-skills\1.3.2\skills\productivity\grilling\SKILL.md`

**官方來源**

https://github.com/mattpocock/skills

## Matt｜工作交接

識別名稱：`mattpocock-skills:handoff`　分類：工程

把目前對話壓縮成另一位代理能繼續工作的文件。

```text
執行 Matt Pocock 的 handoff，整理目前目標、已完成修改、驗證、未決問題與下一步，保留重要路徑，避免包含密碼。
```

**預期得到**

可供下一次對話繼續工作的交接文件。

**使用條件與驗證範圍**

這是使用者明確點名的流程技能。工程流程使用前，先在目標專案執行 setup-matt-pocock-skills；本次沒有替任何專案執行初始設定。

**安裝位置參考**

- `~\.codex\plugins\cache\mattpocock\mattpocock-skills\1.3.2\skills\productivity\handoff\SKILL.md`

**官方來源**

https://github.com/mattpocock/skills

## Matt｜分次教學

識別名稱：`mattpocock-skills:teach`　分類：工程

以目前目錄保存進度，分次教授概念或技能。

```text
執行 Matt Pocock 的 teach，教我讀懂 JSON API 回應，使用本機範例分小段練習並保存學習進度，不一次塞入太多概念。
```

**預期得到**

分段說明、練習與可延續的進度。

**使用條件與驗證範圍**

這是使用者明確點名的流程技能。工程流程使用前，先在目標專案執行 setup-matt-pocock-skills；本次沒有替任何專案執行初始設定。

**安裝位置參考**

- `~\.codex\plugins\cache\mattpocock\mattpocock-skills\1.3.2\skills\productivity\teach\SKILL.md`

**官方來源**

https://github.com/mattpocock/skills

## Matt｜決策問卷

識別名稱：`mattpocock-skills:to-questionnaire`　分類：工程

將無法單方決定的問題整理成給特定對象的問卷。

```text
執行 Matt Pocock 的 to-questionnaire，替這個報表需求整理給實際使用者的問卷。先釐清對象與需要做的決定，再形成可非同步回答的文件。
```

**預期得到**

有明確對象與決策目的的問卷。

**使用條件與驗證範圍**

這是使用者明確點名的流程技能。工程流程使用前，先在目標專案執行 setup-matt-pocock-skills；本次沒有替任何專案執行初始設定。

**安裝位置參考**

- `~\.codex\plugins\cache\mattpocock\mattpocock-skills\1.3.2\skills\productivity\to-questionnaire\SKILL.md`

**官方來源**

https://github.com/mattpocock/skills

## Matt｜重新說清楚

識別名稱：`mattpocock-skills:wait-what`　分類：工程

依目前背景與領域詞彙重新解釋不易理解的訊息。

```text
執行 Matt Pocock 的 wait-what，把你剛才對 MCP 與 skill 的說明改成簡單繁體中文，用一個本機例子說明差別。
```

**預期得到**

符合目前背景且容易理解的重新說明。

**使用條件與驗證範圍**

這是使用者明確點名的流程技能。工程流程使用前，先在目標專案執行 setup-matt-pocock-skills；本次沒有替任何專案執行初始設定。

**安裝位置參考**

- `~\.codex\plugins\cache\mattpocock\mattpocock-skills\1.3.2\skills\productivity\wait-what\SKILL.md`

**官方來源**

https://github.com/mattpocock/skills

## Matt｜代理文件寫作

識別名稱：`mattpocock-skills:writing-for-agents`　分類：工程

撰寫技能與代理規則，使指示清楚、可執行且不重複。

```text
用 mattpocock-skills:writing-for-agents 檢查這份 AGENTS.md，刪除重複與含糊指示，保留真正影響行為的規則，先提出 diff。
```

**預期得到**

簡潔且有作用的代理指示文件。

**使用條件與驗證範圍**

可明確點名使用，也能供合適的工作流程呼叫。工程流程使用前，先在目標專案執行 setup-matt-pocock-skills；本次沒有替任何專案執行初始設定。

**安裝位置參考**

- `~\.codex\plugins\cache\mattpocock\mattpocock-skills\1.3.2\skills\productivity\writing-for-agents\SKILL.md`

**官方來源**

https://github.com/mattpocock/skills

## Hindsight 長期記憶指南

識別名稱：`hindsight-docs`　分類：工具

查閱本機 Hindsight 的記憶儲存、回想與設定方式。

```text
使用 hindsight-docs 說明本機 Hindsight 的 retain、recall 與 reflect，先確認服務與記憶庫。請使用虛構資料示範，不匯入我的其他對話。
```

**預期得到**

記憶 API 操作方式、前置條件與可追溯的測試結果。

**使用條件與驗證範圍**

安裝紀錄：36 個 MCP 工具，記憶儲存、回想與重啟保留實測通過。服務與 Ollama 需啟動；沒有自動匯入其他對話。

**安裝位置參考**

- `~\.codex\skills\hindsight-docs\SKILL.md`

**官方來源**

https://github.com/vectorize-io/hindsight

## GenOffice 文件與試算表

識別名稱：`genoffice`　分類：工具

用本機 GenOffice 建立、轉換與檢查 Office 文件。

```text
使用 genoffice 將我提供的會議摘要製成 Word 文件，先整理大綱，再建立、檢查並渲染預覽，回報輸出路徑。
```

**預期得到**

可編輯文件、格式檢查與本機渲染預覽。

**使用條件與驗證範圍**

安裝紀錄：技能 2.67.1、32 個 MCP 工具；合成 DOCX 建立、檢查與渲染通過。AI 供應者金鑰未設定。

**安裝位置參考**

- `~\.codex\skills\genoffice\SKILL.md`

**官方來源**

https://github.com/genspark-ai/genoffice

## prompts.chat 提示詞搜尋

識別名稱：`prompt-lookup`　分類：工具

搜尋並取得提示詞範本，再依你的需求改寫。

```text
使用 prompt-lookup 搜尋 code review 的提示詞，保留來源與作者，挑一個改成繁體中文 CSV 程式審查提示詞。本次不要儲存到雲端。
```

**預期得到**

提示詞原始來源與依情境改寫的範本。

**使用條件與驗證範圍**

CLI 0.1.1、MCP 1.0.0（10 個工具），搜尋與取得範本通過。未設定雲端寫入與 AI 改寫授權，未安裝完整自架網站。提示詞網站本身不會替你執行程式審查。

**安裝位置參考**

- `~\.codex\skills\prompt-lookup\SKILL.md`

**官方來源**

https://github.com/f/prompts.chat

## prompts.chat 技能探索

識別名稱：`skill-lookup`　分類：工具

從技能目錄尋找、取得並比較可重用的 Agent Skills。

```text
使用 skill-lookup 搜尋適合檢查 Python 專案的技能，比較適用範圍、安裝來源與前置條件。本次只列出候選，不安裝。
```

**預期得到**

技能候選清單與來源，不把搜尋結果當成已安裝。

**使用條件與驗證範圍**

CLI 0.1.1、MCP 1.0.0（10 個工具），搜尋與取得範本通過。未設定雲端寫入與 AI 改寫授權，未安裝完整自架網站。提示詞網站本身不會替你執行程式審查。

**安裝位置參考**

- `~\.codex\skills\skill-lookup\SKILL.md`

**官方來源**

https://github.com/f/prompts.chat

## CrewAI 專案起步

識別名稱：`getting-started`　分類：工程

選擇 Agent、Crew 或 Flow 架構並建立最小專案。

```text
使用 getting-started 建立最小 CrewAI Flow：兩位代理分工整理客服問題與撰寫繁體中文回覆，沿用既有本機 Ollama，不新增模型。
```

**預期得到**

可執行的 CrewAI 專案、環境設定與最小驗證。

**使用條件與驗證範圍**

CrewAI 1.15.28 的官方技能；使用時核對 API 與專案相依版本。雲端部署／呼叫需要相對應的帳號、端點與授權，這次安裝沒有替你設定。

**安裝位置參考**

- `~\.codex\skills\getting-started\SKILL.md`

**官方來源**

https://github.com/crewAIInc/skills

## CrewAI 代理設計

識別名稱：`design-agent`　分類：工程

定義代理的角色、目標、模型、工具與執行限制。

```text
使用 design-agent 為客服分類與回覆各設計一個代理，明確寫出角色、目標、模型與停止條件，先不連接外部服務。
```

**預期得到**

可檢查的代理設定與分工。

**使用條件與驗證範圍**

CrewAI 1.15.28 的官方技能；使用時核對 API 與專案相依版本。雲端部署／呼叫需要相對應的帳號、端點與授權，這次安裝沒有替你設定。

**安裝位置參考**

- `~\.codex\skills\design-agent\SKILL.md`

**官方來源**

https://github.com/crewAIInc/skills

## CrewAI 任務設計

識別名稱：`design-task`　分類：工程

設計任務依賴、輸入、預期產物與結構化輸出。

```text
使用 design-task 將客服分析與回覆拆成兩個有前後依賴的任務，定義輸入、expected_output 與結構化結果。
```

**預期得到**

任務設定、依賴關係與輸出契約。

**使用條件與驗證範圍**

CrewAI 1.15.28 的官方技能；使用時核對 API 與專案相依版本。雲端部署／呼叫需要相對應的帳號、端點與授權，這次安裝沒有替你設定。

**安裝位置參考**

- `~\.codex\skills\design-task\SKILL.md`

**官方來源**

https://github.com/crewAIInc/skills

## CrewAI 官方文件查詢

識別名稱：`ask-docs`　分類：工程

針對 CrewAI API 與設定查閱官方文件。

```text
使用 ask-docs 查詢 CrewAI Flow 如何保存與恢復狀態，附官方來源及與本機安裝版本的差異。
```

**預期得到**

有來源依據的 API 說明與版本注意事項。

**使用條件與驗證範圍**

CrewAI 1.15.28 的官方技能；使用時核對 API 與專案相依版本。雲端部署／呼叫需要相對應的帳號、端點與授權，這次安裝沒有替你設定。

**安裝位置參考**

- `~\.codex\skills\ask-docs\SKILL.md`

**官方來源**

https://github.com/crewAIInc/skills

## CrewAI API 版本核對

識別名稱：`check-crewai-api`　分類：工程

核對現行 CrewAI API，避免沿用舊版參數與匯入路徑。

```text
使用 check-crewai-api 核對這個 CrewAI 專案的 imports、LLM model 字串、kickoff 與 CrewOutput，用目前已安裝版本驗證。
```

**預期得到**

版本相符的 API 檢查與必要修改清單。

**使用條件與驗證範圍**

CrewAI 1.15.28 的官方技能；使用時核對 API 與專案相依版本。雲端部署／呼叫需要相對應的帳號、端點與授權，這次安裝沒有替你設定。

**安裝位置參考**

- `~\.codex\skills\check-crewai-api\SKILL.md`

**官方來源**

https://github.com/crewAIInc/skills

## CrewAI Flow 狀態流程

識別名稱：`build-flow`　分類：工程

建立具有型別狀態、路由與持久化的工作流程。

```text
使用 build-flow 將客服任務串成 Flow：接收問題、分類、撰寫回覆；列出狀態欄位與每一步的輸入輸出。
```

**預期得到**

可執行 Flow 與狀態轉移說明。

**使用條件與驗證範圍**

CrewAI 1.15.28 的官方技能；使用時核對 API 與專案相依版本。雲端部署／呼叫需要相對應的帳號、端點與授權，這次安裝沒有替你設定。

**安裝位置參考**

- `~\.codex\skills\build-flow\SKILL.md`

**官方來源**

https://github.com/crewAIInc/skills

## CrewAI 工具與 MCP

識別名稱：`connect-tools-and-mcp`　分類：工程

讓 CrewAI 代理透過工具與 MCP 使用明確授權的能力。

```text
使用 connect-tools-and-mcp 設計一個唯讀本機工具，讓代理讀取指定測試資料夾的 CSV；先定義 args_schema、路徑範圍與錯誤處理。
```

**預期得到**

工具介面、範圍與驗證方式。

**使用條件與驗證範圍**

CrewAI 1.15.28 的官方技能；使用時核對 API 與專案相依版本。雲端部署／呼叫需要相對應的帳號、端點與授權，這次安裝沒有替你設定。

**安裝位置參考**

- `~\.codex\skills\connect-tools-and-mcp\SKILL.md`

**官方來源**

https://github.com/crewAIInc/skills

## CrewAI 離線測試

識別名稱：`test-crewai-project`　分類：工程

使用 stub LLM 測試代理、工具與 Flow，不消耗模型額度。

```text
使用 test-crewai-project 針對這個客服 Flow 建立離線測試，以 stub LLM 驗證兩個任務的順序與輸出，不呼叫真實模型。
```

**預期得到**

可重複執行的離線 pytest 驗證。

**使用條件與驗證範圍**

CrewAI 1.15.28 的官方技能；使用時核對 API 與專案相依版本。雲端部署／呼叫需要相對應的帳號、端點與授權，這次安裝沒有替你設定。

**安裝位置參考**

- `~\.codex\skills\test-crewai-project\SKILL.md`

**官方來源**

https://github.com/crewAIInc/skills

## CrewAI AMP 部署準備

識別名稱：`deploy-to-amp`　分類：工程

檢查專案是否符合 CrewAI AMP 的打包與部署需求。

```text
使用 deploy-to-amp 檢查專案結構、uv.lock 與入口，完成本機部署前驗證並列出缺少設定。本次不要登入或上傳雲端。
```

**預期得到**

具體的部署前檢查結果；不把本機驗證當成上線。

**使用條件與驗證範圍**

CrewAI 1.15.28 的官方技能；使用時核對 API 與專案相依版本。雲端部署／呼叫需要相對應的帳號、端點與授權，這次安裝沒有替你設定。

**安裝位置參考**

- `~\.codex\skills\deploy-to-amp\SKILL.md`

**官方來源**

https://github.com/crewAIInc/skills

## 呼叫已部署 CrewAI

識別名稱：`call-deployed-crew`　分類：工程

透過 HTTP 呼叫已部署的 Crew 或 Flow 並查詢結果。

```text
使用 call-deployed-crew 依我提供的部署文件整理 inputs、kickoff 與狀態輪詢範例。尚未提供部署網址與授權時，先用佔位值說明，不送出請求。
```

**預期得到**

清楚區分示例與真實呼叫的 HTTP 操作說明。

**使用條件與驗證範圍**

CrewAI 1.15.28 的官方技能；使用時核對 API 與專案相依版本。雲端部署／呼叫需要相對應的帳號、端點與授權，這次安裝沒有替你設定。

**安裝位置參考**

- `~\.codex\skills\call-deployed-crew\SKILL.md`

**官方來源**

https://github.com/crewAIInc/skills

## Graphify 程式碼關係圖

識別名稱：`graphify`　分類：圖表

將程式碼建成可查詢的函式、依賴與流程關係圖。

```text
使用 graphify 分析 ~/OneDrive/Desktop/Stock/py files/stock_scanner.py，只處理程式碼；展示主要選股流程與函式呼叫，保留原始檔，不執行掃描器。
```

**預期得到**

有來源行號的互動關係圖、選股流程與靜態分析限制。

**使用條件與驗證範圍**

2026-10-27 更新至 0.9.96。AST 建圖、中英文查詢、2-hop path、HTML／Markdown 與 PowerShell 5.1 通過；GITGUI 只處理程式碼的靜態分析已完成，來源未變。MCP 元件已安裝但未登錄。 GITGUI 分析：196 份程式碼，2,758 節點、9,932 關係；未解析邊與框架動態綁定不等於程式缺陷。

**安裝位置參考**

- `~\.codex\skills\graphify\SKILL.md`

**官方來源**

https://github.com/Graphify-Labs/graphify

## Logo Design 標誌設計

識別名稱：`logo-design`　分類：設計

從品牌需求、標誌概念到 SVG 檢查與品牌套件。

```text
使用 logo-design 替「山嶼咖啡」設計 Logo，風格溫暖、簡潔、容易辨識。先提供三個黑白 SVG 概念與總覽，檢查 16px 小尺寸效果，再推薦方向；我選定後再做完整品牌套件。
```

**預期得到**

三個有測試結果的 Logo 概念；選定後再製作完整素材。

**使用條件與驗證範圍**

已安裝 1,432 份 SVG 參考；「山嶼咖啡」三款黑白 SVG 概念、兩輪稽核及桌面／手機展示已完成。推薦 B，尚未選定方向、製作完整品牌套件或進行商標檢索。

**安裝位置參考**

- `~\.codex\skills\logo-design\SKILL.md`

**官方來源**

https://github.com/kaankiziltug/logo-design-skill

## Orca 專案與工作區

識別名稱：`orca-cli`　分類：工具

管理 Orca 專案、Git worktree、終端機與開發流程。

```text
使用 orca-cli 檢查本機 Orca 狀態，列出 demo-stock-csv 專案與 csv-json-demo 工作區，開啟 stock_list.py 差異。先讀取版本相符的 CLI 指南；本次只查詢，不另外啟動代理。
```

**預期得到**

實際工作區、終端機與程式差異；本機 CSV → JSON 範例已有三項測試通過。

**使用條件與驗證範圍**

安裝紀錄：Orca 1.4.238，PowerShell 入口與版本對應指南通過；獨立 CSV → JSON 範例經 Orca 終端機實跑三項測試。需要開啟桌面程式。管理工作區的是 Orca，寫程式的是指定代理；示範沒有額外啟動代理。

**安裝位置參考**

- `~\.agents\skills\orca-cli\SKILL.md`

**官方來源**

https://github.com/stablyai/orca

## Hallmark 網頁設計

識別名稱：`hallmark`　分類：設計

為新網站選擇設計方向、排版與主題，並檢查成品畫面。

```text
使用 hallmark 設計一個新的繁體中文咖啡店活動頁，先選擇適合的視覺方向，再依技能流程完成實作與瀏覽器檢查。既有網站先不要修改。
```

**預期得到**

有設計依據的頁面、檢查紀錄與桌面／手機截圖；完整設計需依技能執行。

**使用條件與驗證範圍**

安裝紀錄：2.0.0、48 主題、755 筆圖片目錄。官方檢查、主題抽選、合成元件渲染與按鈕測試通過；不是完整商業網站成品，亦未替既有網站安裝 hooks。完整新頁面設計需依技能的設計與審查流程。

**安裝位置參考**

- `~\.agents\skills\hallmark\SKILL.md`

**官方來源**

https://github.com/nutlope/hallmark

## shadcn 元件與專案

識別名稱：`shadcn`　分類：設計

在 React 專案加入、查詢及組合 shadcn/ui 元件。

```text
使用 shadcn 說明 ~/ShadcnUI/demo 的表單、Dialog 與 Tabs，先確認 components.json 與現有元件，再提出一個沿用既有風格的修改範例。
```

**預期得到**

符合目前專案設定的元件用法；既有本機展示可測試表單、對話框、頁籤與深色模式。

**使用條件與驗證範圍**

安裝紀錄：CLI 4.22.1 與 10 個官方元件；獨立 React／Vite 展示的建置、lint、表單、Dialog、Tabs 與深色模式通過。需要元件專案；本機展示需啟動，沒有部署到網路。

**安裝位置參考**

- `~\.agents\skills\shadcn\SKILL.md`

**官方來源**

https://github.com/shadcn-ui/ui

## Vercel 部署

識別名稱：`deploy-to-vercel`　分類：工程

將專案部署到 Vercel，並區分預覽與正式環境。

```text
使用 deploy-to-vercel 檢查這個專案的部署需求、建置命令、輸出目錄與必要環境變數，完成本機檢查；本次先不要上傳或建立部署。
```

**預期得到**

可審查的部署前檢查與缺少設定；只有實際部署並驗證網址後才能宣稱上線。

**使用條件與驗證範圍**

安裝技能不等於已登入或部署。先確認專案與目標環境；實際部署後需驗證網址與功能，不能以本機建置宣稱上線。

**安裝位置參考**

- `~\.agents\skills\deploy-to-vercel\SKILL.md`

**官方來源**

https://github.com/vercel-labs/agent-skills

## Vercel Token CLI

識別名稱：`vercel-cli-with-tokens`　分類：工程

在已授權的環境中使用 Vercel CLI Token 進行管理。

```text
使用 vercel-cli-with-tokens 整理此專案所需的 Vercel CLI 操作，檢查是否已有必要設定；不得顯示或複製 Token 值，本次不登入、不上傳。
```

**預期得到**

以環境變數引用憑證的操作流程與設定缺口，不輸出金鑰內容。

**使用條件與驗證範圍**

Token 只透過環境變數引用；不輸出憑證值。安裝時未設定 Vercel Token 或登入雲端。

**安裝位置參考**

- `~\.agents\skills\vercel-cli-with-tokens\SKILL.md`

**官方來源**

https://github.com/vercel-labs/agent-skills

## React 元件組合模式

識別名稱：`vercel-composition-patterns`　分類：工程

改善大量布林屬性與重複分支，設計可組合的 React 元件。

```text
使用 vercel-composition-patterns 檢查這個 React 元件是否有過多 boolean props，先畫出介面，再給最小的 compound component 重構與相容性驗證。
```

**預期得到**

較清楚的元件 API、可組合結構與維持既有行為的檢查。

**使用條件與驗證範圍**

已安裝官方技能與參考資料，實際使用需核對目標專案版本。這次安裝沒有重構其他專案；需依指定檔案與功能再執行審查或修改。

**安裝位置參考**

- `~\.agents\skills\composition-patterns\SKILL.md`

**官方來源**

https://github.com/vercel-labs/agent-skills

## Vercel 效能與成本檢查

識別名稱：`vercel-optimize`　分類：工程

依專案設定、程式與已授權指標查找 Vercel 效能或成本問題。

```text
使用 vercel-optimize 只做這個專案的離線設定檢查，列出適用的效能與成本檢查項目；沒有正式環境指標時，不估算節省比例，也不呼叫雲端。
```

**預期得到**

有依據的本機檢查與下一步所需指標；Hobby 與 Pro 限制分開列出。

**使用條件與驗證範圍**

離線 Hobby／Pro gate 與 19 個官方測試通過；未收集正式環境 metrics，也未證明實際成本下降。

**安裝位置參考**

- `~\.agents\skills\vercel-optimize\SKILL.md`

**官方來源**

https://github.com/vercel-labs/agent-skills

## React／Next.js 效能

識別名稱：`vercel-react-best-practices`　分類：工程

檢查 React 與 Next.js 的資料讀取、渲染與載入效能。

```text
使用 vercel-react-best-practices 檢查這個 React／Next.js 頁面的 request waterfall、bundle 與重複渲染，依影響排序，先修一個可量測的問題。
```

**預期得到**

有程式位置與量測方式的改善建議，修改後驗證既有功能。

**使用條件與驗證範圍**

已安裝官方技能與參考資料，實際使用需核對目標專案版本。這次安裝沒有重構其他專案；需依指定檔案與功能再執行審查或修改。

**安裝位置參考**

- `~\.agents\skills\react-best-practices\SKILL.md`

**官方來源**

https://github.com/vercel-labs/agent-skills

## React Native／Expo 實務

識別名稱：`vercel-react-native-skills`　分類：工程

改善手機應用的列表、動畫、元件與原生整合。

```text
使用 vercel-react-native-skills 檢查這個 Expo 股票自選清單的列表渲染與互動，先核對實際相依版本，提出最小且可驗證的改善。
```

**預期得到**

符合現有 React Native／Expo 專案的改善，不把 Web API 套入原生環境。

**使用條件與驗證範圍**

已安裝官方技能與參考資料，實際使用需核對目標專案版本。這次安裝沒有重構其他專案；需依指定檔案與功能再執行審查或修改。

**安裝位置參考**

- `~\.agents\skills\react-native-skills\SKILL.md`

**官方來源**

https://github.com/vercel-labs/agent-skills

## React 畫面轉場

識別名稱：`vercel-react-view-transitions`　分類：設計

依 React 支援狀態加入 View Transition 與合適的頁面動態。

```text
使用 vercel-react-view-transitions 先確認專案的 React 版本與瀏覽器支援，再為清單切換詳情設計轉場，保留 reduced-motion 與不支援時的退路。
```

**預期得到**

版本相容的轉場設計、程式與動作偏好檢查；不先假設 API 已可用。

**使用條件與驗證範圍**

使用前先核對實際 React 版本、瀏覽器與 API 支援；不支援時提供退路，遵守 reduced-motion。

**安裝位置參考**

- `~\.agents\skills\react-view-transitions\SKILL.md`

**官方來源**

https://github.com/vercel-labs/agent-skills

## Web 介面準則審查

識別名稱：`web-design-guidelines`　分類：設計

依官方介面準則檢查可用性、無障礙與互動細節。

```text
使用 web-design-guidelines 審查我指定的頁面，先取得適用的準則，再列出含檔案位置、影響與修正方式的問題；本次先不改程式。
```

**預期得到**

有依據的介面問題清單；準則版本與實際檢查範圍清楚標記。

**使用條件與驗證範圍**

已安裝官方技能與參考資料，實際使用需核對目標專案版本。這次安裝沒有重構其他專案；需依指定檔案與功能再執行審查或修改。

**安裝位置參考**

- `~\.agents\skills\web-design-guidelines\SKILL.md`

**官方來源**

https://github.com/vercel-labs/agent-skills

## 技術文件文字審查

識別名稱：`writing-guidelines`　分類：工程

檢查文件的清楚程度、用語與表達一致性。

```text
使用 writing-guidelines 審查這份繁體中文安裝說明，保留命令與驗證事實，刪除空話，指出不清楚或過度宣稱的段落，再給修訂稿。
```

**預期得到**

精簡、可操作且不改變技術事實的修訂內容。

**使用條件與驗證範圍**

已安裝官方技能與參考資料，實際使用需核對目標專案版本。這次安裝沒有重構其他專案；需依指定檔案與功能再執行審查或修改。

**安裝位置參考**

- `~\.agents\skills\writing-guidelines\SKILL.md`

**官方來源**

https://github.com/vercel-labs/agent-skills

## Ponytail｜最小完整實作

識別名稱：`ponytail:ponytail`　分類：工程

在既有架構內完成最小且完整的程式修改。

```text
使用 $ponytail:ponytail 改善這個專案，先重用既有能力；只實作我指定的變更，驗證後列出結果與未確認範圍。
```

**預期得到**

最小可用變更與對應驗證。

**使用條件與驗證範圍**

Ponytail 5.3.3 原生外掛技能，使用命名空間 $ponytail:ponytail。216 個官方檔案比對、11 項官方測試與 5 項隔離 hook 檢查通過；個別專案的示例任務未全部執行。

**安裝位置參考**

- `~\.codex\plugins\cache\ponytail\ponytail\5.3.3\skills\ponytail\SKILL.md`

**官方來源**

https://github.com/DietrichGebert/ponytail

## Ponytail｜變更審查

識別名稱：`ponytail:ponytail-review`　分類：工程

審查差異的正確性、安全性、效能與必要性。

```text
使用 $ponytail:ponytail-review 審查目前分支相對 main 的差異，只列出有程式位置與重現條件的問題，不修改原始檔。
```

**預期得到**

依影響排序的審查問題與修正方向。

**使用條件與驗證範圍**

Ponytail 5.3.3 原生外掛技能，使用命名空間 $ponytail:ponytail-review。216 個官方檔案比對、11 項官方測試與 5 項隔離 hook 檢查通過；個別專案的示例任務未全部執行。

**安裝位置參考**

- `~\.codex\plugins\cache\ponytail\ponytail\5.3.3\skills\ponytail-review\SKILL.md`

**官方來源**

https://github.com/DietrichGebert/ponytail

## Ponytail｜全專案稽核

識別名稱：`ponytail:ponytail-audit`　分類：工程

檢查整個專案的缺陷、風險、效能與維護成本。

```text
使用 $ponytail:ponytail-audit 唯讀稽核這個專案，分別列出已確認問題、待驗證風險與可刪除的重複實作。
```

**預期得到**

全專案稽核報告，保留證據與限制。

**使用條件與驗證範圍**

Ponytail 5.3.3 原生外掛技能，使用命名空間 $ponytail:ponytail-audit。216 個官方檔案比對、11 項官方測試與 5 項隔離 hook 檢查通過；個別專案的示例任務未全部執行。

**安裝位置參考**

- `~\.codex\plugins\cache\ponytail\ponytail\5.3.3\skills\ponytail-audit\SKILL.md`

**官方來源**

https://github.com/DietrichGebert/ponytail

## Ponytail｜技術債清單

識別名稱：`ponytail:ponytail-debt`　分類：工程

整理 shortcut 與舊 ponytail 註解所記錄的延後工作。

```text
使用 $ponytail:ponytail-debt 列出這個專案的 shortcut 與 ponytail 註解，包含檔案位置與何時需要處理；不要修改程式。
```

**預期得到**

來源可追溯的技術債清單。

**使用條件與驗證範圍**

Ponytail 5.3.3 原生外掛技能，使用命名空間 $ponytail:ponytail-debt。216 個官方檔案比對、11 項官方測試與 5 項隔離 hook 檢查通過；個別專案的示例任務未全部執行。

**安裝位置參考**

- `~\.codex\plugins\cache\ponytail\ponytail\5.3.3\skills\ponytail-debt\SKILL.md`

**官方來源**

https://github.com/DietrichGebert/ponytail

## Ponytail｜基準節省說明

識別名稱：`ponytail:ponytail-gain`　分類：工程

查看 Ponytail 隨附基準的程式碼、成本與速度指標。

```text
使用 $ponytail:ponytail-gain 顯示基準結果，明確區分官方基準與我這個專案尚未實測的成效。
```

**預期得到**

基準數據與適用範圍；不是目前專案的自動量測。

**使用條件與驗證範圍**

Ponytail 5.3.3 原生外掛技能，使用命名空間 $ponytail:ponytail-gain。216 個官方檔案比對、11 項官方測試與 5 項隔離 hook 檢查通過；個別專案的示例任務未全部執行。

**安裝位置參考**

- `~\.codex\plugins\cache\ponytail\ponytail\5.3.3\skills\ponytail-gain\SKILL.md`

**官方來源**

https://github.com/DietrichGebert/ponytail

## Ponytail｜用法與模式

識別名稱：`ponytail:ponytail-help`　分類：工程

查看 lite、full、ultra 模式與各項技能用法。

```text
使用 $ponytail:ponytail-help，以繁體中文說明模式選擇，以及如何只審查、不修改檔案。
```

**預期得到**

可直接使用的指令與模式速查。

**使用條件與驗證範圍**

Ponytail 5.3.3 原生外掛技能，使用命名空間 $ponytail:ponytail-help。216 個官方檔案比對、11 項官方測試與 5 項隔離 hook 檢查通過；個別專案的示例任務未全部執行。

**安裝位置參考**

- `~\.codex\plugins\cache\ponytail\ponytail\5.3.3\skills\ponytail-help\SKILL.md`

**官方來源**

https://github.com/DietrichGebert/ponytail

## Answer me with HTML｜單頁圖解

識別名稱：`answer-me-with-html`　分類：圖表

用 Markdown 草稿產生可離線閱讀的 HTML 解說與圖表。

```text
使用 $answer-me-with-html，以繁體中文解釋 TCP 三向交握，產生一頁 HTML，附時序圖、旗標表與雙方的狀態轉換。
```

**預期得到**

一頁繁體中文圖解、來源依據與可分享的 HTML 檔案。

**使用條件與驗證範圍**

CLI 0.5.11，五個官方檔案雜湊相符。TCP 三向交握四面板範例已產生，嚴格文字檢查、離線載入、桌面／手機排版、深色模式與圖表展開通過。使用者可在頁面選主題、明暗與文字大小。

**安裝位置參考**

- `~\.codex\skills\answer-me-with-html\SKILL.md`

**官方來源**

https://github.com/QingYunA/answer-me-with-html

## Agent Desktop｜桌面操作

識別名稱：`agent-desktop`　分類：工具

透過無障礙語意樹操作自有桌面視窗。

```text
使用 $agent-desktop 操作 ~\AgentDesktop\Demo-Window.ps1 建立的獨立測試視窗，輸入測試文字、按 Verify，重新 snapshot 確認 Verified 結果；只操作此測試視窗，完成後關閉。
```

**預期得到**

視窗快照、填值與按鈕操作後的實際結果。

**使用條件與驗證範圍**

2026-11-07 收據：官方 native binary checksum 與技能來源相符，版本及 PowerShell 5.1 status 通過。實測 Windows UIA 填值、按鈕、重新快照確認與關閉自有視窗；其他應用和 headed 滑鼠／鍵盤模式未測。沒有新增 MCP。

**安裝位置參考**

- `~\.codex\skills\agent-desktop\SKILL.md`

**官方來源**

https://github.com/vercel-labs/agent-desktop

## Craft Anything｜程式證據分析

識別名稱：`craft-anything`　分類：工程

追查程式與套件的實際結構並保存證據。

```text
使用 $craft-anything 靜態分析 ~\CraftAnything\examples\add.wasm，展示 add 的函式簽章與 WAT，引用證據；不要執行目標，也不要重建程式。
```

**預期得到**

函式簽章、WAT、證據與可分享的分析報告。

**使用條件與驗證範圍**

2026-11-08 收據：官方 Windows portable 壓縮檔雜湊與兩個執行檔簽章相符，doctor 正常。獨立 MCP 的自有 WASM 靜態分析與 HTML 報告通過。全域 MCP 預設 core 30 工具；321 工具只在隔離 deep 測試程序列出。Codex 原生呼叫、AI 重建與完整桌面流程未測，GUI 仍在歡迎畫面。

**安裝位置參考**

- `~\.agents\skills\craft-anything\SKILL.md`

**官方來源**

https://github.com/storytold/craft-anything

## RuView｜快速開始

識別名稱：`ruview-quickstart`　分類：工具

從模擬資料開始熟悉 WiFi 感測。

```text
使用 $ruview-quickstart 檢查 ~\RuView 的既有 Docker 模擬環境，示範讀取 simulated 資料，不下載模型或接硬體。
```

**預期得到**

啟動步驟、模擬資料與來源標記。

**使用條件與驗證範圍**

2026-11-08 收據：Docker 固定映像摘要，僅綁定本機 8095／8096；HTTP 健康檢查、雙 WebSocket 模擬資料與停止後啟動通過。獨立 stdio MCP 22 工具驗證通過；Codex 原生連線待重新連接後測試。未接 ESP32／CSI 或 mmWave 硬體，不是人體或生理量測驗證。

**安裝位置參考**

- `~\.codex\skills\ruview-quickstart\SKILL.md`

**官方來源**

https://github.com/ruvnet/RuView

## RuView｜CLI 與 API

識別名稱：`ruview-cli-api`　分類：工具

查看感測服務與 API 的操作方式。

```text
使用 $ruview-cli-api 依本機使用說明，以 Get-RuViewDemo.ps1 讀取模擬資料；不要顯示 API token。
```

**預期得到**

帶 SYNTHETIC 標記的 API 結果與欄位解釋。

**使用條件與驗證範圍**

2026-11-08 收據：Docker 固定映像摘要，僅綁定本機 8095／8096；HTTP 健康檢查、雙 WebSocket 模擬資料與停止後啟動通過。獨立 stdio MCP 22 工具驗證通過；Codex 原生連線待重新連接後測試。未接 ESP32／CSI 或 mmWave 硬體，不是人體或生理量測驗證。

**安裝位置參考**

- `~\.codex\skills\ruview-cli-api\SKILL.md`

**官方來源**

https://github.com/ruvnet/RuView

## RuView｜感測應用

識別名稱：`ruview-applications`　分類：工具

了解存在偵測、活動與生理應用的前置條件。

```text
使用 $ruview-applications 說明本機模擬 presence 資料，區分演示欄位與需要真實硬體驗證的量測。
```

**預期得到**

應用流程、必要硬體與尚未驗證項目。

**使用條件與驗證範圍**

2026-11-08 收據：Docker 固定映像摘要，僅綁定本機 8095／8096；HTTP 健康檢查、雙 WebSocket 模擬資料與停止後啟動通過。獨立 stdio MCP 22 工具驗證通過；Codex 原生連線待重新連接後測試。未接 ESP32／CSI 或 mmWave 硬體，不是人體或生理量測驗證。

**安裝位置參考**

- `~\.codex\skills\ruview-applications\SKILL.md`

**官方來源**

https://github.com/ruvnet/RuView

## RuView｜設定

識別名稱：`ruview-configure`　分類：工程

整理感測來源與部署設定。

```text
使用 $ruview-configure 檢視本機 compose.yml 的非機密設定，說明 simulated 模式及本機連接埠；不要修改或顯示密鑰。
```

**預期得到**

現有設定與調整前應確認的條件。

**使用條件與驗證範圍**

2026-11-08 收據：Docker 固定映像摘要，僅綁定本機 8095／8096；HTTP 健康檢查、雙 WebSocket 模擬資料與停止後啟動通過。獨立 stdio MCP 22 工具驗證通過；Codex 原生連線待重新連接後測試。未接 ESP32／CSI 或 mmWave 硬體，不是人體或生理量測驗證。

**安裝位置參考**

- `~\.codex\skills\ruview-configure\SKILL.md`

**官方來源**

https://github.com/ruvnet/RuView

## RuView｜硬體準備

識別名稱：`ruview-hardware-setup`　分類：工程

整理 ESP32 CSI 硬體與韌體部署步驟。

```text
使用 $ruview-hardware-setup 整理 ESP32-S3 的準備清單與燒錄前檢查；本次只列計畫，不連接或燒錄硬體。
```

**預期得到**

有前置條件與驗證步驟的硬體準備清單。

**使用條件與驗證範圍**

2026-11-08 收據：Docker 固定映像摘要，僅綁定本機 8095／8096；HTTP 健康檢查、雙 WebSocket 模擬資料與停止後啟動通過。獨立 stdio MCP 22 工具驗證通過；Codex 原生連線待重新連接後測試。未接 ESP32／CSI 或 mmWave 硬體，不是人體或生理量測驗證。

**安裝位置參考**

- `~\.codex\skills\ruview-hardware-setup\SKILL.md`

**官方來源**

https://github.com/ruvnet/RuView

## RuView｜毫米波雷達

識別名稱：`ruview-mmwave`　分類：工程

了解 mmWave 模組的接線與感測方式。

```text
使用 $ruview-mmwave 比較 MR60BHA2 與 LD2410 的用途、接線前置條件與輸出限制；只做文件說明。
```

**預期得到**

模組比較與部署前需確認的條件。

**使用條件與驗證範圍**

2026-11-08 收據：Docker 固定映像摘要，僅綁定本機 8095／8096；HTTP 健康檢查、雙 WebSocket 模擬資料與停止後啟動通過。獨立 stdio MCP 22 工具驗證通過；Codex 原生連線待重新連接後測試。未接 ESP32／CSI 或 mmWave 硬體，不是人體或生理量測驗證。

**安裝位置參考**

- `~\.codex\skills\ruview-mmwave\SKILL.md`

**官方來源**

https://github.com/ruvnet/RuView

## RuView｜模型訓練

識別名稱：`ruview-model-training`　分類：工程

規劃感測模型訓練與資料驗證。

```text
使用 $ruview-model-training 整理從 CSI 訓練姿態模型所需資料、標註與驗證方法；不要下載資料或啟動訓練。
```

**預期得到**

資料需求、訓練流程與驗證計畫。

**使用條件與驗證範圍**

2026-11-08 收據：Docker 固定映像摘要，僅綁定本機 8095／8096；HTTP 健康檢查、雙 WebSocket 模擬資料與停止後啟動通過。獨立 stdio MCP 22 工具驗證通過；Codex 原生連線待重新連接後測試。未接 ESP32／CSI 或 mmWave 硬體，不是人體或生理量測驗證。

**安裝位置參考**

- `~\.codex\skills\ruview-model-training\SKILL.md`

**官方來源**

https://github.com/ruvnet/RuView

## RuView｜進階感測

識別名稱：`ruview-advanced-sensing`　分類：工程

了解多節點融合與進階感測。

```text
使用 $ruview-advanced-sensing 說明多節點感測的同步與融合條件，將文件能力和本機已驗證能力分開。
```

**預期得到**

進階流程、依賴與本機未驗證項目。

**使用條件與驗證範圍**

2026-11-08 收據：Docker 固定映像摘要，僅綁定本機 8095／8096；HTTP 健康檢查、雙 WebSocket 模擬資料與停止後啟動通過。獨立 stdio MCP 22 工具驗證通過；Codex 原生連線待重新連接後測試。未接 ESP32／CSI 或 mmWave 硬體，不是人體或生理量測驗證。

**安裝位置參考**

- `~\.codex\skills\ruview-advanced-sensing\SKILL.md`

**官方來源**

https://github.com/ruvnet/RuView

## RuView｜rvAgent 整合

識別名稱：`ruview-rvagent`　分類：工程

探索感測資料與 agent 流程整合。

```text
使用 $ruview-rvagent 提出只讀模擬資料的 agent 原型流程，不啟動外部服務或硬體動作。
```

**預期得到**

只讀原型設計、資料來源與執行限制。

**使用條件與驗證範圍**

2026-11-08 收據：Docker 固定映像摘要，僅綁定本機 8095／8096；HTTP 健康檢查、雙 WebSocket 模擬資料與停止後啟動通過。獨立 stdio MCP 22 工具驗證通過；Codex 原生連線待重新連接後測試。未接 ESP32／CSI 或 mmWave 硬體，不是人體或生理量測驗證。

**安裝位置參考**

- `~\.codex\skills\ruview-rvagent\SKILL.md`

**官方來源**

https://github.com/ruvnet/RuView

## RuView｜驗證

識別名稱：`ruview-verify`　分類：工程

核對安裝來源與分層驗證結果。

```text
使用 $ruview-verify 依既有安裝收據說明已驗證的 CLI、MCP 和模擬服務；不要宣稱已驗證真實人體量測。
```

**預期得到**

分開列出來源核對、軟體測試與硬體驗證缺口。

**使用條件與驗證範圍**

2026-11-08 收據：Docker 固定映像摘要，僅綁定本機 8095／8096；HTTP 健康檢查、雙 WebSocket 模擬資料與停止後啟動通過。獨立 stdio MCP 22 工具驗證通過；Codex 原生連線待重新連接後測試。未接 ESP32／CSI 或 mmWave 硬體，不是人體或生理量測驗證。

**安裝位置參考**

- `~\.codex\skills\ruview-verify\SKILL.md`

**官方來源**

https://github.com/ruvnet/RuView

## Scrapling｜網頁資料擷取

識別名稱：`scrapling-official`　分類：工具

將商品頁轉成可供 Excel 使用的結構化資料，並用 CSS selector 擷取指定欄位。

```text
使用 $scrapling-official 擷取 https://books.toscrape.com/ 首頁 20 本書的完整名稱、英鎊價格、評分與庫存狀態，匯出 UTF-8 BOM CSV 與 JSON，列出最便宜的五本；只抓首頁，不翻頁、不登入。請使用已安裝的 Scrapling Python 環境。
```

**預期得到**

20 筆書籍資料的 CSV、JSON、最便宜五本的整理與可追溯來源快照。

**使用條件與驗證範圍**

2026-11-08 安裝：0.5.1、65 個依賴相容，25 個技能檔及 63 個套件檔與官方來源相符。獨立 MCP 17 工具、HTTP 與瀏覽器擷取通過；Codex 原生 MCP 呼叫未測。本次另實際抓取公開書店練習站首頁 20 筆，PowerShell 5.1 執行與 CSV／JSON 匯出通過。未測登入、CAPTCHA、代理或大量爬取。

**安裝位置參考**

- `~\.codex\skills\scrapling-official\SKILL.md`

**官方來源**

https://github.com/D4Vinci/Scrapling

## Pake｜網站轉桌面程式

識別名稱：`pake`　分類：工具

把網站、單一 HTML 或靜態資料夾包成使用系統 WebView 的 Windows 桌面程式。

```text
使用 $pake 將已安裝技能 HTML 手冊複製到獨立輸入資料夾，只打包這份 HTML 成 Windows 桌面程式，使用 --json 並保留 EXE；列出 MSI／EXE 路徑，說明快照更新方式與已驗證範圍。
```

**預期得到**

技能手冊桌面版 EXE／MSI、操作步驟、重打包腳本與原生載入／Chrome 快照的分層驗證。

**使用條件與驗證範圍**

2026-11-09 安裝收據：CLI 3.18.0、官方技能 2.0.0。121 個套件檔與官方 npm 發佈檔相符，建置後仍一致。Windows x64 MSI／EXE 打包、原生 WebView2 視窗及按鈕互動通過；測試程式 1.0.0 未簽章。MSI 安裝／移除精靈、遠端網站登入與其他平台未測。沒有新增 MCP。 新增 SkillsGuideDemo 實例：原生載入已確認，原生互動未完成驗證；功能測試為相同 HTML 的 Chrome 驗證。兩個自建程式皆未簽章。此次文件更新不會同步已打包快照。

**安裝位置參考**

- `~\.codex\skills\pake\SKILL.md`

**官方來源**

https://github.com/tw93/Pake

## Impeccable 介面設計與檢查

識別名稱：`impeccable`　分類：設計

以設計指令檢查與改善介面，提供 critique、audit、polish 等工作流程及本機偵測器。

```text
$impeccable critique 檢查目前頁面的資訊層級與閱讀動線，先提出建議，不修改程式。
```

**預期得到**

具優先順序與依據的介面改善建議；需要修改時再明確指定範圍。

**使用條件與驗證範圍**

2026-12-05：技能與 CLI 4.13.2、引擎 0.1.36。62 條規則可讀，樣本偵測 2 項、乾淨對照 0 項。Codex hook 已安裝但使用者信任未驗證；模型驅動審查、URL 掃描及 live 模式未測。首次專案設定使用 $impeccable init。

**安裝位置參考**

- `~\.agents\skills\impeccable\SKILL.md`

**官方來源**

https://github.com/pbakaus/impeccable
