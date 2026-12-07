from main import FaceHard80
from facehard.projectiles.projectiles import Temporary
from utils.navweaps_parser import get_penetration_data

if __name__ == '__main__':
    nope = [
        '__dict__',
        '__weakref__',
        '__doc__',
        '__module__',
    ]

    # for key, projectile in Temporary.GR.__dict__.items():
    #     if key in nope:
    #         continue
    #     table_name = projectile.name
    #     data = get_penetration_data(table_name)
    #     d = data.diameter
    #     wt = data.shell_props.total_weight
    #     diffs = []
    #     for item in data.ranges:
    #         r = item.range
    #         vs = item.velocity
    #         ob = item.angle_of_descent
    #         pen = item.jp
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
    #     if len(diffs) > 0:
    #         print(projectile.name, sum(diffs) / len(diffs))

    projectile = Temporary.BR._16_IN_45_BRITISH_MK1B
    table_name = projectile.name
    data = get_penetration_data(table_name)
    # 'Range', 'Angle', 'Velocity', 'British CA_PP', 'British CA_H', 'British CA_NL', 'British CA_EFF'
    d = data.diameter
    wt = data.shell_props.total_weight
    for item in data.ranges:
        r = item.range
        vs = item.velocity
        ob = item.angle_of_descent
        if r > 26:
            break
        pen = item.us
        ta = "N/A"
        vebl = 1
        vlmt = 1
        for tt in range(int(pen.ef*10) + 100, int(pen.ef*10) - 100, -1):
            ta = tt / 10
            app = FaceHard80()
            vlmt = app.run_preset(ta=ta, armr=pen.aid, proj=projectile, d=d, wt=wt, ob=ob, vs=vs)
            vebl = app.vebl
            if vlmt <= vs:
                break
        print(r, vlmt, vs, pen.ef, ta, pen.ef - ta)
