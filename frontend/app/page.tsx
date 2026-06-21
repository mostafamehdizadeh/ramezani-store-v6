import Navbar from '../components/Navbar';
import Hero from '../components/Hero';
import ProductGrid from '../components/ProductGrid';
import Footer from '../components/Footer';
import { getProducts } from '../lib/api';

export default async function Home() {
  const products = await getProducts();
  return (
    <>
      <Navbar />
      <main className="container">
        <Hero />
        <div className="section">
          <h2>محصولات ویژه</h2>
          <ProductGrid products={products} />
        </div>
      </main>
      <Footer />
    </>
  );
}
