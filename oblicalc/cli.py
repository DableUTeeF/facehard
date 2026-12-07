import sys
from oblicalc.core import resolve_obliquity


def main():
    print("RESOLVED IMPACT OBLIQUITY, TARGET ANGLE, & ELEVATION ANGLE CALCULATION PROGRAM")
    print("BY NATHAN OKUN (C) (10/18/96) - Python Port")
    print()
    print("DEFINITIONS:")
    print("1) OBLIQUITY IS ZERO WHEN THE PROJECTILE HITS AT RIGHT-ANGLES ('NORMAL') (Ob)")
    print("2) EXIT ANGLE IS IN SAME PLANE AS OBLIQUITY ANGLE AND IS MEASURED FROM SAME")
    print("     NORMAL LINE, BUT OUT THE PLATE'S BACK AND ON THE OTHER SIDE OF NORMAL LINE")
    print("     IN THE SAME MANNER AS A REFRACTED BEAM OF LIGHT THROUGH A PRISM (Ex)")
    print("3) PORT (LEFT) SIDE OF TARGET LOWER THAN STARBOARD SIDE IS POSITIVE ROLL (Z)")
    print("4) BOW OF TARGET LOWER THAN STERN IS POSITIVE PITCH (Ei)")
    print("5) TARGET ANGLE OF PROJECTILE IS MEASURED CLOCKWISE FROM BOW OF TARGET SHIP (TA)")
    print("6) ROTATION ANGLE OF PLATE IS IN DECK PLANE AND IS MEASURED CLOCKWISE FROM BOW")
    print("     OF TARGET--A VERTICAL PLATE AT RIGHT ANGLES TO SHIP CENTERLINE FACING BOW")
    print("     HAS A ROTATION ANGLE OF ZERO (Rd)")
    print("7) INCLINATION ANGLE OF PLATE IS AT RIGHT ANGLES TO DECK PLANE, IS ZERO FOR A")
    print("     PLATE STANDING VERTICALLY, AND IS POSITIVE WHEN PLATE TOP OVERHANGS BOTTOM")
    print("     SO THAT PLATE FACES DOWNWARD (Id)")
    print("8) ANGLE OF FALL (ELEVATION) OF PROJECTILE IS MEASURED UP FROM OCEAN SURFACE--A")
    print("     NEGATIVE ANGLE (RISE) MEANS EITHER AN UPWARD DEFLECTION DURING PENETRATION")
    print("     FROM A POSITIVELY INCLINED (TOP OVERHANGS BOTTOM) PLATE OR A WATER IMPACT")
    print("     RICOCHET")
    print()

    # Default values
    ta = 0.0
    e = -5.0
    z = 0.0
    ei = 0.0
    rd = 0.0
    id_angle = 0.0

    while True:
        try:
            val = input(f"Enter Target      Angle TA (Deg)   (0 <= TA < 360) [{ta}]: ").strip()
            if val: ta = float(val)
            
            val = input(f"Enter Angle of Fall     E  (Deg)  (-90 <= E <= 90) [{e}]: ").strip()
            if val: e = float(val)
            
            val = input(f"Enter Roll        Angle Z  (Deg)    (-90 < Z < 90)  [{z}]: ").strip()
            if val: z = float(val)
            
            val = input(f"Enter Pitch       Angle Ei (Deg)   (-90 < Ei < 90)  [{ei}]: ").strip()
            if val: ei = float(val)
            
            val = input(f"Enter Rotation    Angle Rd (Deg)   (0 <= Rd < 360) [{rd}]: ").strip()
            if val: rd = float(val)
            
            val = input(f"Enter Inclination Angle Id (Deg) (-90 <= Id <= 90) [{id_angle}]: ").strip()
            if val: id_angle = float(val)
        except ValueError:
            print("Invalid input. Please enter numeric values.")
            continue

        results = resolve_obliquity(ta, e, z, ei, rd, id_angle)

        print()
        print("RESULTS IN DEGREES:")
        print(f"    TAd(1) = {results['tad1']:.4f}")
        print(f"    Ed(1)  = {results['ed1']:.4f}")
        print(f"    Ob(1)  = {results['ob1']:.4f}")
        print("**********")

        if results['ob1'] > 90:
            print(f"Ob(1) = {results['ob1']:.4f} against back of plate.")
            print("IF A PLATE'S BACK IS HIT, NOTHING CHANGES FOR A HOMOGENEOUS PLATE EXCEPT IT")
            print("  MIGHT BE TORN FREE OF ITS MOUNTS IF WEAKLY HELD, BUT FOR A FACE HARDENED")
            print("  PLATE THE BRITTLE FACE IS NOW A GREAT LIABILITY, SO CONSIDER THE PLATE'S")
            print("  FACE/TRANSITION LAYER AS ONLY *HALF* AS THICK AS IT REALLY IS, REDUCE THE")
            print("  PLATE'S TOTAL THICKNESS BY THIS AMOUNT, AND USE THE PENETRATION FORMULAE")
            print("  FOR THE CLOSEST HOMOGENEOUS ARMOR TYPE FOR THE BACK PENETRATION.")

        print()
        ans = input("ANOTHER RUN? (Y = Yes) [Y]: ").strip().upper()
        if ans and ans != 'Y':
            break
        
        ans = input("ALL NEW INPUTS? (Y = Yes) [Y]: ").strip().upper()
        if ans and ans != 'Y':
            # Keep Rd/Id?
            ans_same = input("SAME ARMOR PLATE POSITION (Rd & Id)? (Y = Yes) [Y]: ").strip().upper()
            if ans_same and ans_same != 'Y':
                pass # Already set to keep everything by default if we don't clear
            else:
                # Need to ask for TA, E, Z, Ei but keep Rd, Id
                # Actually my loop above already prompts with previous values
                pass
        print()


if __name__ == "__main__":
    main()
