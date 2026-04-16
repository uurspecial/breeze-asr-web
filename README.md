# Breeze ASR Web

這是一個使用 Gradio 建立的 Breeze 語音對話範例應用，結合語音辨識、自動回覆與語音輸出。
![Breeze 語音助理介面](images/demo.png)
## 1. 系統使用模型

- **ASR 模型**：`MediaTek-Research/Breeze-ASR-25`
- **LLM 模型**：`llama3.1:70b`（透過 Ollama 進行對話）
- **TTS 語音輸出**：`gTTS`

## 2. 網頁使用方式

1. 打開瀏覽器後，進入 Gradio 所提供的本地 Web 介面。
2. 在「請錄音」區塊上傳或錄製語音檔案。
3. 按下 `發送` 按鈕。
4. 系統會將語音轉成文字，送到 Ollama LLM，並顯示對話紀錄。
5. 同時也會產生 AI 語音回覆並自動播放。
6. 可按 `標記` 按鈕，將對話資料存到 `flagged_data_dir`。

## 3. 安裝方式

1. 建議使用虛擬環境：

```bash
uv venv
source .venv/bin/activate
```

2. 安裝必要套件：

```bash
uv pip install gradio transformers ollama gtts
```

3. 開啟終端機，下載 `llama3.1:70b` 模型（注意：70B 模型需要較高的硬體規格）：
    ```bash
    ollama run llama3.1:70b
    ```   
    安裝完成後，可以開始以文字模式輸入問題來測試模型。輸入 /bye 即可退出。

4. 執行應用程式：

```bash
gradio app.py
```

> 若要直接使用 Python 執行，也可以輸入：
>
> ```bash
> python app.py
> ```

## 4. 注意事項

- 請先安裝並設定好 Ollama，才能讓 `llama3.1:70b` 正常回覆。
- `gTTS` 會生成 MP3 音檔，檔名格式為 `reply_<timestamp>.mp3`。
- 已標記的資料會存到 `flagged_data_dir`。