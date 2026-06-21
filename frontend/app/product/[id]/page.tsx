import Navbar from '../../../components/Navbar';
import { getProduct } from '../../../lib/api';

export default async function ProductPage({ params }: { params: { id: string } }) {
  const p = await getProduct(params.id);
  if (!p) return <div>محصول یافت نشد</div>;
  return (
    <>
      <Navbar />
      <main className="container section card">
        <h1>{p.name}</h1>
        <p>{p.description}</p>
        <div className="price">{p.price.toLocaleString()} تومان</div>
        <p>موجودی: {p.stock}</p>
        <a className="btn" href="/cart">افزودن به سبد خرید</a>
      </main>
    </>
  );
}
