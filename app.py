import gradio as gr
from transformers import pipeline
import ollama
from gtts import gTTS 
import time
#1.載入模型
asr_model = pipeline(task="automatic-speech-recognition", 
                     model="MediaTek-Research/Breeze-ASR-25")

chat_history=[]
#2.ASR讀取音檔，轉成文字。LLM讀取文字，回傳回覆。
def breeze(音檔):
    text=asr_model(音檔) 
    #result格式 {"text": "這是一段辨識出來的文字"} key,value
    text=text["text"]

    a={'role': 'user', 'content': text} 
    chat_history.append(a)

    # 傳送訊息給 Ollama
    llm_response = ollama.chat(model='llama3.1:70b', messages=chat_history)

    # 從 Ollama 的回覆中，把純文字拿出來
    final_answer = llm_response['message']['content']

    b={'role': 'assistant', 'content': final_answer}
    chat_history.append(b)

    #TTS
    tts = gTTS(text=final_answer, lang='zh-TW')
    timestamp = int(time.time())
    audio_path = f"reply_{timestamp}.mp3"
    tts.save(audio_path)

    chatbot_list=[]
    for i in range(0,len(chat_history),2):
        user_msg=chat_history[i]['content']
        ai_msg=chat_history[i+1]['content']
        inner_list=[user_msg,ai_msg]
        chatbot_list.append(inner_list)

    log=""
    for msg in chat_history:
        role_name="使用者" if msg['role']=='user' else "助理"
        log+=f"{role_name}: {msg['content']}\n"

    return chat_history,log ,audio_path

custom_css = """
/* my_chatbot*/
/* 1. 讓 Chatbot 最外層透明 */
#my_chatbot { 
    background-color: transparent !important; 
    border: none !important; 
    box-shadow: none !important; 
}

/* 2. 讓內部的包裹層也透明 */
#my_chatbot .wrap { 
    background-color: transparent !important; 
}

/* 3. 針對 Gradio 內部特定的對話容器層 */
#my_chatbot .contain { 
    background-color: transparent !important; 
    border: none !important; 
}

/* 4. 移除對話框周圍的陰影與填充 */
.bubble-wrap { 
    background: transparent !important; 
}

#ai_voice {
    position: absolute !important;  /* 把它從正常的排版流中抽離，不佔空間 */
    opacity: 0 !important;          /* 透明度設為 0 (完全透明) */
    height: 0px !important;         /* 高度縮為 0 */
    width: 0px !important;          /* 寬度縮為 0 */
    pointer-events: none !important; /* 滑鼠無法點擊到它 */
    overflow: hidden !important;     /* 隱藏任何可能露出來的邊角 */
}
"""

#3.gradio介面
with gr.Blocks(theme=gr.Theme.from_hub('hmb/super-mario'), css=custom_css) as my_demo:
    gr.Markdown('Breeze語音對話助理')

    chatbot=gr.Chatbot(label='對話紀錄',container=False,elem_id="my_chatbot")
    hidden_log=gr.Textbox(visible=False)

    audio_output = gr.Audio(label="AI 語音", autoplay=True, visible=True, elem_id="ai_voice")

    with gr.Row(): # 建立橫向列
        with gr.Column(scale=4): # 左邊欄位：放音檔輸入
            audio_input = gr.Audio(type="filepath", label="請錄音",elem_id="my_audio")
        
        with gr.Column(scale=1): # 右邊欄位：放按鈕
            submit_btn = gr.Button("發送")
            flag_btn = gr.Button("標記")

    submit_btn.click(fn=breeze,inputs=audio_input,outputs=[chatbot,hidden_log, audio_output])

    callback = gr.CSVLogger()
    #告訴 Logger：當按下 flag_btn 時，要把 audio_input 和 chatbot 的內容存下來
    callback.setup([hidden_log], "flagged_data_dir")
    flag_btn.click(lambda *args: callback.flag(args),[hidden_log], None)

my_demo.launch()