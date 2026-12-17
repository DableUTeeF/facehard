import json
import wasmpkg

file_list = [
    "naval_gun_form_factors.json",
    "naval_gun_list.json",
    "naval_gun_range_tables.json",
]

if __name__ == '__main__':

    datas = [json.load(open(f)) for f in file_list]
    outs = []
    for a, b, c in zip(*datas):
        d = {**a, **b, **c}

        result = instance.exports(store)["my_function"](store, 10)

        t = template.format(
            rt=d['rt'],
            ship=d['ship'],
            nation=d['country'],
            wt=d['projectile_weight_kg']*2.20462,
            mv=d['initial_muzzle_velocity_m_s']*3.28084,
            form_factor=d['values'][0][1],
        )
        t = t.replace('||', '}')
        t = t.replace('|', '{')
        outs.append(t)
        print(t)
