import os

from flask import Flask, render_template_string

app = Flask(__name__)

# Изображения 1.jpeg–3.jpeg сохранены в ветке design репозитория.
# Используем постоянную ссылку на коммит, чтобы не зависеть от имени ветки.
IMAGE_BASE = (
    "https://raw.githubusercontent.com/Cooperladi/Laba_5/"
    "d454aa4afe6c35a18d27f1d6a59c8f7bc6832926/foto/"
)

MEMES = [
    {
        "id": "sigma", "emoji": "🗿", "image": IMAGE_BASE + "1.jpeg",
        "color": "yellow", "category": "classic", "title": "Сигма-режим",
        "description": "Для ситуаций, когда просто молча делаешь своё дело.",
        "price": "99 вайб-коинов",
    },
    {
        "id": "frog", "emoji": "🐸", "image": IMAGE_BASE + "2.jpeg",
        "color": "pink", "category": "animals", "title": "Лягушачий дзен",
        "description": "Когда дедлайны горят, а ты решил быть лягушкой.",
        "price": "75 вайб-коинов",
    },
    {
        "id": "deadline", "emoji": "💀", "image": IMAGE_BASE + "3.jpeg",
        "color": "blue", "category": "reaction", "title": "Я после дедлайна",
        "description": "Универсальная реакция на новости и сообщения.",
        "price": "120 вайб-коинов",
    },
    {
        "id": "cat", "emoji": "🐈", "color": "green", "category": "animals",
        "title": "Кот проверяет",
        "description": "Одобрено главным специалистом по лежанию на клавиатуре.",
        "price": "80 вайб-коинов",
    },
    {
        "id": "clown", "emoji": "🤡", "color": "orange", "category": "classic",
        "title": "План был надёжный",
        "description": "Для тех случаев, когда всё пошло не по плану.",
        "price": "110 вайб-коинов",
    },
    {
        "id": "melting", "emoji": "🫠", "color": "purple", "category": "reaction",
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
    <meta name="theme-color" content="#11131b">
    <title>Мемный склад</title>
    <link rel="stylesheet" href="{{ url_for('static', filename='css/design.css') }}">
</head>
<body>
<header>
    <div class="container">
        <nav aria-label="Основная навигация">
            <a class="logo" href="#top">📦 МЕМНЫЙ СКЛАД</a>
            <div class="nav-links">
                <a href="#about">О складе</a>
                <a href="#catalog">Каталог</a>
                <a href="#features">Преимущества</a>
                <a href="#contacts">Контакты</a>
            </div>
            <button class="cart-open" id="open-cart" type="button" aria-haspopup="dialog">
                Корзина <span class="cart-count" id="cart-count" aria-label="0 товаров в корзине">0</span>
            </button>
        </nav>
    </div>
</header>
<main id="top">
    <section class="hero">
        <div class="container">
            <p class="eyebrow">Склад хорошего настроения</p>
            <h1>Твой запас <span>мемов</span><br>на любой случай</h1>
            <p>Лучшие мемы, проверенный юмор и интернет-безумие — всегда под рукой.</p>
            <a href="#catalog" class="btn">Открыть каталог →</a>
        </div>
    </section>

    <section id="about">
        <div class="container">
            <h2 class="section-title">Складируем смешное</h2>
            <p class="section-description">Каждый мем проходит проверку на узнаваемость, абсурдность и желание отправить его другу.</p>
            <div class="stats">
                <article class="stat"><strong>24/7</strong><p>Работаем круглосуточно</p></article>
                <article class="stat"><strong>∞</strong><p>Места для новых мемов</p></article>
                <article class="stat"><strong>0%</strong><p>Серьёзности в каждом заказе</p></article>
            </div>
        </div>
    </section>

    <section class="catalog" id="catalog">
        <div class="container">
            <h2 class="section-title">Каталог мемов</h2>
            <p class="section-description">Выбирай мем под настроение, добавляй в избранное или в условную корзину.</p>
            <div class="filters" aria-label="Фильтр каталога">
                <button class="filter active" type="button" data-filter="all" aria-pressed="true">Все мемы</button>
                <button class="filter" type="button" data-filter="classic" aria-pressed="false">Классика</button>
                <button class="filter" type="button" data-filter="reaction" aria-pressed="false">Реакции</button>
                <button class="filter" type="button" data-filter="animals" aria-pressed="false">Животные</button>
            </div>
            <div class="cards">
                {% for meme in memes %}
                <article class="card" data-id="{{ meme.id }}" data-category="{{ meme.category }}">
                    <div class="meme-image {{ meme.color }}">
                        <span class="image-fallback" aria-hidden="true">{{ meme.emoji }}</span>
                        {% if meme.image %}<img src="{{ meme.image }}" alt="" loading="lazy" decoding="async">{% endif %}
                    </div>
                    <div class="card-content">
                        <h3>{{ meme.title }}</h3>
                        <p>{{ meme.description }}</p>
                        <div class="card-bottom">
                            <span class="price">{{ meme.price }}</span>
                            <button class="like" type="button" aria-pressed="false" aria-label="Добавить в избранное">♡</button>
                            <button class="btn add" type="button">В корзину +</button>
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
                <article class="feature"><div class="feature-icon" aria-hidden="true">🚚</div><h3>Быстрая выдача</h3><p>Мемы добираются до чата быстрее, чем ты успеваешь написать «ахах».</p></article>
                <article class="feature"><div class="feature-icon" aria-hidden="true">🧪</div><h3>Контроль качества</h3><p>Проверяем каждую шутку на актуальность и уровень абсурда.</p></article>
                <article class="feature"><div class="feature-icon" aria-hidden="true">📦</div><h3>Запас на все случаи</h3><p>От реакции на понедельник до ответа на вопрос «ну как дела?».</p></article>
            </div>
        </div>
    </section>

    <section class="quote-section"><div class="container"><blockquote class="quote">«Если жизнь подкинула лимоны — <span>сделай из них мем.</span>»</blockquote></div></section>

    <section id="contacts">
        <div class="container">
            <h2 class="section-title">Контакты</h2>
            <div class="contacts">
                <div class="contact-box"><h3>Есть мем? Несите сюда!</h3><p>📍 Адрес: Интернет, сектор «Где-то в сети»</p><p>🕒 График: круглосуточно</p><p>✉️ Почта: hello@mem-sklad.example</p><p>📦 Принимаем мемы и хорошее настроение.</p></div>
                <div class="map" aria-label="Мемный склад"><span aria-hidden="true">📍</span><strong>МЕМНЫЙ СКЛАД</strong></div>
            </div>
        </div>
    </section>
</main>
<footer><div class="container">© 2026 Мемный склад. Все мемы условно сохранены.</div></footer>

<dialog id="cart-dialog" aria-labelledby="cart-title">
    <div class="dialog-head"><h2 id="cart-title">Корзина</h2><button class="dialog-close" id="close-cart" type="button">Закрыть</button></div>
    <p id="cart-empty">Пока здесь пусто. Самое время добавить мем!</p>
    <ul id="cart-items" class="cart-items"></ul>
    <button class="clear-cart" id="clear-cart" type="button" hidden>Очистить корзину</button>
</dialog>
<div class="toast" id="toast" role="status" aria-live="polite"></div>

<script>
const STORAGE_KEYS = {cart: "memy-sklad-cart-v1", favorites: "memy-sklad-favorites-v1"};
const cards = [...document.querySelectorAll(".card")];
const toast = document.getElementById("toast");
const dialog = document.getElementById("cart-dialog");
let toastTimer;

function readStorage(key, fallback) {
    try { const value = localStorage.getItem(key); return value ? JSON.parse(value) : fallback; }
    catch (error) { return fallback; }
}
function saveStorage(key, value) {
    try { localStorage.setItem(key, JSON.stringify(value)); } catch (error) { /* Хранилище может быть отключено. */ }
}
const validIds = new Set(cards.map(card => card.dataset.id));
function loadCart() {
    const stored = readStorage(STORAGE_KEYS.cart, {});
    if (!stored || typeof stored !== "object" || Array.isArray(stored)) return {};
    return Object.fromEntries(Object.entries(stored).filter(([id, count]) => validIds.has(id) && Number.isInteger(count) && count > 0));
}
function loadFavorites() {
    const stored = readStorage(STORAGE_KEYS.favorites, []);
    return Array.isArray(stored) ? stored.filter(id => validIds.has(id)) : [];
}
let cart = loadCart();
let favorites = new Set(loadFavorites());
function cardTitle(id) { return cards.find(card => card.dataset.id === id)?.querySelector("h3")?.textContent ?? id; }
function showToast(message) {
    toast.textContent = message;
    toast.classList.add("show");
    clearTimeout(toastTimer);
    toastTimer = setTimeout(() => toast.classList.remove("show"), 2200);
}
function renderCart() {
    const total = Object.values(cart).reduce((sum, count) => sum + count, 0);
    const counter = document.getElementById("cart-count");
    counter.textContent = total;
    counter.setAttribute("aria-label", `${total} товаров в корзине`);
    const list = document.getElementById("cart-items");
    list.replaceChildren();
    const entries = Object.entries(cart);
    document.getElementById("cart-empty").hidden = entries.length !== 0;
    document.getElementById("clear-cart").hidden = entries.length === 0;
    for (const [id, count] of entries) {
        const row = document.createElement("li");
        row.className = "cart-row";
        const title = document.createElement("span");
        title.textContent = cardTitle(id);
        const quantity = document.createElement("span");
        quantity.textContent = `× ${count}`;
        const remove = document.createElement("button");
        remove.type = "button";
        remove.dataset.remove = id;
        remove.textContent = "Убрать";
        remove.setAttribute("aria-label", `Убрать «${cardTitle(id)}» из корзины`);
        row.append(title, quantity, remove);
        list.append(row);
    }
}
function renderFavorites() {
    for (const card of cards) {
        const button = card.querySelector(".like");
        const liked = favorites.has(card.dataset.id);
        button.classList.toggle("liked", liked);
        button.setAttribute("aria-pressed", String(liked));
        button.textContent = liked ? "♥" : "♡";
        button.setAttribute("aria-label", `${liked ? "Убрать" : "Добавить"} «${cardTitle(card.dataset.id)}» ${liked ? "из" : "в"} избранное`);
    }
}
document.querySelectorAll(".meme-image img").forEach(image => image.addEventListener("error", () => { image.hidden = true; }));
document.querySelectorAll(".filter").forEach(button => button.addEventListener("click", () => {
    document.querySelectorAll(".filter").forEach(filter => {
        filter.classList.toggle("active", filter === button);
        filter.setAttribute("aria-pressed", String(filter === button));
    });
    cards.forEach(card => card.classList.toggle("hidden", button.dataset.filter !== "all" && card.dataset.category !== button.dataset.filter));
}));
document.querySelectorAll(".like").forEach(button => button.addEventListener("click", () => {
    const id = button.closest(".card").dataset.id;
    if (favorites.has(id)) favorites.delete(id); else favorites.add(id);
    saveStorage(STORAGE_KEYS.favorites, [...favorites]);
    renderFavorites();
}));
document.querySelectorAll(".add").forEach(button => button.addEventListener("click", () => {
    const id = button.closest(".card").dataset.id;
    cart[id] = (cart[id] || 0) + 1;
    saveStorage(STORAGE_KEYS.cart, cart);
    renderCart();
    showToast(`«${cardTitle(id)}» добавлен в корзину`);
}));
document.getElementById("open-cart").addEventListener("click", () => dialog.showModal());
document.getElementById("close-cart").addEventListener("click", () => dialog.close());
document.getElementById("clear-cart").addEventListener("click", () => { cart = {}; saveStorage(STORAGE_KEYS.cart, cart); renderCart(); showToast("Корзина очищена"); });
document.getElementById("cart-items").addEventListener("click", event => {
    const button = event.target.closest("[data-remove]");
    if (!button) return;
    const id = button.dataset.remove;
    delete cart[id];
    saveStorage(STORAGE_KEYS.cart, cart);
    renderCart();
    showToast(`«${cardTitle(id)}» удалён из корзины`);
});
renderCart();
renderFavorites();
</script>
</body>
</html>
"""


@app.route("/")
def home():
    return render_template_string(HTML, memes=MEMES)


if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5000,
        debug=os.environ.get("FLASK_DEBUG") == "1",
    )
