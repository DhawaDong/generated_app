const form = document.getElementById('item-form');
const list = document.getElementById('item-list');

async function loadItems() {
  const res = await fetch('/api/items');
  const data = await res.json();
  list.innerHTML = '';
  data.items.forEach(item => {
    const li = document.createElement('li');
    li.textContent = item.title + (item.description ? ' — ' + item.description : '');
    list.appendChild(li);
  });
}

form.addEventListener('submit', async (e) => {
  e.preventDefault();
  const title = document.getElementById('item-title').value.trim();
  const description = document.getElementById('item-desc').value.trim();
  if (!title) return;
  await fetch('/api/items', {
    method: 'POST',
    headers: {'Content-Type': 'application/json'},
    body: JSON.stringify({title, description}),
  });
  form.reset();
  loadItems();
});

loadItems();
