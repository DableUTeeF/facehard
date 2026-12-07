import sys
sys.path.append('/home/palm/PycharmProjects/facehard')
from facehard.projectiles.props.projectiles import get_proj_data

def test_caphd():
    #  Nation 6 (Japan)
    #  Proj 4, 5, 6 -> caphd = 1
    for p in [4, 5, 6]:
        data = get_proj_data(6, p)
        assert data['caphd'] == 1, f"Nation 6 Proj {p} caphd should be 1"

    #  Proj 7, 8, 9, 10 -> caphd = 2
    for p in [7, 8, 9, 10]:
        data = get_proj_data(6, p)
        assert data['caphd'] == 2, f"Nation 6 Proj {p} caphd should be 2"

    #  Others should be 0 (default)
    for p in [1, 2, 3]:
        data = get_proj_data(6, p)
        assert data['caphd'] == 0, f"Nation 6 Proj {p} caphd should be 0"

    #  Other nations should be 0
    for n in [1, 2, 3, 4, 5, 7, 8]:
        data = get_proj_data(n, 1)
        assert data['caphd'] == 0, f"Nation {n} Proj 1 caphd should be 0"

    print("CAPHD tests passed!")

if __name__ == "__main__":
    test_caphd()
