import sys
sys.path.append('/home/palm/PycharmProjects/facehard')
from facehard.projectiles.props.projectiles import get_proj_data

def test_parity():
    #  Test French FPR8 (4, 8)
    fpr8 = get_proj_data(4, 8)
    assert fpr8['ald'] == 0.00336
    assert fpr8['bld'] == 1.418
    assert fpr8['cld'] == 0.0091701
    assert fpr8['nsdamagl'] == 20.0
    
    #  Test US Proj 20 (1, 20)
    upr20 = get_proj_data(1, 20)
    assert upr20['critagl'] == 30.0
    assert upr20['nsdamagl'] == 30.0
    assert upr20['plim'] == 1.0
    
    #  Test German GPR8 (3, 8)
    gpr8 = get_proj_data(3, 8)
    assert gpr8['ald'] == 0.00006
    assert gpr8['apcap'] == 3
    
    #  Test British BPR9 (2, 9)
    bpr9 = get_proj_data(2, 9)
    assert bpr9['plim'] == 1.02
    assert bpr9['ald'] == 0.000454554
    
    print("Parity tests passed!")

if __name__ == "__main__":
    test_parity()
