import { priceWithDiscount } from './pricing.js';
export async function checkout(cart, user) {
  const total = cart.items.reduce((s, i) => s + i.price * i.qty, 0);
  const cents = priceWithDiscount(total, user.discountPercent);
  await payments.charge(user.id, cents);
  await db.orders.insert({ userId: user.id, totalCents: cents });
}
