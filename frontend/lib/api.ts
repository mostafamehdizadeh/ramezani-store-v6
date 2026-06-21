const API = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000';

export async function getProducts() {
  const res = await fetch(`${API}/products`, { cache: 'no-store' });
  if (!res.ok) return [];
  return res.json();
}

export async function getProduct(id: string) {
  const res = await fetch(`${API}/products/${id}`, { cache: 'no-store' });
  if (!res.ok) return null;
  return res.json();
}
