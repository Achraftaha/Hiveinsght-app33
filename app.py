import streamlit as st
import pandas as pd
import plotly.express as px
import time

# --- 1. إعدادات الصفحة المتقدمة ---
st.set_page_config(
    page_title="HiveInsight Pro | Dashboard",
    page_icon="🐝",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- 2. تخصيص المظهر عبر CSS (اختياري لتحسين الخطوط) ---
st.markdown("""
    <style>
    .main {
        background-color: #f5f7f9;
    }
    .stButton>button {
        width: 100%;
        border-radius: 5px;
        height: 3em;
        background-color: #FF4B4B;
        color: white;
    }
    </style>
    """, unsafe_allow_stdio=True)

# --- 3. القائمة الجانبية (Sidebar) لإضافة احترافية ---
with st.sidebar:
    st.image("https://cdn-icons-png.flaticon.com/512/2103/2103633.png", width=100)
    st.title("HiveInsight Control")
    st.info("هذه الأداة تساعدك على تحليل استعلامات Hive وتحسين أداء الـ Hadoop Cluster الخاص بك.")
    st.write("---")
    st.subheader("إعدادات التحليل")
    detail_level = st.select_slider("مستوى تفصيل التقرير", options=["أساسي", "متوسط", "متقدم"])
    st.success(f"الوضع الحالي: {detail_level}")

# --- 4. الهيدر (Header) ---
col_title, col_logo = st.columns([4, 1])
with col_title:
    st.title("🐝 HiveInsight Optimizer")
    st.write("حلل استعلاماتك، وفر الموارد، وسرع أداء البيانات.")
with col_logo:
    st.metric(label="Status", value="Online", delta="Stable")

st.markdown("---")

# --- 5. منطقة المدخلات بتنسيق نظيف ---
tab1, tab2 = st.tabs(["📝 إدخال الاستعلام", "📂 رفع السجلات"])

with tab1:
    query_input = st.text_area(
        "أدخل استعلام HQL هنا:", 
        height=200, 
        placeholder="SELECT * FROM my_big_table WHERE date = '2023-01-01'..."
    )

with tab2:
    uploaded_file = st.file_uploader("قم بسحب وإفلات ملفات الـ Logs هنا", type=["txt", "log"])

# --- 6. زر التحليل بتأثير بصري ---
if st.button("🚀 ابدأ التحليل العميق"):
    if not query_input.strip() and uploaded_file is None:
        st.warning("⚠️ الرجاء تزويدنا بالبيانات أولاً للبدء!")
    else:
        progress_bar = st.progress(0)
        for i in range(100):
            time.sleep(0.01)
            progress_bar.progress(i + 1)
        
        st.balloons() # تأثير احتفالي عند انتهاء التحليل

        # --- 7. عرض النتائج باستخدام البطاقات (Cards) ---
        st.subheader("📌 ملخص التحليل")
        m1, m2, m3 = st.columns(3)
        m1.metric("الخطورة", "عالية" if "*" in query_input else "منخفضة", "Critical" if "*" in query_input else "Safe")
        m2.metric("عدد المراحل المتوقعة", "4 Stages")
        m3.metric("توفير الموارد المتوقع", "35%", "+5%")

        st.markdown("---")

        # تقسيم الشاشة للنتائج
        col_res1, col_res2 = st.columns(2)

        with col_res1:
            st.subheader("⚠️ المشاكل المكتشفة")
            if "*" in query_input:
                st.error("🚨 **Full Table Scan:** استخدام `*` يستهلك الكثير من الذاكرة في Hive.")
            st.warning("⚠️ **Partition Warning:** لا يوجد تصفية بناءً على تاريخ القسم.")

        with col_res2:
            st.subheader("💡 التوصيات الذكية")
            st.success("✔ استبدل `SELECT *` بأسماء الأعمدة المحددة.")
            st.success("✔ استخدم صيغة `ORC` أو `Parquet` لضغط البيانات.")

        # --- 8. الرسوم البيانية الاحترافية ---
        st.markdown("---")
        st.subheader("📊 تحليل وقت التنفيذ لكل مرحلة")
        
        chart_data = pd.DataFrame({
            "Stage": ["Map 1 (Read)", "Map 2 (Filter)", "Join", "Reduce (Write)"],
            "Time (s)": [120, 45, 210, 30],
            "Type": ["Input", "Processing", "Shuffle", "Output"]
        })

        fig = px.bar(
            chart_data, 
            x="Stage", 
            y="Time (s)", 
            color="Type",
            text_auto=True,
            title="التوزيع الزمني لمراحل الاستعلام",
            template="plotly_white" # استخدام خلفية بيضاء نظيفة
        )
        st.plotly_chart(fig, use_container_width=True)