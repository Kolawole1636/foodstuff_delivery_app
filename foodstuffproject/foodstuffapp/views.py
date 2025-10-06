from django.contrib import messages
from django.core.mail import send_mail
from django.shortcuts import render, get_object_or_404, redirect

# Create your views here.
from .models import Product, Category, IncomingOrder, OutgoingOrder, Cart


def home(request):

    all_cat = Category.objects.all()

    all_products = Product.objects.all()

    return render(request, "foodinfo.html", context={"allproducts": all_products, "cats": all_cat})


def allproducts(request):
    products = Product.objects.all()

    total_price_for_all = 0

    for product in products:
        total_price_for_all += product.totalPrice

    return render(request, "allproducts.html", context={"allproducts": products, "total_price": total_price_for_all})



def product(request, id):

    product = Product.objects.get(pk=id)

    return render(request, "product.html", context={"product": product})


def cart(request, id):

    product = Product.objects.get(pk=id)

    if request.method == "POST":
        quantity = int(request.POST['quantity'])

        if product.availableQuantity>=quantity:

            cart = Cart(productId=product,  quantityToOrder=quantity)

            cart.save()

            return redirect("carts")

        else:
            messages.error(request, f'We do not have enough products in the stock! Check the available products below')
            return render(request, "stocks.html", context={"product": product})


def carts(request):

    allcarts = Cart.objects.all()

    return render(request, "cart.html", context={"carts": allcarts})


def addcart(request, id):

    cart = Cart.objects.get(pk=id)

    cart.quantityToOrder += 1
    cart.save()

    return redirect("carts")


def removecart(request, id):

    cart = Cart.objects.get(pk=id)

    cart.quantityToOrder -= 1
    cart.save()

    return redirect("carts")


def deletecart(request, id):

    cart = Cart.objects.get(pk=id)

    cart.delete()

    return redirect("carts")




def searchproduct(request, id):

    cat = Category.objects.get(pk=id)


    #cat_name = get_object_or_404(Category, name=cat.name)

    products = Product.objects.filter(categoryId__exact=cat)

    return render(request, 'searchproduct.html', {"products": products})


def purchase(request):

    if request.method == "POST":
        fname = request.POST['fname']
        lname = request.POST['lname']
        email = request.POST['email']
        number = request.POST['number']
        hostel = request.POST['hostel']
        block = request.POST['block']
        room = request.POST['room']

        products_in_cart = Cart.objects.all()

        total_amount = 0
        discount = 0

        list_of_product = {}

        for cart_product in products_in_cart:
            list_of_product[cart_product.productId.name] = cart_product.quantityToOrder

            total_price_before_discount = cart_product.quantityToOrder * cart_product.productId.unitPrice  # 5000

            total_price_after_discount = 0

            total_amount += total_price_before_discount

            order = OutgoingOrder(firstName=fname, lastName=lname, email=email, phoneNumber=number, hostelName=hostel,
                                  roomNumber=room, blockNumber=block, totalPriceBeforeDiscount=total_price_before_discount,
                                  discount=discount, totalPriceAfterDiscount=total_price_after_discount,quantityToOrder=cart_product.quantityToOrder)
            order.save()


            product = cart_product.productId
            product.availableQuantity = product.availableQuantity - cart_product.quantityToOrder
            product.totalPrice = product.availableQuantity * product.unitPrice
            product.save()

        if total_amount < 5000:
            discount = 0
            total_amount = total_amount

        elif 5000 < total_amount < 7000:
            discount = 10
            total_amount = total_amount - (total_amount * 0.1)

        elif 7000 < total_amount < 10000:
            discount = 15
            total_amount = total_amount - (total_amount * 0.15)

        elif 10000 < total_amount < 13000:
            discount = 20
            total_amount = total_amount - (total_amount * 0.2)

        elif 13000 < total_amount < 17000:
            discount = 25
            total_amount = total_amount - (total_amount * 0.25)

        else:
            discount = 30
            total_amount = total_amount - (total_amount * 0.3)

        subject = f' Order Message '
        message = f'Order Information\n' \
                  f' quantities of {list_of_product}\n ' \
                  f'The total price after {discount}% discount is #{total_amount} \n' \
                  f'Customer Information\n' \
                  f'First Name: {fname}\n' \
                  f'Last Name: {lname}\n' \
                  f'Phone Number: {number}\n' \
                  f'Email: {email}\n' \
                  f'Hostel Name: {hostel}\n' \
                  f'Block Number: {block}\n' \
                  f'Room Number: {room}\n'

        recipient_list = ["ilelaboyeridwan@gmail.com", email]  # Replace with recipient email(s)

        send_mail(
            subject,
            message,
            'rilelaboye@gmail.com',  # (matches EMAIL_HOST_USER)
            recipient_list,
            fail_silently=False,  # Raise error if sending fails
        )

        for item in products_in_cart:
            item.delete()




        messages.info(request, f'Your Order Has Been Made Successfully! You Will Get Your Foodstuff Soon! Thanks')
        return redirect("home")

    return render(request, "purchase.html")






def alloutgoingorders(request):
    orders = OutgoingOrder.objects.all()
    return render(request, "alloutgoingorders.html", context={"orders": orders})


def createincomingorder(request):

    products = Product.objects.all()

    if request.method == "POST":

        product_name = request.POST['pname']
        quantity = int(request.POST['quantity'])

        product_name = get_object_or_404(Product, name=product_name)

        total_price = quantity * product_name.unitPrice

        order = IncomingOrder(productId=product_name, quantityPurchase=quantity,
                              productPrice=product_name.unitPrice, totalPrice=total_price)
        order.save()

        product = order.productId
        product.availableQuantity = product.availableQuantity + quantity
        product.totalPrice = product.availableQuantity * product.unitPrice
        product.save()

        return redirect("allincomingorders")

    return render(request, "createincomingorder.html", context={"products": products})


def allincomingorders(request):
    orders = IncomingOrder.objects.all()
    return render(request, "allincomingorders.html", context={"orders": orders})


