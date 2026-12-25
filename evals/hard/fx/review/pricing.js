// amount: euros as a number. percent: 0-100. returns integer cents
export const priceWithDiscount = (amount, percent) => Math.floor(amount * (1 - percent / 100) * 100);
