import streamlit as st

# إعداد الصفحة
st.set_page_config(page_title="من زاخو للفاو", layout="centered")

# إضافة تصميم CSS مخصص للواجهة الداكنة والبطاقات الملونة
st.markdown("""
    <style>
    /* خلفية التطبيق داكنة */
    .stApp {
        background-color: #0d1424;
        color: white;
        direction: rtl;
    }
    
    /* تنسيق العناوين */
    h1, h2, h3, p {
        text-align: center;
        color: #ffffff !important;
    }
    
    /* تحسين شكل الأزرار لتشبه البطاقات الملونة */
    div.stButton > button {
        width: 100%;
        height: 100px;
        border-radius: 18px;
        background: linear-gradient(135deg, #1e293b, #0f172a);
        color: white !important;
        font-size: 18px;
        font-weight: bold;
        border: 1px solid #334155;
        box-shadow: 0px 4px 10px rgba(0, 0, 0, 0.3);
        transition: transform 0.2s;
    }
    
    div.stButton > button:hover {
        transform: scale(1.02);
        border-color: #38bdf8;
    }
    </style>
""", unsafe_allow_html=True)

# الهيدر والعنوان
st.title("من زاخو للفاو 🇮🇶")
st.caption("كل العراق بخدمتك")

# شريط البحث
st.text_input("", placeholder="🔍 شنو تحتاج اليوم؟")

st.markdown("---")

# شبكة البطاقات (الأقسام)
col1, col2 = st.columns(2)

with col1:
    if st.button("🚨 سيارتي تعطلت\nسحب سيارات • بنجرجي • ميكانيك"):
        st.success("جاري البحث عن خدمات السيارات...")
    
    if st.button("🛒 السوق\nبيع • شراء • بضائع"):
        st.info("عرض منتجات السوق...")

with col2:
    if st.button("🏥 العيادات والأطباء\nمستشفيات • صيدليات"):
        st.info("عرض قائمة الأطباء والعيادات...")
        
    if st.button("🍔 المطاعم\nمطاعم • كافتيريات"):
        st.info("عرض قائمة المطاعم...")