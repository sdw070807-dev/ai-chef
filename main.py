from dotenv import load_dotenv
load_dotenv()

from langchain_openai import ChatOpenAI
chat_model = ChatOpenAI(model="gpt-4o-mini")

import streamlit as st

st.title("인공지능 요리사")
food = st.text_input("요리 이름을 입력해주세요.")
st.write("요리 이름 : " + food)

if st.button("재료 알려줘"):
    with st.spinner("요리 재료 찾는 중 ..."):
        result = chat_model.invoke(food + "의 요리 재료를 알려줘.")
        st.write(result.content)