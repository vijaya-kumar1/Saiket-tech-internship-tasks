<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Contact Book - Vijayakumar</title>
<style>
  :root {
    --bg: #f0f2f5;
    --card: #ffffff;
    --text: #1c1e21;
    --muted: #65676b;
    --border: #ccd0d5;
    --primary: #1877f2;
    --danger: #d93025;
    --item-bg: #f5f6f7;
  }
  @media (prefers-color-scheme: dark) {
    :root {
      --bg: #18191a;
      --card: #242526;
      --text: #e4e6eb;
      --muted: #b0b3b8;
      --border: #3e4042;
      --primary: #4599ff;
      --danger: #ff6b5e;
      --item-bg: #303031;
    }
  }
  * { box-sizing: border-box; }
  body {
    font-family: Arial, sans-serif;
    background: var(--bg);
    color: var(--text);
    padding: 20px;
    margin: 0;
  }
  .box {
    background: var(--card);
    max-width: 500px;
    margin: auto;
    padding: 20px;
    border-radius: 10px;
  }
  h2 { text-align: center; color: var(--primary); margin-top: 0; }
  label { font-size: 13px; color: var(--muted); }
  input {
    width: 100%;
    padding: 10px;
    margin: 4px 0;
    border: 1px solid var(--border);
    border-radius: 5px;
    background: var(--card);
    color: var(--text);
    font-size: 15px;
  }
  input:focus-visible, button:focus-visible {
    outline: 2px solid var(--primary);
    outline-offset: 2px;
  }
  button {
    width: 100%;
    padding: 10px;
    background: var(--primary);
    color: #fff;
    border: none;
    border-radius: 5px;
    cursor: pointer;
    margin-top: 6px;
    font-size: 15px;
  }
  .error { color: var(--danger); font-size: 13px; min-height: 18px; margin: 4px 0; }
  hr { border: none; border-top: 1px solid var(--border); margin: 18px 0 12px; }
  .count { font-size: 13px; color: var(--muted); margin: 8px 0 0; }
  .card {
    background: var(--item-bg);
    padding: 10px;
    margin-top: 10px;
    border-radius: 5px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 10px;
  }
  .card .info { min-width: 0; overflow-wrap: anywhere; }
  .card .meta { color: var(--muted); font-size: 14px; }
  .del { background: var(--danger); width: 76px; margin: 0; flex-shrink: 0; }
  .empty { text-align: center; color: var(--muted); padding: 16px 0; }
</style>
</head>
<body>
<div class="box">
  <h2>Simple Contact Book</h2>

  <label for="name">Name</label>
  <input type="text" id="name" placeholder="Ex: Vijayakumar" autocomplete="off">

  <label for="phone">Phone number</label>
  <input type="tel" id="phone" placeholder="Ex: 98765 43210" autocomplete="off">

  <label for="email">Email (optional)</label>
  <input type="email" id="email" placeholder="Ex: vijay@gmail.com" autocomplete="off">

  <div class="error" id="error" role="alert"></div>
  <button id="addBtn">Add Contact</button>

  <hr>

  <label for="search">Search contacts</label>
  <input type="search" id="search" placeholder="Search by name...">

  <p class="count" id="count"></p>
  <div id="list"></div>
</div>

<script>
  // Task 5 - Simple Contact Book
  // Contacts are stored in an array of objects.
  let contacts = [];
  let nextId = 1; // unique id so delete always removes the correct contact

  const nameInput = document.getElementById("name");
  const phoneInput = document.getElementById("phone");
  const emailInput = document.getElementById("email");
  const searchInput = document.getElementById("search");
  const errorBox = document.getElementById("error");
  const listBox = document.getElementById("list");
  const countBox = document.getElementById("count");

  // Escape user text so typed HTML is shown as text, not run as code
  function esc(text) {
    const d = document.createElement("div");
    d.textContent = text;
    return d.innerHTML;
  }

  function showError(msg) {
    errorBox.textContent = msg;
  }

  function addContact() {
    const name = nameInput.value.trim();
    const phone = phoneInput.value.trim();
    const email = emailInput.value.trim();

    if (name === "" || phone === "") {
      showError("Name and phone number are required.");
      return;
    }
    const digits = phone.replace(/[\s\-+()]/g, "");
    if (!/^\d{10,13}$/.test(digits)) {
      showError("Enter a valid phone number (10 to 13 digits).");
      return;
    }
    if (email !== "" && !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) {
      showError("Enter a valid email address.");
      return;
    }
    if (contacts.some(c => c.digits === digits)) {
      showError("A contact with this phone number already exists.");
      return;
    }

    contacts.push({ id: nextId++, name, phone, email, digits });
    nameInput.value = "";
    phoneInput.value = "";
    emailInput.value = "";
    showError("");
    nameInput.focus();
    showContacts();
  }

  function showContacts() {
    const query = searchInput.value.trim().toLowerCase();
    const matches = contacts.filter(c => c.name.toLowerCase().includes(query));

    if (contacts.length === 0) {
      countBox.textContent = "";
      listBox.innerHTML = '<div class="empty">No contacts yet. Add your first contact above.</div>';
      return;
    }

    countBox.textContent = query
      ? `${matches.length} of ${contacts.length} contacts`
      : `${contacts.length} contact${contacts.length === 1 ? "" : "s"}`;

    if (matches.length === 0) {
      listBox.innerHTML = '<div class="empty">No contacts found.</div>';
      return;
    }

    listBox.innerHTML = matches.map(c => `
      <div class="card">
        <div class="info">
          <b>${esc(c.name)}</b><br>
          <span class="meta">${esc(c.phone)}</span>
          ${c.email ? `<br><span class="meta">${esc(c.email)}</span>` : ""}
        </div>
        <button class="del" data-id="${c.id}" aria-label="Delete ${esc(c.name)}">Delete</button>
      </div>`).join("");
  }

  function deleteContact(id) {
    contacts = contacts.filter(c => c.id !== id);
    showContacts();
  }

  document.getElementById("addBtn").addEventListener("click", addContact);
  searchInput.addEventListener("input", showContacts);
  [nameInput, phoneInput, emailInput].forEach(el =>
    el.addEventListener("keydown", e => { if (e.key === "Enter") addContact(); })
  );
  listBox.addEventListener("click", e => {
    const btn = e.target.closest(".del");
    if (btn) deleteContact(Number(btn.dataset.id));
  });

  showContacts();
</script>
</body>
</html>
