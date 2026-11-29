
import os

from flask import Flask, render_template_string

app = Flask(__name__)

# Данные карточек каталога: единый источник, чтобы не дублировать HTML
MEMES = [
    {
        "emoji": "🗿",
        "color": "yellow",
        "category": "classic",
        "title": "Сигма-режим",
        "description": "Для ситуаций, когда просто молча делаешь своё дело.",
        "price": "99 вайб-коинов",
    },
    {
        "emoji": "🐸",
        "color": "pink",
        "category": "animals",
        "title": "Лягушачий дзен",
        "description": "Когда дедлайны горят, а ты решил быть лягушкой.",
        "price": "75 вайб-коинов",
    },
    {
        "emoji": "💀",
        "color": "blue",
        "category": "reaction",
        "title": "Я после дедлайна",
        "description": "Универсальная реакция на новости и сообщения.",
        "price": "120 вайб-коинов",
    },
    {
        "emoji": "🐈",
        "color": "green",
        "category": "animals",
        "title": "Кот проверяет",
        "description": "Одобрено главным специалистом по лежанию на клавиатуре.",
        "price": "80 вайб-коинов",
    },
    {
        "emoji": "🤡",
        "color": "orange",
        "category": "classic",
        "title": "План был надёжный",
        "description": "Для тех случаев, когда всё пошло не по плану.",
        "price": "110 вайб-коинов",
    },
    {
        "emoji": "🫠",
        "color": "purple",
        "category": "reaction",
        "title": "Всё под контролем",
        "description": "Когда вокруг хаос, но ты сохраняешь лицо.",
        "price": "95 вайб-коинов",
    },
]

HTML = r"""
<!DOCTYPE html>
<html lang="ru">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Мемный склад</title>

<style>
:root {
    --accent: #ffe45c;
    --accent-pink: #ff5c9a;
    --bg: #101014;
    --bg-card: #1b1b22;
    --bg-card-alt: #22222b;
    --bg-control: #292933;
    --border: #393943;
    --border-control: #44444f;
    --text-muted: #aaa8b4;
    --dark: #171717;
}

* {
    box-sizing: border-box;
    margin: 0;
    padding: 0;
}

html {
    scroll-behavior: smooth;
}

body {
    font-family: Arial, sans-serif;
    background: var(--bg);
    color: #f5f2eb;
    line-height: 1.6;
}

.container {
    width: 90%;
    max-width: 1150px;
    margin: auto;
}

header {
    background: var(--bg-card);
    padding: 20px 0;
    border-bottom: 1px solid var(--border);
    position: sticky;
    top: 0;
    z-index: 10;
}

nav {
    display: flex;
    justify-content: space-between;
    align-items: center;
    flex-wrap: wrap;
    gap: 15px;
}

.logo {
    font-size: 25px;
    font-weight: bold;
    color: var(--accent);
}

nav a {
    color: white;
    text-decoration: none;
    margin-left: 20px;
    transition: 0.3s;
}

nav a:hover {
    color: var(--accent);
}

.hero {
    padding: 90px 0;
    text-align: center;
    background:
        radial-gradient(circle at top left, #56304d, transparent 40%),
        radial-gradient(circle at bottom right, #17494e, transparent 40%);
}

.hero h1 {
    font-size: clamp(40px, 7vw, 75px);
    line-height: 1.1;
    margin-bottom: 25px;
}

.hero h1 span {
    color: var(--accent);
}

.hero p {
    color: #b9b9c2;
    font-size: 19px;
    max-width: 650px;
    margin: 0 auto 30px;
}

.btn {
    display: inline-block;
    background: var(--accent);
    color: var(--dark);
    padding: 13px 25px;
    border-radius: 30px;
    text-decoration: none;
    font-weight: bold;
    border: none;
    cursor: pointer;
    transition: 0.3s;
}

.btn:hover {
    transform: translateY(-4px);
    box-shadow: 0 8px 20px #ffe45c44;
}

section {
    padding: 75px 0;
}

.section-title {
    font-size: 38px;
    margin-bottom: 20px;
    letter-spacing: -1px;
}

.section-description {
    color: var(--text-muted);
    margin-bottom: 30px;
    max-width: 650px;
}

.stats {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 20px;
}

.stat {
    background: var(--bg-card);
    padding: 25px;
    border-radius: 18px;
    border: 1px solid var(--border);
}

.stat strong {
    display: block;
    font-size: 35px;
    color: var(--accent);
}

.stat p {
    color: var(--text-muted);
}

.catalog {
    background: #17171d;
}

.filters {
    display: flex;
    gap: 10px;
    flex-wrap: wrap;
    margin-bottom: 25px;
}

.filter {
    background: var(--bg-control);
    color: white;
    border: 1px solid var(--border-control);
    border-radius: 25px;
    padding: 10px 18px;
    cursor: pointer;
    font-weight: bold;
}

.filter:hover,
.filter.active {
    background: var(--accent);
    color: var(--dark);
}

.cards {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 22px;
}

.card {
    background: var(--bg-card-alt);
    border-radius: 20px;
    overflow: hidden;
    border: 1px solid var(--border);
    transition: 0.3s;
}

.card:hover {
    transform: translateY(-7px);
    border-color: var(--accent);
}

/* Скрытые фильтром карточки: через класс, а не inline-стили */
.card.hidden {
    display: none;
}

.meme-image {
    height: 190px;
    display: flex;
    justify-content: center;
    align-items: center;
    font-size: 85px;
}

.yellow { background: linear-gradient(135deg, #ffe45c, #f5a84e); }
.pink { background: linear-gradient(135deg, #ff83b2, #a78bfa); }
.blue { background: linear-gradient(135deg, #68e1e8, #5b91df); }
.green { background: linear-gradient(135deg, #a6e89a, #43b99b); }
.orange { background: linear-gradient(135deg, #ffb36b, #ff6d5d); }
.purple { background: linear-gradient(135deg, #b9a0ff, #ec8fca); }

.card-content {
    padding: 20px;
}

.card h3 {
    margin-bottom: 10px;
    font-size: 21px;
}

.card p {
    color: var(--text-muted);
    min-height: 65px;
    margin-bottom: 15px;
}

.card-bottom {
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 10px;
}

.price {
    color: var(--accent);
    font-weight: bold;
}

.like {
    background: #33333e;
    color: var(--accent-pink);
    border: none;
    border-radius: 10px;
    padding: 7px 12px;
    font-size: 18px;
    cursor: pointer;
    transition: 0.3s;
}

/* Состояние лайка управляется классом, инлайн-стили не нужны */
.like.liked {
    background: var(--accent-pink);
    color: white;
}

.features {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 20px;
}

.feature {
    background: var(--bg-card);
    border: 1px solid var(--border);
    border-radius: 20px;
    padding: 25px;
}

.feature-icon {
    font-size: 40px;
    margin-bottom: 15px;
}

.feature p {
    color: var(--text-muted);
    margin-top: 10px;
}

.quote {
    background: linear-gradient(110deg, #442b43, #1c4147);
    border: 1px solid var(--border-control);
    padding: 45px;
    border-radius: 25px;
    font-size: 30px;
    font-weight: bold;
    text-align: center;
}

.quote span {
    color: var(--accent);
}

.contacts {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 25px;
    align-items: center;
}

.contact-box {
    background: var(--bg-card);
    padding: 25px;
    border-radius: 20px;
    border: 1px solid var(--border);
}

.contact-box p {
    margin: 15px 0;
    color: var(--text-muted);
}

.map {
    min-height: 280px;
    background: linear-gradient(135deg, #263b45, #373044);
    border-radius: 20px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 65px;
    text-align: center;
}

.map span {
    display: block;
    font-size: 20px;
    color: var(--accent);
}

footer {
    background: var(--bg-card);
    padding: 25px 0;
    text-align: center;
    color: var(--text-muted);
    border-top: 1px solid var(--border);
}

.toast {
    position: fixed;
    bottom: 25px;
    left: 50%;
    transform: translate(-50%, 20px);
    opacity: 0;
    background: var(--accent);
    color: var(--dark);
    padding: 13px 22px;
    border-radius: 25px;
    font-weight: bold;
    transition: 0.3s;
    pointer-events: none;
    z-index: 20;
}

.toast.show {
    opacity: 1;
    transform: translate(-50%, 0);
}

@media (max-width: 850px) {
    .cards,
    .features {
        grid-template-columns: repeat(2, 1fr);
    }

    .contacts {
        grid-template-columns: 1fr;
    }
}

@media (max-width: 600px) {
    nav {
        flex-direction: column;
    }

    nav a {
        margin: 0 7px;
    }

    .cards,
    .features,
    .stats {
        grid-template-columns: 1fr;
    }

    .hero {
        padding: 60px 0;
    }

    .quote {
        font-size: 23px;
        padding: 25px;
    }

    .section-title {
        font-size: 30px;
    }
}
</style>
</head>

<body>

<header>
    <div class="container">
        <nav>
            <div class="logo">📦 МЕМНЫЙ СКЛАД</div>

            <div>
                <a href="#about">О складе</a>
                <a href="#catalog">Каталог</a>
                <a href="#features">Преимущества</a>
                <a href="#contacts">Контакты</a>
            </div>
        </nav>
    </div>
</header>

<main>

<section class="hero">
    <div class="container">
        <h1>Твой запас<br><span>мемов</span> на любой случай</h1>

        <p>
            Добро пожаловать на «Мемный склад» —
            место, где хранятся лучшие мемы,
            проверенный юмор и интернет-безумие.
        </p>

        <a href="#catalog" class="btn">Открыть каталог →</a>
    </div>
</section>

<section id="about">
    <div class="container">
        <h2 class="section-title">Складируем смешное</h2>

        <p class="section-description">
            Мы — логистический центр интернет-юмора.
            Здесь каждый мем проходит проверку на узнаваемость,
            абсурдность и желание отправить его другу.
        </p>

        <div class="stats">
            <div class="stat">
                <strong>24/7</strong>
                <p>Работаем круглосуточно</p>
            </div>

            <div class="stat">
                <strong>∞</strong>
                <p>Места для новых мемов</p>
            </div>

            <div class="stat">
                <strong>0%</strong>
                <p>Серьёзности в каждом заказе</p>
            </div>
        </div>
    </div>
</section>

<section class="catalog" id="catalog">
    <div class="container">
        <h2 class="section-title">Каталог мемов</h2>

        <p class="section-description">
            Выбирай мем под своё настроение.
            Добавляй понравившиеся варианты в избранное
            или условную корзину.
        </p>

        <div class="filters">
            <button class="filter active" data-filter="all" aria-pressed="true">Все мемы</button>
            <button class="filter" data-filter="classic" aria-pressed="false">Классика</button>
            <button class="filter" data-filter="reaction" aria-pressed="false">Реакции</button>
            <button class="filter" data-filter="animals" aria-pressed="false">Животные</button>
        </div>

        <div class="cards">

            {% for meme in memes %}
            <article class="card" data-category="{{ meme.category }}">
                <div class="meme-image {{ meme.color }}">{{ meme.emoji }}</div>
                <div class="card-content">
                    <h3>{{ meme.title }}</h3>
                    <p>{{ meme.description }}</p>
                    <div class="card-bottom">
                        <span class="price">{{ meme.price }}</span>
                        <button class="like" aria-pressed="false" aria-label="Добавить в избранное">♡</button>
                        <button class="btn add">В корзину +</button>
                    </div>
                </div>
            </article>
            {% endfor %}

        </div>
    </div>
</section>

<section id="features">
    <div class="container">
        <h2 class="section-title">Почему мемы у нас?</h2>

        <div class="features">
            <div class="feature">
                <div class="feature-icon">🚚</div>
                <h3>Быстрая выдача</h3>
                <p>Мемы добираются до чата быстрее, чем ты успеваешь написать «ахах».</p>
            </div>

            <div class="feature">
                <div class="feature-icon">🧪</div>
                <h3>Контроль качества</h3>
                <p>Проверяем каждую шутку на актуальность и уровень абсурда.</p>
            </div>

            <div class="feature">
                <div class="feature-icon">📦</div>
                <h3>Запас на все случаи</h3>
                <p>От реакции на понедельник до ответа на вопрос «ну как дела?».</p>
            </div>
        </div>
    </div>
</section>

<section>
    <div class="container">
        <div class="quote">
            «Если жизнь подкинула лимоны —<br>
            <span>сделай из них мем.</span>»
        </div>
    </div>
</section>

<section id="contacts">
    <div class="container">
        <h2 class="section-title">Контакты</h2>

        <div class="contacts">
            <div class="contact-box">
                <h3>Есть мем? Несите сюда!</h3>

                <p>📍 Адрес: Интернет, сектор «Где-то в сети»</p>
                <p>🕒 График: круглосуточно</p>
                <p>✉️ Почта: hello@mem-sklad.example</p>
                <p>📦 Принимаем мемы и хорошее настроение.</p>
            </div>

            <div class="map">
                <div>
                    📍
                    <span>МЕМНЫЙ СКЛАД</span>
                </div>
            </div>
        </div>
    </div>
</section>

</main>

<footer>
    <div class="container">
        © 2026 Мемный склад. Все мемы условно сохранены.
    </div>
</footer>

<div class="toast" id="toast" role="status" aria-live="polite">Мем добавлен в корзину 📦</div>

<script>
// Фильтрация карточек: состояние через класс .hidden и aria-pressed
const filters = document.querySelectorAll(".filter");
const cards = document.querySelectorAll(".card");

filters.forEach(button => {
    button.addEventListener("click", () => {
        filters.forEach(item => {
            item.classList.remove("active");
            item.setAttribute("aria-pressed", "false");
        });
        button.classList.add("active");
        button.setAttribute("aria-pressed", "true");

        const category = button.dataset.filter;

        cards.forEach(card => {
            const visible = category === "all" || card.dataset.category === category;
            card.classList.toggle("hidden", !visible);
        });
    });
});

// Добавление в избранное: состояние в классе, не в тексте кнопки
document.querySelectorAll(".like").forEach(button => {
    button.addEventListener("click", () => {
        const liked = button.classList.toggle("liked");
        button.setAttribute("aria-pressed", liked ? "true" : "false");
    });
});

// Добавление в условную корзину
const toast = document.getElementById("toast");
let toastTimer;

document.querySelectorAll(".add").forEach(button => {
    button.addEventListener("click", () => {
        toast.classList.add("show");

        clearTimeout(toastTimer);

        toastTimer = setTimeout(() => {
            toast.classList.remove("show");
        }, 1800);
    });
});
</script>

</body>
</html>
"""


@app.route("/")
def home():
    return render_template_string(HTML, memes=MEMES)


if __name__ == "__main__":
    # Отладочный режим включается только явно, через переменную окружения
    app.run(
        host="127.0.0.1",
        port=5000,
        debug=os.environ.get("FLASK_DEBUG") == "1",
    )
