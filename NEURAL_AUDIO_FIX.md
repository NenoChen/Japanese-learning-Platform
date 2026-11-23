# 日々日本語｜自然日語 MP3 與語速修正

本修正版不包含任何既有音檔，避免 GitHub 網頁上傳大量 MP3。

## 修改
- `scripts/generate_audio.py`: gTTS 改為 Microsoft Edge Neural TTS 日文 NanamiNeural；用新版音檔識別碼，舊的 gTTS MP3 不會被重用。
- `scripts/audio-requirements.txt`: 安裝 edge-tts。
- `index.html`, `app.js`, `style.css`: 頁首全站語速 0.75x、0.85x、1x、1.25x、1.5x；文章播放和單字播放都使用此設定。
- `sw.js`: 更新 PWA 快取版本。

## 操作
1. 將本 ZIP 內所有檔案依原目錄覆蓋上傳到 GitHub 儲存庫根目錄；**不要上傳 audio/ 資料夾**。
2. GitHub → Actions → `Generate Japanese MP3 library` → Run workflow。
3. 等待綠勾。工作流程會產生新檔並更新 `audio/index.json`。
4. 重新開啟網站或關閉 PWA 後再開啟，確認頁首出現「🔊 語速」。
5. 播放文章和單字，測試 0.75x 和 1.25x。

注意：神經語音需要 GitHub Actions 執行期間能連線到 Microsoft 語音服務；服務可能變更、限流或失效。若工作流程失敗，不會自動退回機械式 gTTS。網頁若找不到新 MP3，仍會使用裝置內建朗讀作為備援。
