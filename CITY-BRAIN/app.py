import streamlit as st
import folium
import streamlit.components.v1 as components
import osmnx as ox

st.set_page_config(
    page_title="CITY BRAIN",
    page_icon="🌆",
    layout="wide"
)

ox.settings.timeout = 180
ox.settings.user_agent = "city_brain_infomatrix_2027"

@st.cache_data(show_spinner="Загружаем границы Алматы из OpenStreetMap...")
def load_almaty_boundary():
    """Получает административную геометрию Алматы из OpenStreetMap."""
    gdf = ox.geocode_to_gdf("Almaty, Kazakhstan")
    if gdf.empty:
        raise ValueError("OpenStreetMap не вернул границы Алматы.")
    return gdf

st.title("CITY BRAIN")
st.subheader("AI-powered Urban Intelligence System")
st.caption("Исследовательская система анализа городской среды Алматы")

with st.sidebar:
    st.header("Панель управления")
    st.info("Сейчас доступен обзор города. Пилотный район выберем после аудита геоданных.")
    st.markdown("**Текущий этап:** 1 — базовая карта")
    st.markdown("**Источник границ:** OpenStreetMap")

st.markdown("### Обзор исследуемой территории")
col1, col2, col3 = st.columns(3)
col1.metric("Город", "Алматы")
col2.metric("Пилотный район", "Не выбран")
col3.metric("Этап разработки", "01 / 06")

try:
    boundary = load_almaty_boundary()
    point = boundary.geometry.iloc[0].representative_point()
    city_map = folium.Map(
        location=[point.y, point.x],
        zoom_start=11,
        tiles="OpenStreetMap",
        control_scale=True
    )

    folium.GeoJson(
        boundary.to_json(),
        name="Граница Алматы",
        style_function=lambda feature: {
            "color": "#087F8C",
            "weight": 3,
            "fillColor": "#49B6A5",
            "fillOpacity": 0.08
        },
        tooltip="Алматы, Казахстан"
    ).add_to(city_map)

    folium.LayerControl().add_to(city_map)
    components.html(city_map._repr_html_(), height=620, scrolling=False)

    with st.expander("Информация об источнике данных"):
        st.write("Источник: OpenStreetMap / Nominatim через библиотеку OSMnx.")
        st.write("Объект: географическая граница Алматы, полученная по запросу Almaty, Kazakhstan.")
        st.write("Перед исследованием необходимо проверить геометрию, дату получения и условия использования данных.")
except Exception as error:
    st.error("Не удалось загрузить границы города.")
    st.warning("Проверь подключение к интернету и попробуй перезагрузить приложение.")
    st.code(str(error))

st.divider()
st.caption("CITY BRAIN · INFOMATRIX ASIA 2027 · Прототип находится в разработке")
