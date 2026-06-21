import Link from 'next/link';

export default function ProductGrid({ products }: { products: any[] }) {
  return (
    <div className="grid">
      {products.map((p) => (
        <div className="card" key={p.id}>
          <span className="badge">{p.category}</span>
          <h3>{p.name}</h3>
          <p className="muted">{p.description}</p>
          <div className="price">{p.price.toLocaleString()} تومان</div>
          <p className="muted">وزن: {p.weight} | موجودی: {p.stock}</p>
          <Link className="btn" href={`/product/${p.id}`}>مشاهده محصول</Link>
        </div>
      ))}
    </div>
  );
}
