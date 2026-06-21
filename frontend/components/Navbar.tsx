export default function Navbar() {
  return (
    <div className="nav">
      <div className="container nav-inner">
        <div className="brand">فروشگاه برنج رمضانی</div>
        <div className="links">
          <a href="/products">محصولات</a>
          <a href="/cart">سبد خرید</a>
          <a href="/checkout">تسویه حساب</a>
          <a href="/admin">پنل ادمین</a>
        </div>
      </div>
    </div>
  );
}
