import os
import streamlit as st

try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage

def ask_expert(input_text: str, expert_type: str) -> str:
    """入力テキストとラジオボタンの選択値を受け取り、LLMの回答を返す"""
    if expert_type == "A":
        system_content = "あなたはスポーツの専門家です。わかりやすく丁寧に説明してください。"
    else:  # "B"
        system_content = "あなたは料理の専門家です。わかりやすく丁寧に説明してください。"

    llm = ChatOpenAI(model="gpt-4o-mini")  

    messages = [
        SystemMessage(content=system_content),
        HumanMessage(content=input_text),
    ]

    response = llm.invoke(messages)
    return response.content


st.title("専門家に質問できるシンプルLLMチャット")

st.markdown(
    """
### アプリの概要・使い方
1. 専門家の種類をラジオボタンで選択します（A=スポーツ専門家 / B=料理専門家）。
2. 下の入力欄に、聞きたい内容を日本語で入力します。
3. 「送信」ボタンを押すと、選択した専門家としてLLMが回答します。
"""
)

expert = st.radio(
    "専門家の種類を選択してください",
    options=["A", "B"],
    format_func=lambda x: "A: スポーツの専門家" if x == "A" else "B: 料理の専門家",
)

user_input = st.text_area("質問したい内容を入力してください（1つの入力フォーム）")

if st.button("送信"):
    if not user_input.strip():
        st.warning("テキストを入力してください。")
    else:
        with st.spinner("LLMに問い合わせ中..."):
            answer = ask_expert(user_input, expert)
        st.subheader("LLMからの回答")
        st.write(answer)