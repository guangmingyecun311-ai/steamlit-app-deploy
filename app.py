import streamlit as st
st.title("サンプルアプリ②：少し複雑なアプリ")

st.write("#### 動作モード1：文字数カウント")
st.write("入力フォームにテキストを入力し、「実行」ボタンを押すことで文字数をカウントできます")
st.write("#### 動作モード2：BMI値の計算")
st.write("身長と体重を入力することで、肥満度を表す体系指数のBMI値を計算できます。")

selected_item = st.radio("動作モードを選択してください", ["文字数カウント", "BMI値の計算"])

st.divider()

if selected_item == "文字数カウント":
    input_message = st.text_input(label="文字数のカウント対象となるテキストを入力してください。")
    text_content = len(input_message)
    
else:
    height = st.number_input(label="身長をcm単位で入力してください", min_value=0)
    weight = st.number_input(label="体重をkg単位で入力してください", min_value=0)

if st.button("実行"):
    st.divider()

    if selected_item == "文字数カウント":
        if input_message:
            st.write(f"文字数:** {text_content} ** ")

        else:
            st.error("カウント対象となるを入力してから「実行」ボタンをおしてください")

    else:
        if height and weight:
            try:
                bmi = round(int(weight) / ((int(height) / 100) ** 2), 1)
                st.write(f"Bmi値：{bmi} ")

            except ValueError as e:
                st.error(f"身長と体重は数値で入力してください。")

        else:
            st.error("身長と体重をどちらも入力してください。")
