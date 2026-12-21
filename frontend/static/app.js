const money = n => "Rs. " + Number(n).toLocaleString("en-PK", {maximumFractionDigits:2});
async function request(url, options={}) {
  const response = await fetch(url, options);
  const data = await response.json().catch(() => ({}));
  if (!response.ok) throw new Error(data.error || `Request failed (${response.status})`);
  return data;
}
async function loadProducts() {
  const rows = document.querySelector("#product-rows");
  try {
    const products = await request("/api/products");
    rows.innerHTML = "";
    let units = 0, value = 0, low = 0;
    products.forEach(p => {
      units += Number(p.quantity); value += Number(p.price)*Number(p.quantity);
      if (Number(p.quantity) <= 5) low++;
      const tr = document.createElement("tr");
      const name = document.createElement("td"); name.textContent = "🥐 " + p.name;
      const price = document.createElement("td"); price.textContent = money(p.price);
      const quantity = document.createElement("td"); quantity.textContent = p.quantity;
      const status = document.createElement("td");
      const badge = document.createElement("span");
      badge.className = "status" + (Number(p.quantity) <= 5 ? " low" : "");
      badge.textContent = Number(p.quantity) <= 5 ? "Low stock" : "In stock";
      status.appendChild(badge);
      const action = document.createElement("td");
      const del = document.createElement("button"); del.className="delete"; del.type="button"; del.title="Delete product"; del.textContent="×";
      del.addEventListener("click", async () => {
        if (!confirm(`Delete ${p.name}?`)) return;
        try { await request(`/api/products/${p.id}`, {method:"DELETE"}); await loadProducts(); }
        catch(e) { alert(e.message); }
      });
      action.appendChild(del); tr.append(name,price,quantity,status,action); rows.appendChild(tr);
    });
    document.querySelector("#total-products").textContent = products.length;
    document.querySelector("#total-units").textContent = units;
    document.querySelector("#low-stock").textContent = low;
    document.querySelector("#inventory-value").textContent = money(value);
    document.querySelector("#count").textContent = `${products.length} of ${products.length} products`;
  } catch (e) {
    document.querySelector("#count").textContent = "Could not load products: " + e.message;
  }
}
document.querySelector("#add-form").addEventListener("submit", async event => {
  event.preventDefault();
  const form = event.currentTarget;
  const payload = Object.fromEntries(new FormData(form).entries());
  try {
    await request("/api/products", {method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify(payload)});
    form.reset(); document.querySelector("#message").textContent = "Product added successfully.";
    await loadProducts();
  } catch(e) { document.querySelector("#message").textContent = e.message; }
});
loadProducts();
