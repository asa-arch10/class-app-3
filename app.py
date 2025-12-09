
import math
import matplotlib.pyplot as plt
import streamlit as st
import pandas as pd
import altair as alt

def calc_earnings(pre_cost):
    earning = 2.87E+07 * math.log(pre_cost) - 4.44E+08
    return int(earning)

def calc_profit(earning,cost):
    profit = earning - cost
    return int(profit)


# 1.0E+2 = 1*(10**2) / 1.0E+5 = 1*(10**5) みたいな感じ
# pre_cost = 2.0E+7
# 2000 と 1000 のパートに分ける(これで柔軟に数値を変えれるようになる...らしい)
# pre_cost = 2000*1.0E+4


# 固定費
fix_cost = 1000*1.0E+4


# streamlit --------------------------------

st.sidebar.write('## 入力フォーム')

# 画面のスライダーから数値を取得
ad_cost = st.sidebar.slider("広告費(万円)",1000,9000) * 1.0E+04
cost = ad_cost + fix_cost

st.write(f"広告宣伝費 : {cost}")
st.title("収益シミュレーター")

# streamlit --------------------------------


# 広告宣伝費一覧
data_ad_cost = list(range(1000,9001,1))
data_ad_costE = [x*1.0E+04 for x in data_ad_cost]
# 売上一覧
data_earnings = [calc_earnings(x) for x in data_ad_costE]
# 利益一覧
data_profit = [calc_profit(x, y + fix_cost) for x,y in zip(data_earnings,data_ad_costE)]

# グラフにする
plt.plot(data_ad_cost,data_earnings,color="blue")
plt.plot(data_ad_cost,data_profit,color="red")
plt.show()

# 最大利益
max_profit = max(data_profit)

# 最大利益発生時の広告宣伝費
best_ad_cost = data_ad_costE[data_profit.index(max_profit)]

# pandas -----------------------------------

# 予想売上のデータフレームを作成
df_earnings = pd.DataFrame()
df_earnings["ad_cost"] = data_ad_cost
df_earnings["value"] = data_earnings
df_earnings["label"] = "売上"

# 予想利益のデータフレームを作成
df_profit = pd.DataFrame()
df_profit["ad_cost"] = data_ad_cost
df_profit["value"] = data_profit
df_profit["label"] = "利益"

# 結合
df = pd.concat([df_earnings,df_profit])
df["value"] /= 1.0E+04

# スライドバーのデータを利用して、反映させる
xmax = int(ad_cost / 1.0E+04)
df_view = df[df["ad_cost"] <= xmax]

# グラフ化
chart = alt.Chart(df_view).mark_line().encode(
    alt.X("ad_cost",title="広告宣伝費(万円)"),
    alt.Y("value",title="売上or利益(万円)"),
    color="label"
).configure_axis(
    labelFontSize=12,
    titleFontSize=16,
).configure_legend(
    labelFontSize=12,
    titleFontSize=16,
)

# streamlit --------------------------------

# カラムを３列作る
col = st.columns(3)

# 費用 : スライドバーの数値 + 固定費
col[0].metric("費用",f"{int(cost / 1.0E+04)}万円")

# 最適広告費 : 最大利益になるときの広告費
col[0].metric("ベストな広告投下費用",f"{int(best_ad_cost / 1.0E+04)}万円")

# 売上 : calc_earnings()関数にスライドバーの数値を渡しているヨ
earning = calc_earnings(ad_cost)
col[1].metric("予測売上",f"{int(earning / 1.0E+04)}万円")

# 利益 : 売上 - 費用
# 利益率 : 利益 ÷ 売上  
    # 例) 利益 100$ / 売上 100$ = 100%  (100$の売上のうち100$が利益)
    # 例) 利益 100$ / 売上 120$ = 83.3% (120$の売上のうち100$が利益)
    # 例) 利益 100$ / 売上 200$ = 50%   (200$の売上のうち100$が利益)
profit = calc_profit(earning,cost)
profit_ratio = int(profit / earning * 100)
col[2].metric("予測利益",f"{int(profit / 1.0E+04)}万円",f"{profit_ratio}%")
col[2].metric("予測最大利益",f"{int(max_profit / 1.0E+04)}万円")


st.altair_chart(chart, use_container_width=True)

# streamlit --------------------------------

