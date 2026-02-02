import streamlit as st
import pandas as pd

#ページ設定
st.set_page_config(page_title="就職内定率ダッシュボード", layout="wide")

st.title('大学卒業予定者の就職内定率調査')

#データの読み込み
df = pd.read_csv('naiteritsu.csv')

#情報ボックス
st.info('左側のサイドバーで「区分」を変更すると、表示されるグラフと表が自動で更新されます。')

#サイドバーの設定
with st.sidebar:
    st.header('抽出条件')
    
    #複数選択
    cats = st.multiselect(
        '区分を選択（複数可）', 
        df['区分'].unique(), 
        default=['文系', '理系']
    )
    
    #区切り線
    st.divider()
    
    st.write('※データ元：e-Stat（厚生労働省・文部科学省調査）')

#データのフィルタリング
df_selection = df[df['区分'].isin(cats)]

#メインエリアの表示

#1.年度別の推移
st.header('1. 年度別の推移（折れ線グラフ）')
#グラフ用にデータを整形
chart_data = df_selection.pivot(index='年度', columns='区分', values='内定率')
st.line_chart(chart_data)

#2.区分別の比較
st.header('2. 最新年度(2025)の比較（棒グラフ）')
latest_df = df_selection[df_selection['年度'] == 2025]
st.bar_chart(data=latest_df, x='区分', y='内定率')

#3.データ一覧
st.header('3. 数値データ一覧')
st.dataframe(df_selection, use_container_width=True)

#考察
st.header('分析結果の解釈')
st.write('2025年度の内定率を見ると、文系・理系の差がほとんどなく、全体的に高い水準にあることが分かります。')