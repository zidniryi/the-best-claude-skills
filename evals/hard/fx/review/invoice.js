import { priceWithDiscount } from './pricing.js';
export function invoiceTotal(order) {
  return priceWithDiscount(order.subtotal, order.discountRate).toFixed(2);
}
