// Simple static mock data and mocked API functions
const seededProducts = [
  { id: 1, name: 'Latte', price_cents: 350, stock: 20 },
  { id: 2, name: 'Cappuccino', price_cents: 320, stock: 15 },
  { id: 3, name: 'Espresso', price_cents: 220, stock: 30 },
  { id: 4, name: 'Blueberry Muffin', price_cents: 250, stock: 25 }
];

// purchases: user -> [{productId, qty}]
const seededPurchases = {
  alice: [{ productId: 1, qty: 2 }, { productId: 3, qty: 1 }],
  bob: [{ productId: 4, qty: 3 }]
};

let PRODUCTS = JSON.parse(JSON.stringify(seededProducts));

function mockListProducts() {
  // behave like GET /api/products
  return Promise.resolve(PRODUCTS);
}

function mockCreateProduct(payload) {
  // emulate POST /api/products
  const id = PRODUCTS.length ? Math.max(...PRODUCTS.map(p => p.id)) + 1 : 1;
  const p = { id, ...payload };
  PRODUCTS.push(p);
  return Promise.resolve(p);
}

function mockCreateOrder(items, userId) {
  // reduce stock and record purchase in memory
  for (const it of items) {
    const p = PRODUCTS.find(x => x.id === it.productId);
    if (!p) return Promise.reject(new Error('product not found'));
    if (p.stock < it.quantity) return Promise.reject(new Error('insufficient stock'));
    p.stock -= it.quantity;
    if (userId) {
      seededPurchases[userId] = seededPurchases[userId] || [];
      seededPurchases[userId].push({ productId: it.productId, qty: it.quantity });
    }
  }
  return Promise.resolve({ ok: true });
}

function mockGetRecommendations(userId, limit = 5) {
  // crude frequency-based recommender
  const purchases = seededPurchases[userId] || [];
  const freq = {};
  for (const p of purchases) freq[p.productId] = (freq[p.productId] || 0) + p.qty;
  const ranked = Object.entries(freq).sort((a,b)=>b[1]-a[1]).slice(0, limit).map(([id]) => PRODUCTS.find(p => p.id === Number(id)));
  return Promise.resolve(ranked.filter(Boolean));
}

// UI wiring
async function refreshProducts() {
  const table = document.getElementById('products');
  const products = await mockListProducts();
  table.innerHTML = `<thead><tr><th></th><th>Name</th><th>Price</th><th>Stock</th><th>Qty</th></tr></thead><tbody>${products.map((p,i)=>`<tr data-id="${p.id}"><td><input type="checkbox" data-idx="${i}" /></td><td>${p.name}</td><td>${(p.price_cents/100).toFixed(2)}</td><td class="stock">${p.stock}</td><td><input class="qty" type="number" value="1" min="1" style="width:60px"/></td></tr>`).join('')}</tbody>`;
}

document.getElementById('create-form').addEventListener('submit', async (e) => {
  e.preventDefault();
  const name = document.getElementById('p-name').value;
  const price = Math.round(parseFloat(document.getElementById('p-price').value||0) * 100);
  const stock = parseInt(document.getElementById('p-stock').value||0, 10);
  await mockCreateProduct({ name, price_cents: price, stock });
  document.getElementById('p-name').value = '';
  document.getElementById('p-price').value = '';
  document.getElementById('p-stock').value = '';
  refreshProducts();
});

document.getElementById('btn-order').addEventListener('click', async () => {
  const rows = Array.from(document.querySelectorAll('#products tbody tr'));
  const items = [];
  rows.forEach(r => {
    const checked = r.querySelector('input[type=checkbox]').checked;
    if (!checked) return;
    const id = Number(r.getAttribute('data-id'));
    const qty = Number(r.querySelector('.qty').value||1);
    items.push({ productId: id, quantity: qty });
  });
  const uid = document.getElementById('user-id').value.trim() || null;
  try {
    await mockCreateOrder(items, uid);
    alert('Order placed (mock)');
    refreshProducts();
  } catch (err) {
    alert('Error: ' + err.message);
  }
});

document.getElementById('btn-recs').addEventListener('click', async () => {
  const uid = document.getElementById('user-id').value.trim();
  const list = document.getElementById('recs');
  if (!uid) { list.innerHTML = '<li>Enter a user id</li>'; return; }
  const recs = await mockGetRecommendations(uid);
  list.innerHTML = recs.length ? recs.map(r => `<li>${r.name} — ${(r.price_cents/100).toFixed(2)}</li>`).join('') : '<li>No recommendations</li>';
});

refreshProducts();
