import streamlit as st

# 1. إعداد الصفحة
st.set_page_config(
    page_title="من زاخو للفاو",
    page_icon="🇮🇶",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# 2. تخصيص الواجهة بـ CSS لتحاكي تصميم الموبايل والبطاقات الملونة
st.markdown("""
    <style>
    /* خلفية التطبيق داكنة وجسم الصفحة */
    .stApp {
        background-color: #0b1320;
        color: #ffffff;
        direction: rtl;
        font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
    }
    
    /* إخفاء الهيدر الافتراضي لستريمليت */
    header {visibility: hidden;}
    footer {visibility: hidden;}
    
    /* الهيدر العلوي الخاص بالبرنامج */
    .custom-header {
        background: linear-gradient(180deg, #131e32 0%, #0b1320 100%);
        padding: 20px;
        border-radius: 0 0 20px 20px;
        text-align: center;
        border-bottom: 1px solid #1e293b;
        margin-bottom: 15px;
    }
    
    .header-title {
        font-size: 28px;
        font-weight: 900;
        color: #f59e0b;
        margin: 0;
        text-shadow: 0px 2px 4px rgba(0,0,0,0.5);
    }
    
    .header-subtitle {
        font-size: 14px;
        color: #94a3b8;
        background-color: rgba(255, 255, 255, 0.05);
        display: inline-block;
        padding: 4px 15px;
        border-radius: 12px;
        margin-top: 5px;
    }
    
    /* شريط العروض */
    .promo-banner {
        background: linear-gradient(90deg, #10b981 0%, #f59e0b 50%, #ef4444 100%);
        color: white;
        padding: 8px;
        border-radius: 12px;
        text-align: center;
        font-weight: bold;
        font-size: 14px;
        margin-bottom: 15px;
    }

    /* بنر التوصيل الكبير */
    .delivery-card {
        background: linear-gradient(135deg, #0d9488, #115e59);
        border-radius: 16px;
        padding: 15px;
        color: white;
        margin-bottom: 15px;
        box-shadow: 0 4px 12px rgba(0,0,0,0.3);
    }

    /* بطاقات الأقسام الملونة */
    .card-box {
        border-radius: 16px;
        padding: 15px 10px;
        text-align: center;
        color: white;
        margin-bottom: 12px;
        min-height: 110px;
        display: flex;
        flex-direction: column;
        justify-content: center;
        align-items: center;
        box-shadow: 0 4px 10px rgba(0,0,0,0.25);
        border: 1px solid rgba(255,255,255,0.1);
    }
    
    .card-title { font-size: 16px; font-weight: bold; margin-top: 5px; }
    .card-sub { font-size: 11px; opacity: 0.85; margin-top: 2px; }
    
    /* ألوان البطاقات المخصصة حسب الصورة */
    .bg-green { background: linear-gradient(135deg, #16a34a, #15803d); }
    .bg-orange { background: linear-gradient(135deg, #ea580c, #c2410c); }
    .bg-teal { background: linear-gradient(135deg, #0d9488, #0f766e); }
    .bg-purple { background: linear-gradient(135deg, #7c3aed, #6d28d9); }
    .bg-blue { background: linear-gradient(135deg, #2563eb, #1d4ed8); }
    .bg-amber { background: linear-gradient(135deg, #d97706, #b45309); }
    .bg-red { background: linear-gradient(135deg, #dc2626, #b91c1c); }
    .bg-dark-blue { background: linear-gradient(135deg, #1e3a8a, #172554); }
    
    /* بنر الإعلانات */
    .ad-banner {
        background: #111827;
        border: 1px solid #1f2937;
        border-radius: 16px;
        padding: 15px;
        text-align: center;
        margin-top: 15px;
    }
    
    /* تنسيق القائمة الجانبية Sidebar */
    [data-testid="stSidebar"] {
        background-color: #0f172a;
        color: white;
    }

    /* تنسيق أزرار ستريمليت لتلائم الواجهة */
    div.stButton > button {
        width: 100%;
        border-radius: 12px;
        background-color: #1e293b;
        color: white;
        border: 1px solid #334155;
        font-weight: bold;
    }
    div.stButton > button:hover {
        border-color: #f59e0b;
        color: #f59e0b;
    }
    </style>
""", unsafe_allow_html=True)

# 3. القائمة الجانبية (Sidebar) - مطابقة لـ "1000179089_2.jpg"
with st.sidebar:
    st.markdown("## 🕌 من زاخو للفاو")
    st.caption("كل العراق بخدمتك")
    st.write("---")
    st.button("❤️ المفضلة")
    st.button("📍 محافظتي")
    st.button("🏪 أضف محلك")
    st.button("🚚 خدمة التوصيل")
    st.button("📢 أسعار الإعلانات")
    st.button("≡ المزيد")
    st.button("📞 اتصل بنا")

# 4. شريط التنقل السفلي / اختيار الصفحة
nav_tab = st.radio(
    "",
    ["🏠 الرئيسية", "📑 الأقسام", "🚚 التوصيل", "🔔 الإشعارات", "⚙️ المزيد"],
    horizontal=True,
    label_visibility="collapsed"
)

st.write("---")

# ----------------- صفحة الرئيسية والأقسام -----------------
if nav_tab in ["🏠 الرئيسية", "📑 الأقسام"]:
    
    # الهيدر العلوي
    st.markdown("""
        <div class="custom-header">
            <div class="header-title">من زاخو للفاو 🇮🇶</div>
            <div class="header-subtitle">كل العراق بخدمتك</div>
        </div>
    """, unsafe_allow_html=True)

    # شريط العروض
    st.markdown("""
        <div class="promo-banner">
            📢 عروض خاصة • أعلن معنا مجاناً اليوم!
        </div>
    """, unsafe_allow_html=True)

    # شريط البحث
    search = st.text_input("", placeholder="🔍 شنو تحتاج اليوم؟", label_visibility="collapsed")

    # أزرار الوصول السريع
    col_a, col_b, col_c, col_d = st.columns(4)
    with col_a:
        st.button("🚨 الطوارئ\nإسعاف•شرطة")
    with col_b:
        st.button("🧭 موقعي\nتحديد الموقع")
    with col_c:
        st.button("❤️ المفضلة\nمحفوظاتك")
    with col_d:
        st.button("📍 محافظتي\nكل العراق")

    st.write("")

    # خدمة التوصيل البنر الكبير
    st.markdown("""
        <div class="delivery-card">
            <h3>🚚 خدمة التوصيل</h3>
            <p style="margin:0;">طرود وبضائع من أي محافظة لأي مكان بالعراق</p>
        </div>
    """, unsafe_allow_html=True)

    # شبكة البطاقات - الأقسام الرئيسية (3 أعمدة مثل الصورة)
    
    # السطر الأول
    c1, c2, c3 = st.columns(3)
    with c1:
        st.markdown("""
            <div class="card-box bg-dark-blue">
                <div style="font-size:24px;">🛠️</div>
                <div class="card-title">الخدمات</div>
                <div class="card-sub">كهربائي • سباك • نجار</div>
            </div>
        """, unsafe_allow_html=True)
    with c2:
        st.markdown("""
            <div class="card-box bg-green">
                <div style="font-size:24px;">💊</div>
                <div class="card-title">الصيدليات</div>
                <div class="card-sub">مذخر • توصيل أدوية</div>
            </div>
        """, unsafe_allow_html=True)
    with c3:
        st.markdown("""
            <div class="card-box bg-blue">
                <div style="font-size:24px;">🏥</div>
                <div class="card-title">العيادات</div>
                <div class="card-sub">مستشفيات • مختبرات</div>
            </div>
        """, unsafe_allow_html=True)

    # السطر الثاني
    c4, c5, c6 = st.columns(3)
    with c4:
        st.markdown("""
            <div class="card-box bg-teal">
                <div style="font-size:24px;">🏠</div>
                <div class="card-title">العقارات</div>
                <div class="card-sub">عقارات • شاليهات • مصايف</div>
            </div>
        """, unsafe_allow_html=True)
    with c5:
        st.markdown("""
            <div class="card-box bg-orange">
                <div style="font-size:24px;">⛽</div>
                <div class="card-title">الوقود</div>
                <div class="card-sub">محطات • غاز • زيوت</div>
            </div>
        """, unsafe_allow_html=True)
    with c6:
        st.markdown("""
            <div class="card-box bg-green">
                <div style="font-size:24px;">🛻</div>
                <div class="card-title">سيارتي تعطلت</div>
                <div class="card-sub">سحب سيارات • بنجرجي</div>
            </div>
        """, unsafe_allow_html=True)

    # السطر الثالث
    c7, c8, c9 = st.columns(3)
    with c7:
        st.markdown("""
            <div class="card-box bg-dark-blue">
                <div style="font-size:24px;">🎓</div>
                <div class="card-title">التعليم</div>
                <div class="card-sub">مدارس • جامعات • معاهد</div>
            </div>
        """, unsafe_allow_html=True)
    with c8:
        st.markdown("""
            <div class="card-box bg-purple">
                <div style="font-size:24px;">🏋️‍♂️</div>
                <div class="card-title">الصالات الرياضية</div>
                <div class="card-sub">نوادي • كمال أجسام</div>
            </div>
        """, unsafe_allow_html=True)
    with c9:
        st.markdown("""
            <div class="card-box bg-amber">
                <div style="font-size:24px;">💼</div>
                <div class="card-title">الوظائف</div>
                <div class="card-sub">شركات • فرص عمل</div>
            </div>
        """, unsafe_allow_html=True)

    # السطر الرابع
    c10, c11, c12 = st.columns(3)
    with c10:
        st.markdown("""
            <div class="card-box bg-amber">
                <div style="font-size:24px;">☀️</div>
                <div class="card-title">الطاقة الشمسية</div>
                <div class="card-sub">ألواح • بطاريات • إنفرترات</div>
            </div>
        """, unsafe_allow_html=True)
    with c11:
        st.markdown("""
            <div class="card-box bg-blue">
                <div style="font-size:24px;">🚗</div>
                <div class="card-title">السيارات</div>
                <div class="card-sub">بيع وشراء • دراجات</div>
            </div>
        """, unsafe_allow_html=True)
    with c12:
        st.markdown("""
            <div class="card-box bg-green">
                <div style="font-size:24px;">🚜</div>
                <div class="card-title">الزراعة</div>
                <div class="card-sub">مواشي • معدات زراعية</div>
            </div>
        """, unsafe_allow_html=True)

    # بنر أعلن معنا
    st.markdown("""
        <div class="ad-banner">
            <h3>📢 أعلن ووصل لآلاف العملاء</h3>
            <p style="color:#94a3b8; font-size:13px;">بكل محافظات العراق - الإدراج مجاني</p>
        </div>
    """, unsafe_allow_html=True)
    st.button("➕ أضف إعلانك الآن")

# ----------------- صفحة المزيد -----------------
elif nav_tab == "⚙️ المزيد":
    st.header("⚙️ المزيد")
    
    st.subheader("شارك وتفاعل")
    st.button("🔗 شارك التطبيق - خَلي غيرك يستفاد")
    st.button("🧭 موقعي - حدد موقعك على الخريطة")
    st.button("💰 إدارة الأسعار - لوحة المدير")
    
    st.subheader("تواصل معنا")
    st.button("📞 اتصل بنا: 05764180777")
    st.button("💬 واتساب - رد سريع")
    
    st.markdown("""
        <div class="ad-banner" style="text-align:right; margin-top:20px;">
            <h4>عن التطبيق</h4>
            <p style="font-size:13px; color:#94a3b8;">
            <b>من زاخو للفاو</b> – دليل عراقي شامل يجمع محلات وخدمات كل المحافظات بمكان واحد. هدفنا نوصل صاحب المحل بزبونه بأسهل طريقة.
            </p>
            <p style="font-size:11px; color:#64748b;">النسخة 1.0 • كل الحقوق محفوظة</p>
        </div>
    """, unsafe_allow_html=True)

# ----------------- صفحات التوصيل والإشعارات -----------------
elif nav_tab == "🚚 التوصيل":
    st.header("🚚 خدمة التوصيل")
    st.info("أرسل واستلم الطرود والبضائع بين أي محافظتين في العراق بسرعة وأمان.")
    st.text_input("اسم المرسل:")
    st.text_input("المحافظة والمنطقة:")
    st.text_input("رقم الهاتف:")
    st.button("طلب توصيل طرد")

elif nav_tab == "🔔 الإشعارات":
    st.header("🔔 الإشعارات")
    st.success("أهلاً بك في تطبيق من زاخو للفاو!")
    st.info("📢 عرض خاص: يمكنك إضافة محلك وإعلانك مجاناً اليوم.")