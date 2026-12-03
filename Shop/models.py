from django.db import models

class Role(models.Model):
    name = models.CharField(max_length=50, unique=True),

    class Meta:
        db_table="role"

    def __str__(self):
        return self.name

class User(models.Model):
    last_name = models.CharField(max_length=50),
    first_name = models.CharField(max_length=50),
    midle_name = models.CharField(max_length=50, blank=True),
    login=models.CharField(max_length=50, unique=True),
    role = models.ForeignKey(Role, on_delete=models.RESTRICT, db_column="role_id")

    class Meta:
        db_table="User"

    def __str__(self):
        return self.full_name

class Category(models.Model):
    name = models.CharField(max_length=50, unique=True)

    class Meta:
        db_table = "category"

    def __str__(self):
        return self.name

class SubCategory(models.Model):
    name = models.CharField(max_length=50, unique=True)
    category = models.ForeignKey(Category, on_delete=models.RESTRICT, db_column="category_id")

    class Meta:
        db_table = "sub_category"

    def __str__(self):
        return self.name

class ProductName(models.Model):
    name = models.CharField(max_length=100, unique=True)
    category = models.ForeignKey(Category, on_delete=models.RESTRICT, db_column="category_id")
    sub_category = models.ForeignKey(SubCategory, on_delete=models.RESTRICT, db_column="sub_category_id")

    class Meta:
        db_table = "product_name"

    def __str__(self):
        return self.name

class Factory(models.Model):
    name=models.CharField(max_length=50, unique=True)

    class Meta:
        db_table="factory"

    def __str__(self):
        return self.name

class Variant(models.Model):
    name=models.CharField(max_length=50, unique=True)

    class Meta:
        db_table="variant"

    def __str__(self):
        return self.name

class Product(models.Model):
    article = models.CharField(max_length=20, unique=True)
    product_name = models.ForeignKey(ProductName, on_delete=models.RESTRICT, db_column="product_name_id")
    factory = models.ForeignKey(Factory, on_delete=models.RESTRICT, db_column="factory_id")
    picture = models.CharField(max_length=255, blank=True)
    description = models.TextField(blank=True)
    material = models.CharField(max_length=255, blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)

    class Meta:
        db_table = "product"

    def __str__(self):
        return f"{self.article} — {self.product_name.name}"

class StockItem(models.Model):
    product = models.ForeignKey(Product, on_delete=models.RESTRICT, db_column="product_id")
    variant = models.ForeignKey(Variant, on_delete=models.RESTRICT, db_column="variant_id")
    quantity = models.IntegerField(default=0)

    class Meta:
        db_table = "stock_item"
        constraints  = [
            models.UniqueConstraint(fields=["product", "variant"], name="uq_stock_item"),
            models.CheckConstraint(condition=models.Q(quantity__gte=0), name="chk_stock_quantity_non_negative"),
        ]

    def __str__(self):
        return f"{self.product} / {self.variant.name}: {self.quantity}"

class Order(models.Model):
    order_number = models.CharField(max_length=20, unique=True)
    order_date = models.DateField()
    user = models.ForeignKey(User, on_delete=models.RESTRICT, db_column="user_id")

    class Meta:
        db_table = "order"

    def __str__(self):
        return f"Заказ {self.order_number} от {self.order_date}"


class OrderLine(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, db_column="order_id", related_name="lines")
    stock_item = models.ForeignKey(StockItem, on_delete=models.RESTRICT, db_column="stock_item_id")
    quantity = models.IntegerField()
    price_unit = models.DecimalField(max_digits=10, decimal_places=2)

    class Meta:
        db_table = "order_line"
        constraints  = [ models.CheckConstraint(condition=models.Q(quantity__gt=0),
                                               name="chk_orderline_quantity_positive"),
        ]

    def __str__(self):
        return f"{self.stock_item} × {self.quantity}"