from facehard.constants import Nation
from facehard.types import Projectile
from main import FaceHard80
from facehard.projectiles.projectiles import Temporary
from utils.navweaps_parser import get_penetration_data
from facehard.projectiles.props import ger, it, us, br, jp, fr, get_proj_data as _get_proj_data


def solve_ta(target_vs, limit_type, aid, proj):
    low, high = 0.1, 60.0
    for _ in range(14):
        mid = (low + high) / 2
        app = FaceHard80()
        res_vlmt = app.run_preset(
            ta=mid,
            armr=aid,
            proj=proj,
            d=d,
            wt=wt,
            ob=ob,
            vs=vs
        )
        val = res_vlmt
        if limit_type == 'vebl':
            val = app.vebl if hasattr(app, 'vebl') else res_vlmt
        if val < target_vs:
            low = mid
        else:
            high = mid
    return (low + high) / 2


if __name__ == '__main__':
    nope = [
        '__dict__',
        '__weakref__',
        '__doc__',
        '__module__',
    ]

    # british_props = [
    #     br.BPR_1, br.BPR_2, br.BPR_3, br.BPR_4, br.BPR_5, br.BPR_6,
    #     br.BPR_7, br.BPR_8, br.BPR_9, br.BPR_10, br.BPR_11, br.BPR_12,
    #     br.BPR_13, br.BPR_14, br.BPR_15, br.BPR_16, br.BPR_17
    # ]
    # alldiffsindict = {}
    # for bpr in dir(br):
    #     if 'BPR_' not in bpr:
    #         continue
    #     n = getattr(br, bpr)
    #     projectile = Projectile(
    #         n,
    #         name='15"/42 gun, Mk 3A Greenboy',
    #         introduction_year=1,
    #         nation=Nation.BRITAIN,
    #     )
    #
    #     table_name = projectile.name
    #     data = get_penetration_data(table_name)
    #     d = data.diameter
    #     wt = data.shell_props.total_weight
    #     diffs = []
    #     for item in data.ranges:
    #         r = item.range
    #         if r > 26:
    #             break
    #         vs = item.velocity
    #         ob = item.angle_of_descent
    #         pen = item.us
    #         if isinstance(pen.ef, str):
    #             continue
    #         ta = "N/A"
    #         vlmt = 1
    #         for tt in range(int(pen.ef * 10) + 100, int(pen.ef * 10) - 100, -1):
    #             ta = tt / 10
    #             app = FaceHard80()
    #             vlmt = app.run_preset(ta=ta, armr=pen.aid, proj=projectile, d=d, wt=wt, ob=ob, vs=vs)
    #             if vlmt <= vs:
    #                 break
    #         diffs.append(abs(pen.ef - ta))
    #     alldiffsindict[n.description] = diffs[:]
    #     if len(diffs) > 0:
    #         print(bpr, n.description, sum(diffs) / len(diffs))
    print('', end='')
    # # projectile = Temporary.BR._15_IN_42_BRITISH_GREENBOY
    # projectile = Projectile(
    #     br.BPR_9,
    #     name='15"/42 gun, Mk 3A Greenboy',
    #     introduction_year=1,
    #     nation=Nation.BRITAIN,
    # )
    #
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
    #     taef = "N/A"
    #     tanl = "N/A"
    #     vebl = 1
    #     vlmt = 1
    #     for tt in range(int(pen.ef*10) + 100, int(pen.ef*10) - 100, -1):
    #         taef = tt / 10
    #         app = FaceHard80()
    #         vlmt = app.run_preset(ta=taef, armr=pen.aid, proj=projectile, d=d, wt=wt, ob=ob, vs=vs)
    #         vebl = app.vebl
    #         if vebl <= vs:
    #             break
    #     print(r, vlmt, vs, pen.ef, taef, pen.ef - taef, end=' | ')
    #     if not isinstance(pen.nl, str):
    #         for tt in range(int(pen.nl*10) + 100, int(pen.nl*10) - 100, -1):
    #             tanl = tt / 10
    #             app = FaceHard80()
    #             vlmt = app.run_preset(ta=tanl, armr=pen.aid, proj=projectile, d=d, wt=wt, ob=ob, vs=vs)
    #             vebl = app.vebl
    #             if vlmt <= vs:
    #                 break
    #         print(pen.nl, tanl, pen.nl - tanl, end='')
    #     print()

    projectile = Projectile(
        it.IPR_12,
        name='15"/42 gun, Mk 3A Greenboy',
        nation=Nation.BRITAIN,
        diameter=8.0,
        weight_total=1500.0,
        weight_body=1326.0,

    )
    solve_ta
