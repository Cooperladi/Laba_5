import os

from flask import Flask, render_template_string, url_for

app = Flask(__name__)

# Для первых трёх карточек используются локальные изображения из static/images.
# Остальные карточки сохраняют эмодзи-иллюстрации.
MEMES = [
    {"id": "sigma", "emoji": "🗿", "image": "foto.jpg", "color": "yellow", "category": "classic", "title": "Сигма-режим", "description": "Для ситуаций, когда просто молча делаешь своё дело.", "price": "99 вайб-коинов"},
    {"id": "frog", "emoji": "🐸", "image": "foto2.jpg", "color": "pink", "category": "animals", "title": "Лягушачий дзен", "description": "Когда дедлайны горят, а ты решил быть лягушкой.", "price": "75 вайб-коинов"},
    {"id": "deadline", "emoji": "💀", "image": "foto3.jpg", "color": "blue", "category": "reaction", "title": "Я после дедлайна", "description": "Универсальная реакция на новости и сообщения.", "price": "120 вайб-коинов"},
    {"id": "cat", "emoji": "🐈", "color": "green", "category": "animals", "title": "Кот проверяет", "description": "Одобрено главным специалистом по лежанию на клавиатуре.", "price": "80 вайб-коинов"},
    {"id": "clown", "emoji": "🤡", "color": "orange", "category": "classic", "title": "План был надёжный", "description": "Для тех случаев, когда всё пошло не по плану.", "price": "110 вайб-коинов"},
    {"id": "melting", "emoji": "🫠", "color": "purple", "category": "reaction", "title": "Всё под контролем", "description": "Когда вокруг хаос, но ты сохраняешь лицо.", "price": "95 вайб-коинов"},
]

HTML = r"""
<!DOCTYPE html>
<html lang="ru">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Мемный склад</title>
<style>
:root{--accent:#ffe45c;--pink:#ff5c9a;--bg:#101014;--card:#1b1b22;--alt:#22222b;--control:#292933;--border:#393943;--muted:#aaa8b4;--dark:#171717}
*{box-sizing:border-box;margin:0;padding:0}
html{scroll-behavior:smooth;scroll-padding-top:100px}
body{font-family:Arial,sans-serif;background:var(--bg);color:#f5f2eb;line-height:1.6}
.container{width:90%;max-width:1150px;margin:auto}
header{background:var(--card);padding:16px 0;border-bottom:1px solid var(--border);position:sticky;top:0;z-index:10}
nav{display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:15px}
.logo{font-size:25px;font-weight:bold;color:var(--accent)}
nav a{color:white;text-decoration:none;margin-left:20px;transition:color .2s}
nav a:hover,nav a:focus-visible{color:var(--accent)}
.cart-open{position:relative;background:var(--control);color:white;border:1px solid #44444f;border-radius:22px;padding:9px 15px;cursor:pointer;font-weight:bold}
.cart-count{display:inline-grid;place-items:center;min-width:22px;height:22px;margin-left:5px;border-radius:50%;background:var(--accent);color:var(--dark);font-size:13px}
:focus-visible{outline:3px solid #68e1e8;outline-offset:3px}
.hero{padding:90px 0;text-align:center;background:radial-gradient(circle at top left,#56304d,transparent 40%),radial-gradient(circle at bottom right,#17494e,transparent 40%)}
.hero h1{font-size:clamp(40px,7vw,75px);line-height:1.1;margin-bottom:25px}.hero h1 span,.quote span{color:var(--accent)}
.hero p{color:#b9b9c2;font-size:19px;max-width:650px;margin:0 auto 30px}
.btn{display:inline-block;background:var(--accent);color:var(--dark);padding:11px 20px;border-radius:30px;text-decoration:none;font-weight:bold;border:0;cursor:pointer;transition:transform .2s,box-shadow .2s}
.btn:hover{transform:translateY(-3px);box-shadow:0 8px 20px #ffe45c44}
section{padding:75px 0}.section-title{font-size:38px;margin-bottom:20px;letter-spacing:-1px}.section-description{color:var(--muted);margin-bottom:30px;max-width:650px}
.stats,.features{display:grid;grid-template-columns:repeat(3,1fr);gap:20px}.stat,.feature,.contact-box{background:var(--card);padding:25px;border-radius:18px;border:1px solid var(--border)}
.stat strong{display:block;font-size:35px;color:var(--accent)}.stat p,.feature p,.contact-box p{color:var(--muted)}
.catalog{background:#17171d}.filters{display:flex;gap:10px;flex-wrap:wrap;margin-bottom:25px}
.filter{background:var(--control);color:white;border:1px solid #44444f;border-radius:25px;padding:10px 18px;cursor:pointer;font-weight:bold}
.filter:hover,.filter.active{background:var(--accent);color:var(--dark)}
.cards{display:grid;grid-template-columns:repeat(3,1fr);gap:22px}.card{background:var(--alt);border-radius:20px;overflow:hidden;border:1px solid var(--border);transition:transform .2s,border-color .2s}.card:hover{transform:translateY(-5px);border-color:var(--accent)}.card.hidden{display:none}
.meme-image{height:190px;display:flex;justify-content:center;align-items:center;font-size:85px;overflow:hidden}.meme-image img{display:block;width:100%;height:100%;object-fit:contain;padding:8px}.meme-image .image-fallback{font-size:85px}
.yellow{background:linear-gradient(135deg,#ffe45c,#f5a84e)}.pink{background:linear-gradient(135deg,#ff83b2,#a78bfa)}.blue{background:linear-gradient(135deg,#68e1e8,#5b91df)}.green{background:linear-gradient(135deg,#a6e89a,#43b99b)}.orange{background:linear-gradient(135deg,#ffb36b,#ff6d5d)}.purple{background:linear-gradient(135deg,#b9a0ff,#ec8fca)}
.card-content{padding:20px}.card h3{margin-bottom:10px;font-size:21px}.card p{color:var(--muted);min-height:65px;margin-bottom:15px}.card-bottom{display:flex;justify-content:space-between;align-items:center;gap:9px;flex-wrap:wrap}.price{color:var(--accent);font-weight:bold}
.like{background:#33333e;color:var(--pink);border:0;border-radius:10px;padding:7px 12px;font-size:20px;cursor:pointer}.like.liked{background:var(--pink);color:white}
.feature-icon{font-size:40px;margin-bottom:15px}.feature p{margin-top:10px}.quote{background:linear-gradient(110deg,#442b43,#1c4147);border:1px solid #44444f;padding:45px;border-radius:25px;font-size:30px;font-weight:bold;text-align:center}
.contacts{display:grid;grid-template-columns:1fr 1fr;gap:25px;align-items:center}.contact-box p{margin:15px 0}.map{min-height:280px;background:linear-gradient(135deg,#263b45,#373044);border-radius:20px;display:flex;align-items:center;justify-content:center;font-size:65px;text-align:center}.map span{display:block;font-size:20px;color:var(--accent)}
footer{background:var(--card);padding:25px 0;text-align:center;color:var(--muted);border-top:1px solid var(--border)}
.toast{position:fixed;bottom:25px;left:50%;transform:translate(-50%,20px);opacity:0;background:var(--accent);color:var(--dark);padding:13px 22px;border-radius:25px;font-weight:bold;transition:.25s;pointer-events:none;z-index:30;max-width:90%;text-align:center}.toast.show{opacity:1;transform:translate(-50%,0)}
dialog{margin:auto;width:min(520px,calc(100% - 28px));max-height:80vh;padding:24px;background:var(--card);color:#f5f2eb;border:1px solid var(--border);border-radius:18px}dialog::backdrop{background:#000b}.dialog-head{display:flex;justify-content:space-between;align-items:center;gap:12px;margin-bottom:18px}.dialog-close,.remove-item,.clear-cart{background:var(--control);color:white;border:1px solid #44444f;border-radius:9px;padding:8px 12px;cursor:pointer}.cart-items{list-style:none}.cart-row{display:flex;justify-content:space-between;align-items:center;gap:12px;padding:12px 0;border-bottom:1px solid var(--border)}.cart-row-title{font-weight:bold}.cart-row-controls{display:flex;align-items:center;gap:8px}.cart-empty{color:var(--muted);padding:15px 0}.dialog-actions{display:flex;justify-content:flex-end;margin-top:18px}
@media(max-width:850px){.cards,.features{grid-template-columns:repeat(2,1fr)}.contacts{grid-template-columns:1fr}}
@media(max-width:600px){nav{flex-direction:column}nav a{margin:0 7px}.nav-links{display:flex;flex-wrap:wrap;justify-content:center;gap:8px}.nav-links a{margin:0}.cards,.features,.stats{grid-template-columns:1fr}.hero{padding:60px 0}.quote{font-size:23px;padding:25px}.section-title{font-size:30px}.card p{min-height:0}.card-bottom{justify-content:flex-start}.card-bottom .add{margin-left:auto}}
@media(prefers-reduced-motion:reduce){*,*::before,*::after{scroll-behavior:auto!important;transition:none!important}}
</style>
</head>
<body>
<header><div class="container"><nav>
    <div class="logo">📦 МЕМНЫЙ СКЛАД</div>
    <div class="nav-links"><a href="#about">О складе</a><a href="#catalog">Каталог</a><a href="#features">Преимущества</a><a href="#contacts">Контакты</a></div>
    <button class="cart-open" id="open-cart" type="button" aria-haspopup="dialog">Корзина <span class="cart-count" id="cart-count">0</span></button>
</nav></div></header>
<main>
<section class="hero"><div class="container"><h1>Твой запас<br><span>мемов</span> на любой случай</h1><p>Добро пожаловать на «Мемный склад» — место, где хранятся лучшие мемы, проверенный юмор и интернет-безумие.</p><a href="#catalog" class="btn">Открыть каталог →</a></div></section>
<section id="about"><div class="container"><h2 class="section-title">Складируем смешное</h2><p class="section-description">Мы — логистический центр интернет-юмора. Здесь каждый мем проходит проверку на узнаваемость, абсурдность и желание отправить его другу.</p><div class="stats"><div class="stat"><strong>24/7</strong><p>Работаем круглосуточно</p></div><div class="stat"><strong>∞</strong><p>Места для новых мемов</p></div><div class="stat"><strong>0%</strong><p>Серьёзности в каждом заказе</p></div></div></div></section>
<section class="catalog" id="catalog"><div class="container"><h2 class="section-title">Каталог мемов</h2><p class="section-description">Выбирай мем под своё настроение. Добавляй понравившиеся варианты в избранное или в корзину. Корзина и избранное сохраняются в этом браузере.</p>
<div class="filters"><button class="filter active" data-filter="all" aria-pressed="true">Все мемы</button><button class="filter" data-filter="classic" aria-pressed="false">Классика</button><button class="filter" data-filter="reaction" aria-pressed="false">Реакции</button><button class="filter" data-filter="animals" aria-pressed="false">Животные</button></div>
<div class="cards">{% for meme in memes %}<article class="card" data-id="{{ meme.id }}" data-category="{{ meme.category }}">
    <div class="meme-image {{ meme.color }}" {% if meme.image %}role="group" aria-label="Изображение и эмодзи-иллюстрация: {{ meme.title }}"><img src="{{ url_for('static', filename='images/' + meme.image) }}" alt="Мем: {{ meme.title }}" loading="lazy" decoding="async"><span class="image-fallback" aria-hidden="true" hidden>{{ meme.emoji }}</span>{% else %}role="img" aria-label="Эмодзи-иллюстрация: {{ meme.title }}">{{ meme.emoji }}{% endif %}</div>
    <div class="card-content"><h3>{{ meme.title }}</h3><p>{{ meme.description }}</p><div class="card-bottom"><span class="price">{{ meme.price }}</span><button class="like" type="button" aria-pressed="false" aria-label="Добавить «{{ meme.title }}» в избранное">♡</button><button class="btn add" type="button">В корзину +</button></div></div>
</article>{% endfor %}</div></div></section>
<section id="features"><div class="container"><h2 class="section-title">Почему мемы у нас?</h2><div class="features"><div class="feature"><div class="feature-icon" aria-hidden="true">🚚</div><h3>Быстрая выдача</h3><p>Мемы добираются до чата быстрее, чем ты успеваешь написать «ахах».</p></div><div class="feature"><div class="feature-icon" aria-hidden="true">🧪</div><h3>Контроль качества</h3><p>Проверяем каждую шутку на актуальность и уровень абсурда.</p></div><div class="feature"><div class="feature-icon" aria-hidden="true">📦</div><h3>Запас на все случаи</h3><p>От реакции на понедельник до ответа на вопрос «ну как дела?».</p></div></div></div></section>
<section><div class="container"><div class="quote">«Если жизнь подкинула лимоны —<br><span>сделай из них мем.</span>»</div></div></section>
<section id="contacts"><div class="container"><h2 class="section-title">Контакты</h2><div class="contacts"><div class="contact-box"><h3>Есть мем? Несите сюда!</h3><p>📍 Адрес: Интернет, сектор «Где-то в сети»</p><p>🕒 График: круглосуточно</p><p>✉️ Почта: hello@mem-sklad.example</p><p>📦 Принимаем мемы и хорошее настроение.</p></div><div class="map" aria-label="Иллюстрация местоположения склада"><div aria-hidden="true">📍<span>МЕМНЫЙ СКЛАД</span></div></div></div></div></section>
</main>
<footer><div class="container">© 2026 Мемный склад. Все мемы условно сохранены.</div></footer>
<dialog id="cart-dialog" aria-labelledby="cart-title"><div class="dialog-head"><h2 id="cart-title">Корзина</h2><button class="dialog-close" id="close-cart" type="button" aria-label="Закрыть корзину">Закрыть</button></div><p id="cart-empty" class="cart-empty" hidden>Корзина пока пуста.</p><ul id="cart-items" class="cart-items"></ul><div class="dialog-actions"><button class="clear-cart" id="clear-cart" type="button">Очистить корзину</button></div></dialog>
<div class="toast" id="toast" role="status" aria-live="polite"></div>
<script>
const STORAGE_KEYS = {cart: "memy-sklad-cart-v1", favorites: "memy-sklad-favorites-v1"};
const cards = [...document.querySelectorAll(".card")];
const toast = document.getElementById("toast");
const dialog = document.getElementById("cart-dialog");
let cart = loadCart();
let favorites = new Set(loadFavorites());
let toastTimer;

function readStorage(key, fallback) {
    try {
        const value = localStorage.getItem(key);
        return value ? JSON.parse(value) : fallback;
    } catch (error) {
        return fallback;
    }
}
function saveStorage(key, value) {
    try { localStorage.setItem(key, JSON.stringify(value)); } catch (error) { /* Хранилище может быть отключено браузером. */ }
}
function loadCart() {
    const stored = readStorage(STORAGE_KEYS.cart, {});
    if (!stored || typeof stored !== "object" || Array.isArray(stored)) return {};
    const validIds = new Set(cards.map(card => card.dataset.id));
    return Object.fromEntries(Object.entries(stored).filter(([id, count]) => validIds.has(id) && Number.isInteger(count) && count > 0));
}
function loadFavorites() {
    const stored = readStorage(STORAGE_KEYS.favorites, []);
    if (!Array.isArray(stored)) return [];
    const validIds = new Set(cards.map(card => card.dataset.id));
    return stored.filter(id => validIds.has(id));
}
function cardTitle(id) { return cards.find(card => card.dataset.id === id)?.querySelector("h3")?.textContent ?? id; }
function showToast(message) {
    toast.textContent = message;
    toast.classList.add("show");
    clearTimeout(toastTimer);
    toastTimer = setTimeout(() => toast.classList.remove("show"), 2200);
}
function saveCart() {
    saveStorage(STORAGE_KEYS.cart, cart);
    renderCart();
}
function renderCart() {
    const total = Object.values(cart).reduce((sum, count) => sum + count, 0);
    document.getElementById("cart-count").textContent = total;
    document.getElementById("cart-count").setAttribute("aria-label", `${total} товаров в корзине`);
    const list = document.getElementById("cart-items");
    list.replaceChildren();
    const entries = Object.entries(cart);
    document.getElementById("cart-empty").hidden = entries.length !== 0;
    document.getElementById("clear-cart").hidden = entries.length === 0;
    for (const [id, count] of entries) {
        const row = document.createElement("li");
        row.className = "cart-row";
        const title = document.createElement("span");
        title.className = "cart-row-title";
        title.textContent = cardTitle(id);
        const controls = document.createElement("div");
        controls.className = "cart-row-controls";
        const quantity = document.createElement("span");
        quantity.textContent = `× ${count}`;
        const remove = document.createElement("button");
        remove.className = "remove-item";
        remove.type = "button";
        remove.dataset.remove = id;
        remove.textContent = "Убрать";
        remove.setAttribute("aria-label", `Убрать «${cardTitle(id)}» из корзины`);
        controls.append(quantity, remove);
        row.append(title, controls);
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

document.querySelectorAll(".meme-image img").forEach(image => image.addEventListener("error", () => {
    image.hidden = true;
    const fallback = image.nextElementSibling;
    if (fallback) fallback.hidden = false;
}));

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
    const card = button.closest(".card");
    const id = card.dataset.id;
    cart[id] = (cart[id] || 0) + 1;
    saveCart();
    showToast(`«${cardTitle(id)}» добавлен в корзину · всего ${Object.values(cart).reduce((sum, count) => sum + count, 0)}`);
}));

document.getElementById("open-cart").addEventListener("click", () => dialog.showModal());
document.getElementById("close-cart").addEventListener("click", () => dialog.close());
document.getElementById("clear-cart").addEventListener("click", () => { cart = {}; saveCart(); showToast("Корзина очищена"); });
document.getElementById("cart-items").addEventListener("click", event => {
    const button = event.target.closest("[data-remove]");
    if (!button) return;
    const id = button.dataset.remove;
    delete cart[id];
    saveCart();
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
