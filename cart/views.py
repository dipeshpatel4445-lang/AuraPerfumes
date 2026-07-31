from django.shortcuts import render, redirect, get_object_or_404
# Category મોડેલ ઉમેર્યું
from products.models import Perfume, Category 
from .models import CartItem
from twilio.rest import Client

def _get_session_key(request):
    if not request.session.session_key:
        request.session.create()
    return request.session.session_key

def add_to_cart(request, perfume_id):
    perfume = get_object_or_404(Perfume, id=perfume_id)
    session_key = _get_session_key(request)

    cart_item, created = CartItem.objects.get_or_create(
        session_key=session_key,
        perfume=perfume,
    )
    if not created:
        cart_item.quantity += 1
        cart_item.save()

    return redirect('cart:cart_detail')


def cart_detail(request):
    session_key = _get_session_key(request)
    cart_items = CartItem.objects.filter(session_key=session_key)

    subtotal = sum(item.get_total() for item in cart_items)
    tax_amount = round(float(subtotal) * 0.18, 2)
    grand_total = float(subtotal) + tax_amount

    context = {
        'cart_items': cart_items,
        'subtotal': subtotal,
        'tax_amount': tax_amount,
        'grand_total': round(grand_total, 2)
    }
    return render(request, 'cart.html', context)


def cart_increase(request, item_id):
    cart_item = get_object_or_404(CartItem, id=item_id)
    cart_item.quantity += 1
    cart_item.save()
    return redirect('cart:cart_detail')


def cart_decrease(request, item_id):
    cart_item = get_object_or_404(CartItem, id=item_id)
    if cart_item.quantity > 1:
        cart_item.quantity -= 1
        cart_item.save()
    else:
        cart_item.delete()
    return redirect('cart:cart_detail')


def cart_remove(request, item_id):
    cart_item = get_object_or_404(CartItem, id=item_id)
    cart_item.delete()
    return redirect('cart:cart_detail')


def checkout(request):
    session_key = _get_session_key(request)
    cart_items = CartItem.objects.filter(session_key=session_key)

    if not cart_items.exists():
        return redirect('cart:cart_detail')

    subtotal = sum(item.get_total() for item in cart_items)
    tax_amount = round(float(subtotal) * 0.18, 2)
    grand_total = float(subtotal) + tax_amount

    context = {
        'cart_items': cart_items,
        'subtotal': subtotal,
        'tax_amount': tax_amount,
        'grand_total': round(grand_total, 2)
    }
    return render(request, 'checkout.html', context)


# --- ઓટોમેટિક WhatsApp મેસેજ મોકલવા માટેનું ફંક્શન ---
def send_whatsapp_order_alert(order_msg, to_number):
    try:
        account_sid = 'ACbec49e201f936c40768ee53250828122' 
        auth_token = 'd5519dd7bfc901236930fe506bfb5339'   
        
        client = Client(account_sid, auth_token)

        from_whatsapp = 'whatsapp:+14155238886'

        # ૧. દુકાનદારને મેસેજ મોકલો
        client.messages.create(
            body=order_msg,
            from_=from_whatsapp,
            to='whatsapp:+918128364912'
        )

        # ૨. ગ્રાહકને પણ મેસેજ મોકલો
        if to_number:
            client.messages.create(
                body=f"🎉 *Order Confirmed - Aura Perfumes*\n\n{order_msg}",
                from_=from_whatsapp,
                to=f'whatsapp:+91{to_number}'
            )
    except Exception as e:
        print("WhatsApp Notification Error:", e)

def place_order(request):
    if request.method == 'POST':
        first_name = request.POST.get('first_name', '')
        last_name = request.POST.get('last_name', '')
        email = request.POST.get('email', '')
        address = request.POST.get('address', '')
        city = request.POST.get('city', '')
        state = request.POST.get('state', '')
        pin_code = request.POST.get('pin_code', '')
        phone = request.POST.get('phone', '')
        payment_method = request.POST.get('payment_option', 'Cash On Delivery')

        session_key = _get_session_key(request)
        cart_items = CartItem.objects.filter(session_key=session_key)

        if not cart_items.exists():
            return redirect('cart:cart_detail')

        items_text = ""
        subtotal = 0
        for item in cart_items:
            item_total = item.get_total()
            subtotal += item_total
            items_text += f"- {item.perfume.title} ({item.quantity}x) - Rs.{item_total}\n"

        tax_amount = round(float(subtotal) * 0.18, 2)
        grand_total = round(float(subtotal) + tax_amount, 2)

        raw_message = (
            "🛍️ NEW ORDER RECEIVED!\n"
            "-----------------------------------\n"
            f"Customer: {first_name} {last_name}\n"
            f"Phone: {phone}\n"
            f"Address: {address}, {city}, {state} - {pin_code}\n\n"
            f"Items:\n{items_text}\n"
            f"Total Amount: Rs.{grand_total} ({payment_method})"
        )

        # બેકએન્ડથી ઓટોમેટિક વોટ્સએપ મેસેજ સેન્ડ થશે
        send_whatsapp_order_alert(raw_message, phone)

        # કાર્ટ ખાલી કરવું
        cart_items.delete()

        # ઓર્ડર સક્સેસ પેજ બતાવવું
        return render(request, 'order_success.html', {
            'customer_name': f"{first_name} {last_name}",
            'grand_total': grand_total
        })

    return redirect('cart:cart_detail')


# --- Perfume List Section with Category & Price Filter ---
def perfume_list(request):
    perfumes = Perfume.objects.all()
    categories = Category.objects.all()

    category_slug = request.GET.get('category')
    price_range = request.GET.get('price_range')

    # Category Filter
    if category_slug:
        perfumes = perfumes.filter(category__slug=category_slug)

    # Price Filter Logic
    if price_range == '0-1000':
        perfumes = perfumes.filter(price__lte=1000)
    elif price_range == '1000-1500':
        perfumes = perfumes.filter(price__gte=1000, price__lte=1500)
    elif price_range == '1500-2500':
        perfumes = perfumes.filter(price__gte=1500, price__lte=2500)
    elif price_range == '2500-above':
        perfumes = perfumes.filter(price__gte=2500)

    context = {
        'perfumes': perfumes,
        'categories': categories,
    }
    return render(request, 'perfume_list.html', context)