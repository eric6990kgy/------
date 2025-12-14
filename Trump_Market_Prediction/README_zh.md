# 🦅 川普市場效應監測系統 (Trump Market Impact Monitor)

**即時分析政治言論與金融資產之間的關聯性。**

本應用程式旨在分析高知名度政治人物（特別是唐納·川普）的社群媒體貼文、演講和相關新聞如何影響各類金融市場。系統結合了即時金融數據與 AI 驅動的語意分析，提供具操作性的洞察資訊。

![應用程式截圖](https://via.placeholder.com/800x400?text=Trump+Market+Monitor+Dashboard)

## 🚀 核心功能

*   **Cyberpunk / 科幻風格儀表板**：完全沉浸式的高科技介面，採用霓虹配色與互動式元件。
*   **多資產追蹤**：監測以下資產的關聯性：
    *   S&P 500 指數 (`^GSPC`)
    *   比特幣 (`BTC-USD`)
    *   黃金 (`GC=F`)
    *   川普媒體科技集團 (`DJT`)
    *   美國 10 年期公債 (`^TNX`)
    *   原油 (`CL=F`)
    *   特斯拉 (`TSLA`)
*   **互動式時間軸**：將資產價格歷史走勢與關鍵政治事件疊加視覺化。
    *   🟢 **綠色標記**：正面情緒事件 (Positive)
    *   🔴 **紅色標記**：負面情緒事件 (Negative)
    *   🟡 **黃色標記**：中立事件 (Neutral)
*   **AI 語意掃描模組 (Semantic Scanner)**：
    *   輸入原始文本（如推特、Truth Social 貼文、新聞稿）。
    *   **GPT-4o 分析**：即時獲得情緒評分、市場訊號預測（看漲/看跌）以及受影響的資產識別。
    *   **模擬模式 (Simulation Mode)**：若 API 額度用盡或無法連線，系統將自動切換至關鍵字啟發式引擎，確保演示不中斷。

## 🛠️ 安裝指南

1.  **複製專案代碼 (Clone)**：
    ```bash
    git clone https://github.com/yourusername/trump-market-prediction.git
    cd trump-market-prediction
    ```

2.  **安裝依賴套件**：
    ```bash
    pip install -r requirements.txt
    ```

3.  **環境設定**：
    *   在專案根目錄建立 `.env` 檔案。
    *   加入您的 OpenAI API Key：
        ```env
        OPENAI_API_KEY=your-api-key-here
        ```
    *   *（注意：若未提供 API Key，應用程式將自動以 Demo/模擬模式運行）*

## 🖥️ 使用方法

執行 Streamlit 應用程式：

```bash
streamlit run app.py
```

開啟瀏覽器並前往 `http://localhost:8501`。

## 📂 專案結構

*   `app.py`: 主要應用程式入口與 UI 邏輯 (Streamlit)。
*   `analyzer.py`: AI 分析模組，處理 OpenAI API 呼叫與模擬模式邏輯。
*   `market.py`: 金融數據擷取工具，使用 `yfinance`。
*   `collector.py`: (原型) 用於爬取/收集社群媒體貼文的模組。
*   `README_zh.md`: 本說明文件。

## 🎨 設計系統

本應用程式使用客製化的 CSS 注入來實現「科技/科幻」美學：
*   **字體**：Orbitron (標題) & Roboto Mono (數據數據)。
*   **色調**：深海軍藍 (`#050510`)、霓虹青 (`#00f2ff`) 與 矩陣綠 (`#00ff41`)。
*   **元件**：發光邊框、磨砂玻璃卡片效果、以及高對比輸入框。

---
*免責聲明：本工具僅供教育與演示用途，不構成任何投資建議。*
