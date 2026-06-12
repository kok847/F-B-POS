import React, { useEffect, useState } from 'react'
import { listProducts, createProduct, createOrder, getRecommendations } from './api'

export default function App() {
  const [products, setProducts] = useState([])
  const [userId, setUserId] = useState('')
  const [recs, setRecs] = useState([])
  const [name, setName] = useState('')
  const [price, setPrice] = useState(0)
  const [stock, setStock] = useState(0)

  useEffect(() => { fetchProducts() }, [])

  async function fetchProducts() {
    const res = await listProducts()
    setProducts(res.data)
  }

  async function onCreateProduct(e) {
    e.preventDefault()
    await createProduct({ name, priceCents: Math.round(price * 100), stock: Number(stock) })
    setName('')
    setPrice(0)
    setStock(0)
    fetchProducts()
  }

  async function onOrder() {
    if (products.length === 0) return
    const items = products.filter(p => p.selected).map(p => ({ productId: p.id, quantity: p.quantity || 1 }))
    if (items.length === 0) return
    await createOrder(items, userId)
    fetchProducts()
  }

  async function fetchRecs() {
    if (!userId) return
    const res = await getRecommendations(userId)
    setRecs(res.data)
  }

  function toggleSelect(idx) {
    const copy = [...products]
    copy[idx].selected = !copy[idx].selected
    setProducts(copy)
  }

  function setQty(idx, q) {
    const copy = [...products]
    copy[idx].quantity = q
    setProducts(copy)
  }

  return (
    <div style={{ padding: 20, fontFamily: 'Arial, sans-serif' }}>
      <h1>POS</h1>
      <section style={{ marginBottom: 20 }}>
        <h2>Create product</h2>
        <form onSubmit={onCreateProduct}>
          <input placeholder="name" value={name} onChange={e => setName(e.target.value)} />
          <input placeholder="price" type="number" step="0.01" value={price} onChange={e => setPrice(e.target.value)} />
          <input placeholder="stock" type="number" value={stock} onChange={e => setStock(e.target.value)} />
          <button type="submit">Create</button>
        </form>
      </section>

      <section>
        <h2>Recommendations</h2>
        <input placeholder="user id" value={userId} onChange={e => setUserId(e.target.value)} />
        <button onClick={fetchRecs}>Get Recommendations</button>
        <ul>
          {recs.map(r => <li key={r.id}>{r.name} — {(r.price_cents/100).toFixed(2)}</li>)}
        </ul>
      </section>

      <section>
        <h2>Products</h2>
        <table border="1" cellPadding="6">
          <thead><tr><th></th><th>Name</th><th>Price</th><th>Stock</th><th>Qty</th></tr></thead>
          <tbody>
            {products.map((p, i) => (
              <tr key={p.id}>
                <td><input type="checkbox" checked={!!p.selected} onChange={() => toggleSelect(i)} /></td>
                <td>{p.name}</td>
                <td>{(p.price_cents/100).toFixed(2)}</td>
                <td>{p.stock}</td>
                <td><input type="number" value={p.quantity||1} min="1" onChange={e => setQty(i, Number(e.target.value))} /></td>
              </tr>
            ))}
          </tbody>
        </table>
        <button onClick={onOrder} style={{ marginTop: 10 }}>Place Order</button>
      </section>
    </div>
  )
}
