import Navbar from '../../components/Navbar';
import ProductGrid from '../../components/ProductGrid';
import { getProducts } from '../../lib/api';

export default async function ProductsPage() {
  const products = await getProducts();
  return <><Navbar /><main className="container section"><h1>همه محصولات</h1><ProductGrid products={products} /></main></>;
}
