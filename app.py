
import streamlit as st

st.set_page_config(
    page_title="My Game Zone",
    page_icon="🎮",
    layout="wide"
)

# Неонов дизайн
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #080b18, #10152b, #080b18);
    color: white;
}

h1 {
    color: #35e8ff !important;
    text-align: center;
    text-shadow: 0 0 15px #00d9ff;
}

h2, h3 {
    color: #a855f7 !important;
}

p {
    color: #dce5ff;
}

.game-card {
    background: #111a30;
    border: 1px solid #35e8ff;
    border-radius: 15px;
    padding: 15px;
    margin-bottom: 15px;
    box-shadow: 0 0 12px #00d9ff44;
}

div[data-testid="stImage"] img {
    border-radius: 12px;
}

.stButton button {
    background: #111a30;
    color: #35e8ff;
    border: 1px solid #35e8ff;
    border-radius: 10px;
}
</style>
""", unsafe_allow_html=True)

st.title("🎮 MY GAME ZONE")
st.markdown(
    "<h3 style='text-align:center;'>✦ МОЯТА ГЕЙМИНГ КОЛЕКЦИЯ ✦</h3>",
    unsafe_allow_html=True
)

st.divider()

myGames = [
    "Minecraft",
    "Counter Strike 2",
    "Rocket League",
    "Rust",
    "GTA V",
    "Dead by Daylight",
    "Chess",
    "Bump Duck",
    "NFS Heat",
    "Euro Truck Simulator 2"
]

genres = [
    "Приключенска",
    "Екшън",
    "Спорт",
    "Оцеляване",
    "Симулация",
    "Хорър",
    "Спорт",
    "Аркадна",
    "Състезателна",
    "Симулация"
]

images = [
    "https://cdn.europosters.eu/image/1300/%D0%9F%D0%BB%D0%B0%D1%82%D0%BD%D0%BE/minecraft-alex-i264418.jpg",
    "https://shared.fastly.steamstatic.com/store_item_assets/steam/apps/730/162664aa5da85f418105350c5d67ca565f6c3713/header.jpg?t=1793054556",
    "https://assets.nintendo.com/image/upload/ar_16:9,c_lpad,w_1065/b_white/f_auto/q_auto/store/software/switch/70010000000457/93d8c90d84e815f9177a587d0693504f81d19f85ef9bf2484ac5ad54478b3876",
    "https://gfn.ru/media/images/scree_t3qPMpE.2e16d0ba.fill-1152x648.format-webp.webpquality-50.webp",
    "https://cdn1.epicgames.com/offer/b0cd075465c44f87be3b505ac04a2e46/EGS_GrandTheftAutoVEnhanced_RockstarNorth_S1_2560x1440-906d8ae76a91aafc60b1a54c23fab496?resize=1&w=854&h=480&quality=medium",
    "https://upload.wikimedia.org/wikipedia/en/b/b7/Dead_by_Daylight_Steam_header.jpg?utm_source=en.wikipedia.org&utm_campaign=index&utm_content=original",
    "https://assetsio.gnwcdn.com/chess-playing-hand.jpeg?width=690&quality=85&format=jpg&dpr=1.5&auto=webp",
    "https://cdn1.epicgames.com/spt-assets/36082ce08c3f402f8155bb3a2fd8afeb/flappy-bird-wnu7w.png?resize=1&w=1280&h=720&quality=medium",
    "https://cdn1.epicgames.com/spt-assets/f4241a8649244c5693450ebda42f935b/need-for-speed-heat-atchu.jpg?resize=1&w=854&h=480&quality=medium",
    "https://shared.fastly.steamstatic.com/store_item_assets/steam/apps/3796990/a5ebdac07485a68a424d09049c4050b555994b01/ss_a5ebdac07485a68a424d09049c4050b555994b01.1920x1080.jpg?t=1794476409"
]

# Търсачка
search = st.text_input("🔎 Търси игра...")

st.divider()

st.markdown("## ⚡ МОИТЕ ИГРИ")

col1, col2 = st.columns(2)

for i in range(len(myGames)):

    if search.lower() in myGames[i].lower():

        if i % 2 == 0:
            column = col1
        else:
            column = col2

        with column:
            st.markdown(
                '<div class="game-card">',
                unsafe_allow_html=True
            )

            st.subheader("🎮 " + myGames[i])
            st.write("⚡ Жанр:", genres[i])
            st.image(images[i], width=300)

            st.markdown(
                '</div>',
                unsafe_allow_html=True
            )

st.divider()

st.markdown(
    "<h3 style='text-align:center;color:#35e8ff;'>"
    "✦ LEVEL UP YOUR GAMING ✦</h3>",
    unsafe_allow_html=True
)
