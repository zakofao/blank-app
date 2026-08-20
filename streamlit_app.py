import streamlit as st

st.set_page_config(page_title="من زاخو للفاو", layout="centered")

st.title("من زاخو للفاو 🇮🇶")
st.write("أهلاً بك في تطبيق الخدمات العراقية الشامل")

st.subheader("اختر الخدمة المطلوبة:")

col1, col2 = st.columns(2)

with col1:
    if st.button("🚗 سيارتي تعطلت", use_container_width=True):
        st.success("جاري البحث عن أقرب سحب سيارات...")
    if st.button("🏥 العيادات والأطباء", use_container_width=True):
        st.info("عرض قائمة العيادات المتاحة...")

with col2:
    if st.button("💊 الصيدليات الخافرة", use_container_width=True):
        st.info("عرض الصيدليات القريبة...")
    if st.button("🏠 العقارات والمنازل", use_container_width=True):
        st.info("عرض المكاتب العقارية...")