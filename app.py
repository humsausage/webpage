import streamlit as st
import os

# --- 1. ページ全体の基本設定 ---
st.set_page_config(
    page_title="人文社会勉強会",
    page_icon="📚",
    layout="wide"  # 画面を広く使う設定
)

# --- 2. デザインを整える魔法 (CSS) ---
# 背景画像やフォントの設定です。ここは「おまじない」だと思ってOKです。
st.markdown("""
    <style>
    /* 全体のフォントを明朝体に */
    .stApp {
        font-family: "Yu Mincho", "Hiragino Mincho ProN", serif;
    }
    
    /* 赤い見出しのデザイン */
    .red-header {
        color: #c0392b;
        font-size: 1.8rem;
        font-weight: bold;
        border-bottom: 2px solid #c0392b;
        padding-bottom: 10px;
        margin-top: 50px;
        margin-bottom: 30px;
        text-align: center;
    }
    
    /* 引用ボックスのデザイン */
    .quote-box {
        background-color: #f0f2f5;
        padding: 20px;
        border-left: 5px solid #2c3e50;
        margin-bottom: 20px;
        font-style: italic;
        color: #555;
    }
    
    /* ヒーローヘッダー（トップ画像）風のエリア */
    .hero {
        background: linear-gradient(rgba(44, 62, 80, 0.7), rgba(44, 62, 80, 0.7)), url('https://source.unsplash.com/1600x900/?library,books');
        background-size: cover;
        padding: 60px;
        text-align: center;
        border-radius: 15px;
        margin-bottom: 40px;
        color: white;
    }
    .hero h1 {
        font-size: 3rem;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.5);
        color: white;
    }
    </style>
""", unsafe_allow_html=True)


# --- 3. メイン画面の表示 ---

# トップ画像エリア（ヒーローヘッダー）
st.markdown("""
    <div class="hero">
        <h1>人文社会勉強会</h1>
        <p style="font-size: 1.2rem;"></p>
    </div>
""", unsafe_allow_html=True)

# 2カラムレイアウト（左：メニュー、右：本文）にしてもいいですが、
# 今回はスマホで見やすいようにシンプルに縦に並べます。

# === 活動理念 ===
st.markdown('<div class="red-header">活動理念</div>', unsafe_allow_html=True)

col1, col2 = st.columns([1, 2]) # 左1:右2 の割合で分割

with col1:
    st.markdown("""
    <div class="quote-box">
    <p>「結局AIUはディスカッション多いせいで知識得られない」</p>
    <p>「東京の大学行ってる子の方が色々知ってる」</p>
    <p>「リベラルアーツって、結局広く浅くだよね」</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.write("""
    AIUにて悲しいかなよく聞かれる話です。これら全て半分合っていますが、リベラルアーツを通じて統合知を得ようとする上ではもしかしたらピントがあってない指摘かもしれません。
    
    リベラルアーツはインプットとアウトプット両方を、車の両輪のように必要としている。だとしたら授業を受けるだけで批判した気になってもしょうがありません。主体性を所与として成り立つリベラルアーツを受け入れるならば、授業外部でそれを補完する団体があってもおかしくない。
    
    そんな思いからこの団体は、読書とその発表を通じてどんどん知識を得ようという非常に、知的にアクティブな集まりとして作られました。
    """)


# === 活動形態 ===
st.markdown('<div class="red-header">活動形態</div>', unsafe_allow_html=True)

# 3つの情報を並べる
k1, k2, k3 = st.columns(3)
k1.metric(label="開催形式 (2025秋)", value="オンライン", delta="ミーティングソフト使用")
k2.metric(label="頻度", value="週一回")
k3.metric(label="長期休暇", value="活動なし")


# === 活動内容 ===
st.markdown('<div class="red-header">活動内容</div>', unsafe_allow_html=True)

st.subheader("📖 定例勉強会 (仮)")
st.info("""
**活動の流れ：**
1.  **発表:** 週に一回、一人が読んだ本を持ち込んで要約兼プレゼンテーションをします。
2.  **参加:** 聞き手は聞くだけでもよし、メモを取るもよし、自由です。
3.  **議論:** プレゼン終了後、各自コメントや質問を行い、双方向的なやり取りで知識を深めます。
""")


# === 活動記録 (PDF) ===
st.markdown('<div class="red-header">活動記録</div>', unsafe_allow_html=True)
st.write("過去の資料を閲覧・ダウンロードできます。")

# --- 📁 PDF管理エリア（ここが重要！） ---
# 今後、ファイルを追加するときはここを書き換えます
pdf_files = {
    "第1回 発表資料": "vol1.pdf",
    # "第2回 発表資料": "vol2.pdf",
}

# PDFを並べて表示するループ処理
cols = st.columns(3) # 3列で表示
for i, (title, filename) in enumerate(pdf_files.items()):
    with cols[i % 3]: # 列を順番に使う
        st.write(f"**{title}**")
        
        # ファイルがあるかチェック
        if os.path.exists(filename):
            with open(filename, "rb") as f:
                # ダウンロードボタン
                st.download_button(
                    label="📄 PDFを開く",
                    data=f,
                    file_name=filename,
                    mime="application/pdf",
                    use_container_width=True # ボタンを横いっぱいに
                )
        else:
            st.error(f"⚠️ {filename} が見つかりません")


# === 入会・お問い合わせ ===
st.markdown('<div class="red-header">入会・お問い合わせ</div>', unsafe_allow_html=True)

st.write("ご参加やお問い合わせは、以下のフォームよりご連絡ください。")

c1, c2, c3 = st.columns(3)

with c1:
    st.link_button("🚀 入会申し込み", "https://docs.google.com/forms/d/e/1FAIpQLSf95fRkqW80EOOMi60m9nbQ3hueZLTICJsHwrYrHRSs9VVlLw/viewform", type="primary", use_container_width=True)
with c2:
    st.link_button("✉️ 質問・お問い合わせ", "https://docs.google.com/forms/d/e/1FAIpQLSd0ez7cQdtTtyW7ILggAHB0d4ECur8I3cwDqu5drAGyVABp4A/viewform", use_container_width=True)
with c3:
    st.link_button("👋 退会のご連絡", "https://docs.google.com/forms/d/e/1FAIpQLSe-nlv2BChDRPjnccM6Y0rr4q26muYJ1t_wudzQjofdFQ57mQ/viewform", use_container_width=True)


# --- フッター ---
st.markdown("---")
st.caption("© 2024 人文社会勉強会 | Powered by Python Streamlit")
