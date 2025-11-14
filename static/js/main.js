async function fetchItems() {
  const res = await fetch('/api/items');
  const items = await res.json();
  const list = document.getElementById('itemsList');
  list.innerHTML = items.map(i => `<li>${i.name}</li>`).join('');
}

document.getElementById('addBtn').addEventListener('click', async () => {
  const name = document.getElementById('nameInput').value;
  if (!name) return alert('Enter a name');
  await fetch('/api/items', {
    method: 'POST',
    headers: {'Content-Type':'application/json'},
    body: JSON.stringify({name})
  });
  document.getElementById('nameInput').value = '';
  fetchItems();
});

fetchItems();
