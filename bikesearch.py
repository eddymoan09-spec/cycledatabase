import pandas as pd  #載入pandas模組，表格
import streamlit as st #載入streamlit 模組，網頁

data = pd.read_csv("roadbike.csv")   #讀取excal中資料
data = data.rename(columns={
    "brand": "品牌",
    "model": "型號",
    "material": "車架材質",
    "braking_type": "煞車方式",
    "brake_type":"煞車規格",
    "drivetrain": "變速規格",
    "price": "價格"
})
st.title("自行車金額篩選網站")
budget = st.number_input("請輸入您的預算", min_value=0, step=1000)
condition = data["價格"] <= budget
st.subheader("篩選結果：")

filtered_sorted = data[condition].sort_values(by="價格", ascending=True).reset_index(drop=True)     
#價格從小到大排序，重設順序

st.dataframe(filtered_sorted)    #顯示結果






#computation=float(input("您的預算:"))
#condition=((data["price"])<=(computation))
#print(data[condition])

