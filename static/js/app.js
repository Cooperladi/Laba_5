const STORAGE_KEYS = { cart: "memy-sklad-cart-v1", favorites: "memy-sklad-favorites-v1" };
const cards = [...document.querySelectorAll(".card")];
const toast = document.getElementById("toast");
const dialog = document.getElementById("cart-dialog");
let toastTimer;

function readStorage(key, fallback) {
  try {
    const value = localStorage.getItem(key);
    return value ? JSON.parse(value) : fallback;
  } catch {
    return fallback;
  }
}

function saveStorage(key, value) {
  try {
    localStorage.setItem(key, JSON.stringify(value));
  } catch {
    // Storage может быть недоступно в приватном режиме.
  }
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

function cardTitle(id) {
  return cards.find(card => card.dataset.id === id)?.querySelector("h3")?.textContent ?? id;
}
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

document.querySelectorAll(".meme-image img").forEach(image => {
  image.addEventListener("error", () => { image.hidden = true; }, { once: true });
});
document.querySelectorAll(".filter").forEach(button => button.addEventListener("click", () => {
  document.querySelectorAll(".filter").forEach(filter => {
    const active = filter === button;
    filter.classList.toggle("active", active);
    filter.setAttribute("aria-pressed", String(active));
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
document.getElementById("clear-cart").addEventListener("click", () => {
  cart = {};
  saveStorage(STORAGE_KEYS.cart, cart);
  renderCart();
  showToast("Корзина очищена");
});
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
