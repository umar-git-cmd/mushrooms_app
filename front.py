import streamlit as st
import requests


api_url = 'http://127.0.0.1:8000/predict/'

st.title('MUSHROOMS PREDICTION')

cap_shape = st.selectbox('cap_shape', ['c', 'f', 'k', 's', 'x'])
cap_surface = st.selectbox('cap_surface', ['g', 's', 'y'])
cap_color = st.selectbox('cap_color', ['c', 'e', 'g', 'n', 'p', 'r', 'u', 'w', 'y'])

bruises = st.selectbox('bruises', ['t'])
odor = st.selectbox('odor', ['c', 'f', 'l', 'm', 'n', 'p', 's', 'y'])

gill_attachment = st.selectbox('gill_attachment', ['f'])
gill_spacing = st.selectbox('gill_spacing', ['w'])
gill_size = st.selectbox('gill_size', ['n'])
gill_color = st.selectbox('gill_color', ['e', 'g', 'h', 'k', 'n', 'o', 'p', 'r', 'u', 'w', 'y'])

stalk_shape = st.selectbox('stalk_shape', ['t'])
stalk_root = st.selectbox('stalk_root', ['c', 'e', 'r'])

stalk_surface_above_ring = st.selectbox('stalk_surface_above_ring', ['k', 's', 'y'])
stalk_surface_below_ring = st.selectbox('stalk_surface_below_ring', ['k', 's', 'y'])

stalk_color_above_ring = st.selectbox('stalk_color_above_ring', ['c', 'e', 'g', 'n', 'o', 'p', 'w', 'y'])
stalk_color_below_ring = st.selectbox('stalk_color_below_ring', ['c', 'e', 'g', 'n', 'o', 'p', 'w', 'y'])

veil_type = st.selectbox('veil_type', ['p'])
veil_color = st.selectbox('veil_color', ['o', 'w', 'y'])

ring_number = st.selectbox('ring_number', ['o', 't'])
ring_type = st.selectbox('ring_type', ['f', 'l', 'n', 'p'])

spore_print_color = st.selectbox('spore_print_color', ['h', 'k', 'n', 'o', 'r', 'u', 'w', 'y'])

population = st.selectbox('population', ['c', 'n', 's', 'v', 'y'])
habitat = st.selectbox('habitat', ['g', 'l', 'm', 'p', 'u', 'w'])



data = {
    "cap_shape": cap_shape,
    "cap_surface": cap_surface,
    "cap_color": cap_color,
    "bruises": bruises,
    "odor": odor,
    "gill_attachment": gill_attachment,
    "gill_spacing": gill_spacing,
    "gill_size": gill_size,
    "gill_color": gill_color,
    "stalk_shape": stalk_shape,
    "stalk_root": stalk_root,
    "stalk_surface_above_ring": stalk_surface_above_ring,
    "stalk_surface_below_ring": stalk_surface_below_ring,
    "stalk_color_above_ring": stalk_color_above_ring,
    "stalk_color_below_ring": stalk_color_below_ring,
    "veil_color": veil_color,
    "ring_number": ring_number,
    "veil_type": veil_type,
    "ring_type": ring_type,
    "spore_print_color": spore_print_color,
    "population": population,
    "habitat": habitat
}



if st.button('Проверка'):

    try:
        answer = requests.post(api_url, json=data, timeout=10)
        if answer.status_code == 200:
            result = answer.json()
            st.success(f"Результат: {result.get('STATUS')}")
            #st.json(result)
        else:
            st.error(f'Oшибка: {answer.status_code}')
    except requests.exceptions.RequestException:
        st.error(f'Не удалось подключиться к API')