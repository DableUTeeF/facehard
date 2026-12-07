import math
import sys
import os

from facehard.calculations import find_thickness


def print_table(
    gun_name,
    d,
    wt,
    plim,
    ald,
    bld,
    cld,
    trajectory
):
    print(f"\nTable: {gun_name}")
    header = f"{'Range':>6} {'Vel':>5} {'Ang':>4} |"
    armors = [
        (14, "Brit CA"), (20, "US ClA"), (15, "Terni"), (10, "KC n/A"), (16, "VH")
    ]
    
    for _, name in armors:
        header += f" {name:^11} |"
    print(header)
    
    sub_header = f"{'kyds':>6} {'fps':>5} {'deg':>4} |"
    for _ in armors:
        sub_header += "  H   NL  EFF |"
    print(sub_header)
    print("-" * len(sub_header))
    
    for r, vs, ob in trajectory:
        row = f"{r:6} {vs:5} {ob:4.1f} |"
        for aid, _ in armors:
            t_h = find_thickness(vs, d, ob, aid, plim, ald, bld, cld, wt, 'vhol')
            t_nl = find_thickness(vs, d, ob, aid, plim, ald, bld, cld, wt, 'vlmt')
            t_eff = find_thickness(vs, d, ob, aid, plim, ald, bld, cld, wt, 'vebl')
            
            #  Matching the " - " style for Holing if it's too close to NL or not applicable
            h_str = f"{t_h:3.1f}" if t_nl - t_h > 0.2 else " - "
            row += f" {h_str:>3} {t_nl:4.1f} {t_eff:4.1f} |"
        print(row)


def reproduce():
    #  15"/45 (380mm) French 1940 APC (FPR8)
    #  Data from raw_data/penetration/Penetration_France.html
    #  (Range kyds, Velocity fps, Angle of descent deg)
    traj_15 = [
        (0, 2723, 0.0), (2, 2607, 0.79), (4, 2493, 1.6), (6, 2357, 2.8),
        (8, 2237, 4.0), (10, 2130, 5.4), (12, 2035, 6.7), (14, 1952, 8.2),
        (16, 1861, 10.1), (18, 1771, 12.4), (20, 1708, 14.4), (22, 1646, 16.9),
        (24, 1589, 19.7), (26, 1546, 22.5), (28, 1512, 25.7), (30, 1490, 28.7),
        (32, 1479, 31.6), (34, 1475, 35.0), (36, 1482, 38.2), (38, 1496, 41.0),
        (40, 1520, 44.2), (42, 1555, 47.5), (44, 1604, 51.0), (45.6, 1668, 54.8)
    ]
    print_table(
        "15\"/45 (380mm) French 1940 APC (FPR8)",
        14.96,
        1949.0,
        1.0,
        0.00336,
        1.418,
        0.0091701,
        traj_15
    )


if __name__ == "__main__":
    reproduce()
