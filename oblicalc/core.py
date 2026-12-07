import math


def resolve_obliquity(
    ta,
    e,
    z,
    ei,
    rd,
    id_angle
):
    """
    Calculates resolved impact obliquity and other parameters.
    
    Args:
        ta (float): Target Angle (Deg) (0 <= TA < 360) - clockwise from bow.
        e (float): Angle of Fall (Deg) (-90 <= E <= 90) - up from ocean surface.
        z (float): Roll Angle (Deg) (-90 < Z < 90) - Port side lower is positive.
        ei (float): Pitch Angle (Deg) (-90 < Ei < 90) - Bow lower is positive.
        rd (float): Rotation Angle (Deg) (0 <= Rd < 360) - clockwise from bow.
        id_angle (float): Inclination Angle (Deg) (-90 <= Id <= 90) - top overhangs bottom is positive.
        
    Returns:
        dict: Results containing ob1 (Obliquity), ed1 (Resolved Elevation), tad1 (Resolved Target Angle).
    """
    
    # 1. Coordinate System (Ship at Rest):
    # X axis: Bow (Forward)
    # Y axis: Starboard (Right)
    # Z axis: Up (Vertical)
    
    # 2. ProjectileProps Velocity Vector (In World Coordinates, initially)
    # TA is clockwise from Bow. E is up from horizontal.
    # We'll use Ship-relative coordinates but assume ship at rest first.
    # Note: Nathan Okun's TA is clockwise from Bow.
    # E is positive UP.
    
    # ProjectileProps vector (pointing towards target) - Direction OF TRAVEL
    # We want the vector the projectile is moving ALONG.
    # For TA=0 (from bow), it's moving towards stern? 
    # Usually TA is the angle from which the shell is coming.
    # "TARGET ANGLE OF PROJECTILE IS MEASURED CLOCKWISE FROM BOW OF TARGET SHIP"
    # If TA=0, shell is coming from dead ahead.
    
    ta_rad = math.radians(ta)
    e_rad = math.radians(e)
    
    # V_proj (unit vector):
    # If TA=0, shell comes from Bow (X+ direction). Vector is (-1, 0, sin(E))?
    # No, let's define the vector pointing FROM the ship TO the source of the shell,
    # or better, the direction of the shell's movement.
    # If shell comes from TA=0, it moves in -X direction.
    
    # Movement vector V:
    vx = -math.cos(e_rad) * math.cos(ta_rad)
    vy = -math.cos(e_rad) * math.sin(ta_rad)
    vz = math.sin(e_rad) # E is positive UP, so if E is negative (angle of fall), it's falling.
    # Wait: "ANGLE OF FALL (ELEVATION) ... NEGATIVE ANGLE (RISE) MEANS EITHER UPWARD DEFLECTION ... OR WATER IMPACT RICOCHET"
    # This implies E is positive for FALLING? 
    # "ANGLE OF FALL (ELEVATION) ... IS MEASURED UP FROM OCEAN SURFACE"
    # Usually "Angle of Fall" is the absolute value of the downward angle.
    # If it is measured UP, then a shell falling at 20 degrees has E = -20.
    # Let's re-read: "NEGATIVE ANGLE (RISE) MEANS ... UPWARD".
    # So E > 0 is UP, E < 0 is DOWN.
    # A shell falling hits the ship from above, so its Z component is negative.
    # vz = math.sin(e_rad) is correct if E is measured UP.
    
    # 3. Plate Normal Vector (In Ship Coordinates at Rest)
    # Rd is rotation in deck plane, clockwise from bow.
    # Id is inclination, positive if top overhangs bottom (faces down).
    # Normal vector N of a vertical plate facing Bow (Rd=0, Id=0) points Forward (X+).
    
    rd_rad = math.radians(rd)
    id_rad = math.radians(id_angle)
    
    # Normal vector N:
    # If Id=0 (vertical), nx = cos(Rd), ny = sin(Rd), nz = 0
    # If Id > 0 (top overhangs), it tilts DOWN.
    nx = math.cos(id_rad) * math.cos(rd_rad)
    ny = math.cos(id_rad) * math.sin(rd_rad)
    nz = -math.sin(id_rad) # Positive Id means top overhangs -> Normal points slightly down.
    
    # 4. Apply Ship Roll (Z) and Pitch (Ei)
    # Z (Roll): Port side lower is positive. 
    # Port is Y-. If Port is low, the ship rolls towards Port.
    # This is a rotation around the X axis.
    # Roll Z+: Port (Y-) goes down, Starboard (Y+) goes up. 
    # This is a counter-clockwise rotation around X if looking from bow?
    # Standard: Roll positive to Starboard. 
    # Okun's Z: "PORT (LEFT) SIDE ... LOWER ... IS POSITIVE ROLL".
    # That means Z+ is roll to PORT.
    
    # Ei (Pitch): "BOW ... LOWER ... IS POSITIVE PITCH".
    # That means Ei+ is pitch DOWN. Rotation around Y axis.
    
    z_rad = math.radians(z)
    ei_rad = math.radians(ei)
    
    def rotate_ship(v):
        x, y, z_coord = v
        
        # Pitch (Ei): Bow (X+) goes down. 
        # Rotation around Y axis. 
        # x' = x*cos(Ei) - z*sin(Ei)
        # z' = x*sin(Ei) + z*cos(Ei)
        # (Assuming Ei+ is Bow Down)
        x1 = x * math.cos(ei_rad) - z_coord * math.sin(ei_rad)
        y1 = y
        z1 = x * math.sin(ei_rad) + z_coord * math.cos(ei_rad)
        
        # Roll (Z): Port (Y-) goes down.
        # Rotation around X axis.
        # y' = y*cos(Z) + z*sin(Z)
        # z' = -y*sin(Z) + z*cos(Z)
        x2 = x1
        y2 = y1 * math.cos(z_rad) + z1 * math.sin(z_rad)
        z2 = -y1 * math.sin(z_rad) + z1 * math.cos(z_rad)
        
        return (x2, y2, z2)

    # Note: ProjectileProps vector is in World coords. Ship is tilted.
    # To find the relative vector, we can either tilt the ship or rotate the projectile vector 
    # by the NEGATIVE of ship's tilt.
    # But wait, Rd and Id are SHIP relative (deck plane).
    # So the Plate Normal N is already in Ship coordinates.
    # The ProjectileProps vector V is in World coordinates.
    # To get Obliquity, we need both in the same coordinate system.
    # Let's move V to Ship coordinates.
    
    # Ship-to-World Rotation Matrix R:
    # V_world = R * V_ship
    # V_ship = R_inv * V_world = R_transpose * V_world
    
    # R_pitch (Ei):
    # [ cos Ei   0   sin Ei ]  (Bow X+ goes to World-Z+) -> Wait, Bow Down is Ei+
    # If Bow Down, X+ goes to World-Z-. 
    # Let's use standard rotation matrices.
    
    # R_roll (Z): Port (Y-) Down is Z+.
    # This means Starboard (Y+) Up.
    
    # Let's rotate the Plate Normal N from Ship to World coords instead.
    # It might be easier to reason.
    
    # N_ship = (nx, ny, nz)
    # N_world = R_pitch_inv(R_roll_inv(N_ship)) ? No, R_roll(R_pitch(N_ship))
    
    # Let's re-define rotate_ship to be Ship -> World
    # Pitch Ei+ (Bow Down):
    # x_w = x_s * cos(Ei) + z_s * sin(Ei)
    # z_w = -x_s * sin(Ei) + z_s * cos(Ei)
    
    def ship_to_world(v):
        xs, ys, zs = v
        # Roll Z+ (Port Down / Starboard Up):
        # ys_1 = ys * cos(Z) - zs * sin(Z)
        # zs_1 = ys * sin(Z) + zs * cos(Z)
        x1 = xs
        y1 = ys * math.cos(z_rad) - zs * math.sin(z_rad)
        z1 = ys * math.sin(z_rad) + zs * math.cos(z_rad)
        
        # Pitch Ei+ (Bow Down):
        # x_w = x1 * cos(Ei) + z1 * sin(Ei)
        # z_w = -x1 * sin(Ei) + z1 * cos(Ei)
        xw = x1 * math.cos(ei_rad) + z1 * math.sin(ei_rad)
        yw = y1
        zw = -x1 * math.sin(ei_rad) + z1 * math.cos(ei_rad)
        
        return (xw, yw, zw)

    nw = ship_to_world((nx, ny, nz))
    
    # Now we have nw (Normal in World) and v (ProjectileProps in World).
    # Obliquity is the angle between V and -N (since N points OUT, V points IN).
    # Or angle between -V and N.
    
    dot_product = vx * nw[0] + vy * nw[1] + vz * nw[2]
    
    # Clamping for acos
    dot_product = max(-1.0, min(1.0, dot_product))
    
    # Angle between normal and velocity vector.
    # If dot product is -1, they are opposite (Normal impact).
    # Obliquity = acos(-dot)
    ob_rad = math.acos(max(-1.0, min(1.0, -dot_product)))
    ob1 = math.degrees(ob_rad)
    
    # 5. Resolved Elevation and Target Angle (Relative to tilted ship)
    # To get these, we need the projectile vector in Ship Coordinates.
    
    def world_to_ship(v):
        xw, yw, zw = v
        # Inverse of Pitch Ei+ (Bow Down):
        # x1 = xw * cos(Ei) - zw * sin(Ei)
        # z1 = xw * sin(Ei) + zw * cos(Ei)
        x1 = xw * math.cos(ei_rad) - zw * math.sin(ei_rad)
        y1 = yw
        z1 = xw * math.sin(ei_rad) + zw * math.cos(ei_rad)
        
        # Inverse of Roll Z+ (Port Down):
        # xs = x1
        # ys = y1 * cos(Z) + z1 * sin(Z)
        # zs = -y1 * sin(Z) + z1 * cos(Z)
        xs = x1
        ys = y1 * math.cos(z_rad) + z1 * math.sin(z_rad)
        zs = -y1 * math.sin(z_rad) + z1 * math.cos(z_rad)
        
        return (xs, ys, zs)

    vs = world_to_ship((vx, vy, vz))
    
    # Resolved Target Angle TAd1:
    # Angle in Ship's Deck plane (XY)
    # vs[0] = -cos(e') * cos(ta')
    # vs[1] = -cos(e') * sin(ta')
    # ta' = atan2(-vs[1], -vs[0])
    tad1_rad = math.atan2(-vs[1], -vs[0])
    tad1 = math.degrees(tad1_rad) % 360
    
    # Resolved Elevation Ed1:
    # Angle from Ship's Deck plane
    # vs[2] = sin(e')
    ed1_rad = math.asin(max(-1.0, min(1.0, vs[2])))
    ed1 = math.degrees(ed1_rad)
    
    return {
        "ob1": ob1,
        "ed1": ed1,
        "tad1": tad1
    }


def get_exit_angle(ob1, ex1):
    """
    Placeholder for exit angle logic if needed.
    """
    return None
