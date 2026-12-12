
import streamlit as st

st.title("🎮 Моята колекция от игри")

st.header("🎮 Моите любими игри")

# Масиви с информация за игрите
myGames = [
    "Minecraft",
    "Counter strike 2",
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

# Създаване на две колони
col1, col2 = st.columns(2)

# Извеждане на информацията чрез цикъл for
for i in range(len(myGames)):
    if i % 2 == 0:
        with col1:
            st.subheader(myGames[i])
            st.write("Жанр:", genres[i])
            st.image(images[i], width=250)
            st.divider()
    else:
        with col2:
            st.subheader(myGames[i])
            st.write("Жанр:", genres[i])
            st.image(images[i], width=250)
            st.divider()


