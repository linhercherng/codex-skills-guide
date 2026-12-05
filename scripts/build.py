"""Build portable JavaScript data and Markdown manuals from the public catalog."""
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parent.parent
data = json.loads((ROOT/'data/catalog.json').read_text(encoding='utf-8'))
assert len({s['name'] for s in data['skills']}) == len(data['skills'])
assert len({t['id'] for t in data['tools']}) == len(data['tools'])
js = json.dumps(data, ensure_ascii=False, separators=(',',':')).replace('<','\\u003c')
(ROOT/'data/catalog.js').write_text('window.GUIDE_DATA='+js+';\n', encoding='utf-8')

skills = ['# 技能使用手冊', '', f"更新日期：{data['date']}。共 {len(data['skills'])} 個技能。", '',
          '以下是使用提示詞與前置條件，不代表每個範例都已執行。~ 代表使用者家目錄。', '']
for s in data['skills']:
    skills += [f"## {s['title']}", '', f"識別名稱：`{s['name']}`　分類：{s['group']}", '', s['purpose'], '',
               '```text', s['prompt'], '```', '', '**預期得到**', '', s['outcome'], '',
               '**使用條件與驗證範圍**', '', s['note'], '', '**安裝位置參考**', '']
    skills += [f'- `{p}`' for p in s['installPaths']]
    skills += ['', '**官方來源**', '', s['source'] or '未留存可核對的上游網址，不推測來源。', '']
(ROOT/'docs/skills.md').write_text('\n'.join(skills), encoding='utf-8')
tools = ['# 工具與服務使用手冊', '', f"更新日期：{data['date']}。共 {len(data['tools'])} 項。", '',
         '本機網址指使用者自己的電腦；本網站沒有代管這些應用服務。各項版本與結果依其註明日期的安裝紀錄。', '']
for t in data['tools']:
    tools += [f"## {t['title']}", '', t['purpose'], '', '**使用情境**', '', t['scenario'], '',
              '```powershell', t['command'], '```', '', '**操作步驟**', '']
    tools += [f'{i}. {step}' for i, step in enumerate(t['steps'],1)] or ['未留存逐步紀錄，請參閱官方來源。']
    tools += ['', '**預期得到**', '', t['expected'], '', '**安裝與驗證紀錄**', '', t['observed'], '', '**安裝位置參考**', '']
    tools += [f"- {p['label']}：`{p['path']}`" for p in t['installPaths']]
    tools += ['', '**官方來源**', '', t['source'], '']
    if t.get('sourceCommit'): tools += [f"原始碼版本：`{t['sourceCommit']}`", '']
(ROOT/'docs/tools.md').write_text('\n'.join(tools), encoding='utf-8')
readme = f'''# Codex 技能與工具使用手冊

繁體中文的使用方式、提示詞、操作範例與官方來源。更新日期：{data['date']}。

**[開啟網頁版](https://linhercherng.github.io/codex-skills-guide/)**

- [{len(data['skills'])} 個技能](docs/skills.md)：依用途查找提示詞與使用條件。
- [{len(data['tools'])} 項工具與服務](docs/tools.md)：安裝位置參考、操作步驟及驗證範圍。
- [reveal.js 七頁簡報範例](examples/revealjs/)：逐步顯示、程式碼、Markdown 與講者備註。
- [Impeccable 對照樣本](examples/impeccable/)：刻意含有設計問題的 HTML 與簡單對照頁。
- [結構化公開目錄](data/catalog.json)。
- [發布與驗證紀錄](docs/verification.md)。

## 最近更新

- **ToolJet 3.21.101-ee-lts**：官方 Docker 本機體驗版。健康檢查與重啟保存通過，可顯示管理員表單；未建立帳號或驗證登入後編輯器。首次設定頁的 Object 錯誤已列入紀錄，AI／MCP 尚未設定。
- **Impeccable 4.13.2**：技能、CLI 與引擎已安裝。62 條規則可讀；問題樣本兩項、乾淨樣本零項。Codex 自動 hook 仍需使用者信任，模型審查與 live 未測。
- **Microsoft JARVIS／HuggingGPT Lite**：本機控制流程經模擬回覆驗證；雲端憑證與舊版 Hugging Face API 遷移未完成，不能視為真實推論已可用。
- **reveal.js 6.0.2**：七頁開發週會簡報已驗證基本操作與講者備註。內容為教學情境，未讀取或修改股票程式。

## 本機閱讀

下載專案後，可直接開啟 index.html。要使用講者視窗，請在專案根目錄啟動 HTTP 服務：

```sh
python -m http.server 8000 --bind 127.0.0.1
```

開啟 http://127.0.0.1:8000/ 。網站使用專案內的資源，不需要 API Key 或套件安裝。

## 維護文件

1. 修改公開的 `data/catalog.json`，保留每項的來源、日期與限制。
2. 執行 `python scripts/build.py` 產生 Markdown 與網站資料。
3. 執行 `python scripts/check.py` 檢查來源與範例連結、基本結構與敏感資料模式。
4. 推送 main，GitHub Pages 會發布專案根目錄。

## 公開範圍

文件依一次本機環境的安裝紀錄整理，並非官方支援承諾；版本與可用性可能改變。技能與 CLI 可能屬於同一產品，數量分開統計。

公開版使用通用家目錄與示意路徑，未包含私人設定、金鑰、環境檔、資料庫、原始股票程式、真實測試資料或桌面操作紀錄。揭露的範例只包含可分享的教學內容。完整技能原文不放入本專案，請依各項官方來源安裝。

工具卡片中的封裝腳本與本機端點是安裝紀錄的使用參考，不隨本文件提供，也不會替讀者安裝應用；請先依官方來源備妥自己的執行環境。

第三方內容與授權見 [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)。文件整理與驗證由 Codex 協助完成。
'''
(ROOT/'README.md').write_text(readme, encoding='utf-8')
print(f"Built {len(data['skills'])} skills and {len(data['tools'])} tools")
