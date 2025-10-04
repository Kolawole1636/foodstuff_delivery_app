from django.db import models

# Create your models here.


class Category(models.Model):
    name = models.CharField(max_length=30, null=False)
    description = models.CharField(max_length=50, null=False)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Categorie"


class Product(models.Model):
    name = models.CharField(max_length=30, null=False)
    categoryId = models.ForeignKey(Category, related_name="product", on_delete=models.CASCADE)
    availableQuantity = models.IntegerField(default=0)
    image = models.ImageField(upload_to='product_images')
    unitPrice = models.FloatField(default=0)
    totalPrice = models.FloatField(default=0)
    date_created = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.name


class IncomingOrder(models.Model):
    productId = models.ForeignKey(Product, default=0, related_name="incomingorder", on_delete=models.CASCADE)
    quantityPurchase = models.IntegerField()
    productPrice = models.FloatField()
    totalPrice = models.FloatField()
    supplyDate = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.productId.name


class OutgoingOrder(models.Model):
    firstName = models.CharField(max_length=50, null=False)
    lastName = models.CharField(max_length=50, null=False)
    quantityToOrder = models.IntegerField()
    email = models.EmailField()
    phoneNumber = models.IntegerField()
    hostelName = models.CharField(max_length=45, null=False)
    blockNumber = models.IntegerField(null=False)
    roomNumber = models.IntegerField(null=False)
    totalPriceBeforeDiscount = models.FloatField()
    discount = models.FloatField()
    totalPriceAfterDiscount = models.FloatField()
    OrderDate = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.firstName


class Cart(models.Model):
    productId = models.ForeignKey(Product, related_name="cart", on_delete=models.CASCADE)
    quantityToOrder = models.IntegerField()

    def __str__(self):
        return self.productId.name

