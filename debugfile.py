from facehard.constants import Nation
from facehard.types import Projectile
from main import FaceHard80
from facehard.projectiles.projectiles import Temporary
from utils.navweaps_parser import get_penetration_data
from facehard.projectiles.props import ger, it, us, br, jp, fr, get_proj_data as _get_proj_data

if __name__ == '__main__':
    nope = [
        '__dict__',
        '__weakref__',
        '__doc__',
        '__module__',
    ]

    british_props = [
        br.BPR_1, br.BPR_2, br.BPR_3, br.BPR_4, br.BPR_5, br.BPR_6,
        br.BPR_7, br.BPR_8, br.BPR_9, br.BPR_10, br.BPR_11, br.BPR_12,
        br.BPR_13, br.BPR_14, br.BPR_15, br.BPR_16, br.BPR_17
    ]
    alldiffsindict = {}
    for n in british_props:
        projectile = Projectile(
            n,
            name='15"/42 gun, Mk 3A Greenboy',
            introduction_year=1,
            nation=Nation.BRITAIN,
        )

        table_name = projectile.name
        data = get_penetration_data(table_name)
        d = data.diameter
        wt = data.shell_props.total_weight
        diffs = []
        for item in data.ranges:
            r = item.range
            if r > 26:
                break
            vs = item.velocity
            ob = item.angle_of_descent
            pen = item.us
            if isinstance(pen.ef, str):
                continue
            ta = "N/A"
            vlmt = 1
            for tt in range(int(pen.ef * 10) + 100, int(pen.ef * 10) - 100, -1):
                ta = tt / 10
                app = FaceHard80()
                vlmt = app.run_preset(ta=ta, armr=pen.aid, proj=projectile, d=d, wt=wt, ob=ob, vs=vs)
                if vlmt <= vs:
                    break
            diffs.append(abs(pen.ef - ta))
        alldiffsindict[n.description] = diffs[:]
        if len(diffs) > 0:
            print(n.description, sum(diffs) / len(diffs))
    print()
    # projectile = Temporary.BR._15_IN_42_BRITISH_GREENBOY
    # table_name = projectile.name
    # data = get_penetration_data(table_name)
    # # 'Range', 'Angle', 'Velocity', 'British CA_PP', 'British CA_H', 'British CA_NL', 'British CA_EFF'
    # d = data.diameter
    # wt = data.shell_props.total_weight
    # for item in data.ranges:
    #     r = item.range
    #     vs = item.velocity
    #     ob = item.angle_of_descent
    #     if r > 26:
    #         break
    #     pen = item.br
    #     ta = "N/A"
    #     vebl = 1
    #     vlmt = 1
    #     for tt in range(int(pen.ef*10) + 100, int(pen.ef*10) - 100, -1):
    #         ta = tt / 10
    #         app = FaceHard80()
    #         vlmt = app.run_preset(ta=ta, armr=pen.aid, proj=projectile, d=d, wt=wt, ob=ob, vs=vs, wb=1802)
    #         vebl = app.vebl
    #         if vlmt <= vs:
    #             break
    #     print(r, vlmt, vs, pen.ef, ta, pen.ef - ta)
