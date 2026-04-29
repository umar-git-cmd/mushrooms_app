from fastapi import FastAPI
import joblib
import uvicorn
from pydantic import BaseModel


mushrooms_app = FastAPI()


model = joblib.load('mushrooms_model.pkl')
scaler = joblib.load('mushrooms_scaler.pkl')





class MushroomsSchema(BaseModel):
    cap_shape: str
    cap_surface: str
    cap_color: str
    bruises: str
    odor: str
    gill_attachment: str
    gill_spacing: str
    gill_size: str
    gill_color: str
    stalk_shape: str
    stalk_root: str
    stalk_surface_above_ring: str
    stalk_surface_below_ring: str
    stalk_color_above_ring: str
    stalk_color_below_ring: str
    veil_type: str
    veil_color: str
    ring_number: str
    ring_type: str
    spore_print_color: str
    population: str
    habitat: str


@mushrooms_app.post('/predict')
async def musrhooms_pred(mushrooms: MushroomsSchema):
    mushrooms_dict = mushrooms.model_dump()

    cap_shape = mushrooms_dict.pop('cap_shape')

    cap_shape1_0 = [
        1 if cap_shape == 'c' else 0,
        1 if cap_shape == 'f' else 0,
        1 if cap_shape == 'k' else 0,
        1 if cap_shape == 's' else 0
    ]


    cap_surface = mushrooms_dict.pop('cap_surface')
    cap_surface1_0 = [
        1 if cap_surface == 'f' else 0,
        1 if cap_surface == 'g' else 0,
        1 if cap_surface == 'y' else 0,
        1 if cap_surface == 's' else 0
    ]

    cap_color = mushrooms_dict.pop('cap_color')
    cap_color_1_0 = [
        1 if cap_color == 'c' else 0,
        1 if cap_color == 'e' else 0,
        1 if cap_color == 'g' else 0,
        1 if cap_color == 'n' else 0,
        1 if cap_color == 'p' else 0,
        1 if cap_color == 'r' else 0,
        1 if cap_color == 'u' else 0,
        1 if cap_color == 'w' else 0,
        1 if cap_color == 'y' else 0
    ]

    bruises = mushrooms_dict.pop('bruises')
    bruises_1_0 = [
        1 if bruises == 't' else 0
    ]

    odor = mushrooms_dict.pop('odor')
    odor_1_0 = [
        1 if odor == 'c' else 0,
        1 if odor == 'f' else 0,
        1 if odor == 'l' else 0,
        1 if odor == 'm' else 0,
        1 if odor == 'n' else 0,
        1 if odor == 'p' else 0,
        1 if odor == 's' else 0,
        1 if odor == 'y' else 0
    ]

    gill_attachment = mushrooms_dict.pop('gill_attachment')
    gill_attachment_1_0 = [
        1 if gill_attachment == 'f' else 0
    ]

    gill_spacing = mushrooms_dict.pop('gill_spacing')
    gill_spacing_1_0 = [
        1 if gill_spacing == 'w' else 0
    ]

    gill_size = mushrooms_dict.pop('gill_size')
    gill_size_1_0 = [
        1 if gill_size == 'n' else 0
    ]

    gill_color = mushrooms_dict.pop('gill_color')
    gill_color_1_0 = [
        1 if gill_color == 'e' else 0,
        1 if gill_color == 'g' else 0,
        1 if gill_color == 'h' else 0,
        1 if gill_color == 'k' else 0,
        1 if gill_color == 'n' else 0,
        1 if gill_color == 'o' else 0,
        1 if gill_color == 'p' else 0,
        1 if gill_color == 'r' else 0,
        1 if gill_color == 'u' else 0,
        1 if gill_color == 'w' else 0,
        1 if gill_color == 'y' else 0
    ]

    stalk_shape = mushrooms_dict.pop('stalk_shape')
    stalk_shape_1_0 = [
        1 if stalk_shape == 't' else 0
    ]

    stalk_root = mushrooms_dict.pop('stalk_root')
    stalk_root_1_0 = [
        1 if stalk_root == 'c' else 0,
        1 if stalk_root == 'e' else 0,
        1 if stalk_root == 'r' else 0
    ]

    stalk_surface_above_ring = mushrooms_dict.pop('stalk_surface_above_ring')
    stalk_surface_above_ring_1_0 = [
        1 if stalk_surface_above_ring == 'k' else 0,
        1 if stalk_surface_above_ring == 's' else 0,
        1 if stalk_surface_above_ring == 'y' else 0
    ]

    stalk_surface_below_ring = mushrooms_dict.pop('stalk_surface_below_ring')
    stalk_surface_below_ring_1_0 = [
        1 if stalk_surface_below_ring == 'k' else 0,
        1 if stalk_surface_below_ring == 's' else 0,
        1 if stalk_surface_below_ring == 'y' else 0
    ]

    stalk_color_above_ring = mushrooms_dict.pop('stalk_color_above_ring')
    stalk_color_above_ring_1_0 = [
        1 if stalk_color_above_ring == 'c' else 0,
        1 if stalk_color_above_ring == 'e' else 0,
        1 if stalk_color_above_ring == 'g' else 0,
        1 if stalk_color_above_ring == 'n' else 0,
        1 if stalk_color_above_ring == 'o' else 0,
        1 if stalk_color_above_ring == 'p' else 0,
        1 if stalk_color_above_ring == 'w' else 0,
        1 if stalk_color_above_ring == 'y' else 0
    #umar_krgz
    ]

    stalk_color_below_ring = mushrooms_dict.pop('stalk_color_below_ring')
    stalk_color_below_ring_1_0 = [
        1 if stalk_color_below_ring == 'c' else 0,
        1 if stalk_color_below_ring == 'e' else 0,
        1 if stalk_color_below_ring == 'g' else 0,
        1 if stalk_color_below_ring == 'n' else 0,
        1 if stalk_color_below_ring == 'o' else 0,
        1 if stalk_color_below_ring == 'p' else 0,
        1 if stalk_color_below_ring == 'w' else 0,
        1 if stalk_color_below_ring == 'y' else 0
    ]

    veil_color = mushrooms_dict.pop('veil_color')
    veil_color_1_0 = [
        1 if veil_color == 'o' else 0,
        1 if veil_color == 'w' else 0,
        1 if veil_color == 'y' else 0
    ]

    ring_number = mushrooms_dict.pop('ring_number')
    ring_number_1_0 = [
        1 if ring_number == 'o' else 0,
        1 if ring_number == 't' else 0
    ]

    ring_type = mushrooms_dict.pop('ring_type')
    ring_type_1_0 = [
        1 if ring_type == 'f' else 0,
        1 if ring_type == 'l' else 0,
        1 if ring_type == 'n' else 0,
        1 if ring_type == 'p' else 0
    ]

    spore_print_color = mushrooms_dict.pop('spore_print_color')
    spore_print_color_1_0 = [
        1 if spore_print_color == 'h' else 0,
        1 if spore_print_color == 'k' else 0,
        1 if spore_print_color == 'n' else 0,
        1 if spore_print_color == 'o' else 0,
        1 if spore_print_color == 'r' else 0,
        1 if spore_print_color == 'u' else 0,
        1 if spore_print_color == 'w' else 0,
        1 if spore_print_color == 'y' else 0
    ]

    population = mushrooms_dict.pop('population')
    population_1_0 = [
        1 if population == 'c' else 0,
        1 if population == 'n' else 0,
        1 if population == 's' else 0,
        1 if population == 'v' else 0,
        1 if population == 'y' else 0
    ]

    habitat = mushrooms_dict.pop('habitat')
    habitat_1_0 = [
        1 if habitat == 'g' else 0,
        1 if habitat == 'l' else 0,
        1 if habitat == 'm' else 0,
        1 if habitat == 'p' else 0,
        1 if habitat == 'u' else 0,
        1 if habitat == 'w' else 0
    ]
    veil_type = mushrooms_dict.pop('veil_type')

    data = (
            cap_shape1_0 + cap_surface1_0 +
            cap_color_1_0 +
            bruises_1_0 +
            odor_1_0 +
            gill_attachment_1_0 +
            gill_spacing_1_0 +
            gill_size_1_0 +
            gill_color_1_0 +
            stalk_shape_1_0 +
            stalk_root_1_0 +
            stalk_surface_above_ring_1_0 +
            stalk_surface_below_ring_1_0 +
            stalk_color_above_ring_1_0 +
            stalk_color_below_ring_1_0 +
            veil_color_1_0 +
            ring_number_1_0 +
            ring_type_1_0 +
            spore_print_color_1_0 +
            population_1_0 +  habitat_1_0
    )
    scaled_data = scaler.transform([data])
    pred = model.predict(scaled_data)[0]
    if pred == 1:
        return {'STATUS': 'Ядовитый'}

    else:
        return {'STATUS': 'Сьедобный'}


if __name__ == '__main__':
    uvicorn.run(mushrooms_app, host='127.0.0.1', port=8000)


