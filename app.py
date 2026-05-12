import streamlit as st
import google.generativeai as genai

# 1. 從 Streamlit Secrets 讀取 API Key
try:
    api_key = st.secrets["GEMINI_API_KEY"]

    genai.configure(api_key=api_key)

    model = genai.GenerativeModel("gemini-3.1-flash-lite")

except Exception as e:
    st.error(f"金鑰設定錯誤: {e}")
    st.stop()

# 頁面標題
st.title("🤖 Gemini API 連線測試")

st.info("若能成功收到 AI 回覆，表示 GitHub 與 Secrets 設定成功！")

# 2. 使用者輸入
user_input = st.text_input("輸入一段話測試連線（例如：你好）")

# 3. 呼叫 Gemini API
if user_input:

    with st.spinner("AI 正在回應中..."):

        try:
            response = model.generate_content(user_input)

            st.subheader("AI 的回應：")
            st.write(response.text)

            st.success("✅ 連線成功！")

        except Exception as e:
            st.error(f"連線失敗：{e}")
