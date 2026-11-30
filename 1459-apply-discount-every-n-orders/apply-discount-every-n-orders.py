class Cashier(object):
    def __init__(self, n, discount, products, prices):
        self.n = n
        self.factor = (100 - discount) / 100.0
        self.count = 0
        self.price_map = dict(zip(products, prices))
    def getBill(self, product, amount):
        self.count += 1
        total = 0
        for p, a in zip(product, amount):
            total += self.price_map[p] * a
        if self.count % self.n == 0:
            return total * self.factor
        return float(total)