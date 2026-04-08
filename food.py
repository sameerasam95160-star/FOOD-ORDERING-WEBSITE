import streamlit as st
import time
import random
from datetime import datetime

# --- SMART VERSION CHECK ---
def smart_rerun():
    if hasattr(st, "rerun"): st.rerun()
    elif hasattr(st, "experimental_rerun"): st.experimental_rerun()

# --- APP CONFIG ---
st.set_page_config(page_title="Smart Food Court", page_icon="🍱", layout="wide")

# --- CSS ---
st.markdown("""
<style>
.main { background-color: #0e1117; }

.food-card {
    padding: 20px;
    border-radius: 15px;
    background: rgba(255, 255, 255, 0.05);
    border: 1px solid rgba(255, 255, 255, 0.1);
    margin-bottom: 20px;
    text-align: center;
}

.locked-card { opacity: 0.4; filter: grayscale(1); pointer-events: none; }

.veg-badge {
    color: #2ecc71;
    border: 1px solid #2ecc71;
    padding: 2px 5px;
    border-radius: 5px;
    font-size: 10px;
}

.nonveg-badge {
    color: #e74c3c;
    border: 1px solid #e74c3c;
    padding: 2px 5px;
    border-radius: 5px;
    font-size: 10px;
}

.stButton>button {
    border-radius: 8px;
    font-weight: bold;
    width: 100%;
}

.stTextInput>div>div>input {
    border-radius: 8px;
}
</style>
""", unsafe_allow_html=True)

# --- DATA ---
if 'food_items' not in st.session_state:
    st.session_state.food_items = [
        {"name": "Chicken Burger", "price": 120, "type": "non-veg", "img": "https://images.unsplash.com/photo-1568901346375-23c9450c58cd"},
        {"name": "Chicken Pizza", "price": 250, "type": "non-veg", "img": "https://therecipemingle.com/wp-content/uploads/2025/04/salah_pu8659_BBQ_Chicken_Pizza_a_cheesy_smoky_and_slightly_ta_1d207187-119f-4bb2-8a86-42110ea48c6f_2.png"},
        {"name": "Veg Biryani", "price": 150, "type": "veg", "img": "https://i.ytimg.com/vi/Do7ZdUodDdw/maxresdefault.jpg"},
        {"name": "Veg Noodles", "price": 130, "type": "veg", "img": "https://tse4.mm.bing.net/th/id/OIP.VBJuL0TB7u1JLA16KA4ZmgHaEK"},
        {"name": "French Fries", "price": 80, "type": "veg", "img": "https://www.thestatesman.com/wp-content/uploads/2019/05/french-fries.jpg"},
        {"name": "Chicken 65", "price": 180, "type": "non-veg", "img": "https://tse2.mm.bing.net/th/id/OIP.dtM_3TqsYdv1AAy32QIs9gHaEK"},
        {"name": "Veg Manchurian", "price": 110, "type": "veg", "img": "https://static.vecteezy.com/system/resources/previews/027/905/426/non_2x/gourmet-lunch-fresh-meat-grilled-vegetable-homemade-sauce-savory-appetizer-generated-by-ai-free-photo.jpg"},
        {"name": "Chicken Biryani", "price": 140, "type": "non-veg", "img": "https://www.licious.in/blog/wp-content/uploads/2022/06/chicken-hyderabadi-biryani-01.jpg"},
        {"name": "Pasta", "price": 160, "type": "veg", "img": "https://s.lightorangebean.com/media/20240914160809/Spicy-Penne-Pasta_-done.png"},
        {"name": "Egg Fried Rice", "price": 350, "type": "non-veg", "img": "https://www.kitchensanctuary.com/wp-content/uploads/2020/04/Chicken-Fried-Rice-square-FS--600x600.jpg"},
        {"name": "Choco Brownie", "price": 90, "type": "veg", "img": "https://www.recipetocook.co.uk/wp-content/uploads/2024/02/chocolate-brownie-recipe.jpg"},
        {"name": "Mango Shake", "price": 70, "type": "veg", "img": "https://ricelifefoodie.com/wp-content/uploads/2024/07/yellow-milkshake-topped-with-whipped-cream-and-sliced-of-mango-edited.png"}
    ]

# --- STATE ---
if 'page' not in st.session_state: st.session_state.page = "login"
if 'cart' not in st.session_state: st.session_state.cart = []
if 'history' not in st.session_state: st.session_state.history = []
if 'user_name' not in st.session_state: st.session_state.user_name = ""

def get_total():
    return sum(item['price'] * item['qty'] for item in st.session_state.cart)

# --- LOGIN ---
if st.session_state.page == "login":
    st.title("🍱 Smart Food Court")
    st.subheader("Your AI-Powered Dining Assistant")

    name = st.text_input("Enter Your Name")
    if st.button("Enter Smart Court"):
        st.session_state.user_name = name if name else "Guest"
        st.session_state.page = "dashboard"
        smart_rerun()

# --- DASHBOARD ---
elif st.session_state.page == "dashboard":
    st.title("🔥 The Food Court")
    st.write(f"Enjoy your meal, **{st.session_state.user_name}**!")

    col1, col2, col3 = st.columns([2,1,1])
    with col1:
        search = st.text_input("🔍 Search Menu")
    with col2:
        budget = st.number_input("💰 Max Price (₹)", min_value=0, value=500)
    with col3:
        diet = st.selectbox("🥗 Diet Preference", ["All Items", "Veg Only", "Non-Veg"])

    st.divider()
    m_cols = st.columns(3)

    filtered_items = [
        item for item in st.session_state.food_items 
        if search.lower() in item['name'].lower() and 
        (diet == "All Items" or 
         (diet == "Veg Only" and item['type'] == 'veg') or 
         (diet == "Non-Veg" and item['type'] == 'non-veg'))
    ]

    for idx, item in enumerate(filtered_items):
        is_locked = item['price'] > budget
        with m_cols[idx % 3]:
            card_class = "food-card locked-card" if is_locked else "food-card"
            st.markdown(f'<div class="{card_class}">', unsafe_allow_html=True)
            st.image(item['img'], use_container_width=True)

            badge = '<span class="veg-badge">VEG</span>' if item['type']=='veg' else '<span class="nonveg-badge">NON-VEG</span>'
            st.markdown(f"#### {item['name']} {badge}", unsafe_allow_html=True)
            st.write(f"Price: **₹{item['price']}**")

            if is_locked:
                st.error("Over Budget")
            else:
                if st.button("Add to Tray", key=f"add_{idx}"):
                    found = False
                    for c in st.session_state.cart:
                        if c['name'] == item['name']:
                            c['qty'] += 1
                            found = True
                            break
                    if not found:
                        st.session_state.cart.append({"name": item['name'], "price": item['price'], "qty": 1})
                    st.toast(f"{item['name']} added!")

            st.markdown('</div>', unsafe_allow_html=True)

    # --- SIDEBAR ---
    with st.sidebar:
        st.header("🛒 My Tray")

        if not st.session_state.cart:
            st.write("Tray is empty...")
        else:
            for i, c in enumerate(st.session_state.cart):
                col1, col2, col3 = st.columns([3,1,1])

                col1.write(f"**{c['name']}** (x{c['qty']})")
                col2.write(f"₹{c['price']*c['qty']}")

                if col3.button("➕", key=f"inc_{i}"):
                    c['qty'] += 1
                    smart_rerun()

                if st.button("➖", key=f"dec_{i}"):
                    if c['qty'] > 1:
                        c['qty'] -= 1
                    else:
                        st.session_state.cart.pop(i)
                    smart_rerun()

            st.divider()
            st.subheader(f"Total: ₹{get_total()}")

            if st.button("Checkout", type="primary"):
                st.session_state.page = "service"
                smart_rerun()

            if st.button("Clear Tray"):
                st.session_state.cart = []
                smart_rerun()

        # --- HISTORY ---
        st.divider()
        st.header("📜 Past Orders")

        if not st.session_state.history:
            st.write("No orders yet.")
        else:
            for h in reversed(st.session_state.history):
                with st.expander(f"🧾 Order #{h['id']} - ₹{h['total']}"):
                    st.write(f"📅 {h['date']}")
                    for item in h['items']:
                        st.write(f"• {item}")

# --- SERVICE ---
elif st.session_state.page == "service":
    st.title("📍 Confirm Order")

    col_a, col_b = st.columns(2)

    with col_a:
        phone = st.text_input("Enter Mobile Number")
        service = st.selectbox("Service Type", ["Dine-In", "Takeaway"])

    with col_b:
        st.write("### Order Summary")
        for c in st.session_state.cart:
            st.write(f"• {c['name']} x{c['qty']}")
        st.write(f"**Total Amount: ₹{get_total()}**")

    st.divider()

    if st.button("Confirm & Pay", type="primary"):
        if not (phone.isdigit() and len(phone) == 10):
            st.error("Enter valid 10-digit number")
        else:
            st.session_state.order_id = random.randint(10000, 99999)
            st.session_state.page = "tracker"
            smart_rerun()

    if st.button("Go Back"):
        st.session_state.page = "dashboard"
        smart_rerun()

# --- TRACKER ---
elif st.session_state.page == "tracker":
    st.title("👨‍🍳 Kitchen Tracker")
    st.info(f"Order ID: #{st.session_state.order_id}")

    bar = st.progress(0)
    status = st.empty()

    status.write("Preparing...")
    time.sleep(2)
    bar.progress(50)

    status.write("Cooking...")
    time.sleep(3)
    bar.progress(100)

    status.success("Order Ready!")

    if not any(h['id'] == st.session_state.order_id for h in st.session_state.history):
        st.session_state.history.append({
            "id": st.session_state.order_id,
            "date": datetime.now().strftime("%I:%M %p, %d %b"),
            "total": get_total(),
            "items": [f"{i['name']} (x{i['qty']})" for i in st.session_state.cart]
        })

    if st.button("Order More"):
        st.session_state.cart = []
        st.session_state.page = "dashboard"
        smart_rerun()