а добавяне на картинки:
import streamlit as st

st.title("🎮 Моята колекция от игри")

st.header("Minecraft")
st.image("https://images.unsplash.com/photo-1607513746994-51f730a44832",
         width=300)



За масиви от информация:

# Масиви с информация за игрите
myGames = [
    "Minecraft",
    "Counter strike2",
    "Rocket League",
    "Rust",
    "GTA V",
    "Dead by Deadlight",
    "chess",
    "bump duck",
    "NFS Heat",
    "Euro Truck Simulator2"
]

genres = [
    "Приключенска",
    "Екшън",
    "Спорт",
    "Оцеляване",
    "Симулация",
    "хоррор",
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


Извеждане на информацията чрез цикъл for:
for i in range(len(games)):
    st.subheader(games[i])
    st.write("Жанр:", genres[i])
    st.image(images[i], width=250)
    st.divider()

Обяснение на всеки ред
1. for i in range(len(games)): 

Това е цикъл for, който повтаря определени команди.
- games – името на масива, в който се съхраняват игрите.
- len(games) – функцията len() преброява елементите в масива. В нашия случай те са 5.
- range(5) – създава поредица от числа: 0, 1, 2, 3, 4.
- i – променлива, която приема последователно тези стойности.
Следователно цикълът ще се изпълни 5 пъти.

2. st.subheader(games[i])

Извежда името на играта като подзаглавие.
- st.subheader() – команда на Streamlit за извеждане на подзаглавие.
- games[i] – взема елемента от масива games, който се намира на позиция i.
Например:
- При i = 0 ще се изведе Minecraft.
- При i = 1 ще се изведе FIFA.
- При i = 2 ще се изведе Minecraft Dungeons.
3. st.write("Жанр:", genres[i])

Извежда жанра на съответната игра.
- st.write() – команда за извеждане на текст и информация.
- "Жанр:" – текст, който ще се покаже.
- genres[i] – взема жанра от масива genres на същата позиция i.
Например, ако i = 0, ще се изведе:

Жанр: Приключенска

4. st.image(images[i], width=250)

Показва картинката на съответната игра.
- st.image() – команда на Streamlit за показване на изображение.
- images[i] – взема пътя до картинката от масива images.
- width=250 – задава ширина на изображението от 250 пиксела.
Например, когато i = 0, програмата ще потърси:

images/minecraft.jpg

5. st.divider()

Добавя хоризонтална разделителна линия.

Тя служи за визуално разделяне на информацията за отделните игри, за да изглежда приложението по-подредено.

Ако искаш приложението да изглежда по-красиво:
st.header("🎮 Моите любими игри")

col1, col2 = st.columns(2)

for i in range(len(games)):
    if i % 2 == 0:
        with col1:
            st.subheader(games[i])
            st.write("Жанр:", genres[i])
            st.image(images[i], width=250)
    else:
        with col2:
            st.subheader(games[i])
            st.write("Жанр:", genres[i])
            st.image(images[i], width=250)


- st.columns(2) създава две колони на страницата.
- col1 е името на първата колона.
- col2 е името на втората колона.
- Знакът = присвоява създадените колони на двете променливи.
Така разделяме страницата на две вертикални части.

- for започва цикъл.
- i е променлива, която приема стойности от 0 до 4.
- len(games) преброява колко игри има в масива.
- range() създава поредица от индекси.
Цикълът ще се изпълни 5 пъти.
