/**
 * @typedef {Object} ArmorProps
 * @property {number} thickness - Armor thickness (in)
 * @property {number} inclination - Plate inclination (deg)
 * @property {number} bhn - Brinell hardness number
 * @property {number} face_bhn - Face Brinell hardness number
 * @property {number} face_thickness_ratio - Ratio of face thickness to total thickness
 */

/**
 * @typedef {Object} ProjectileProps
 * @property {number} diameter - Projectile diameter (in)
 * @property {number} weight - Projectile weight (lbs)
 * @property {number} crh - Caliber Radius Head
 * @property {number} caliber_radius_head_flat - Caliber Radius Head (flat)
 * @property {number} caliber_radius_head_pointy - Caliber Radius Head (pointy)
 * @property {number} caliber_radius_head_body - Caliber Radius Head (body)
 * @property {number} k_factor - K-factor
 * @property {number} caliber_radius_head_ap - Caliber Radius Head (AP)
 */

/**
 * @typedef {Object} Armor
 * @property {string} name
 * @property {number} armor_type
 * @property {ArmorProps} props
 */

/**
 * @typedef {Object} Projectile
 * @property {string} name
 * @property {string} nation
 * @property {ProjectileProps} props
 * @property {boolean} damaged
 */

/**
 * @typedef {Object} FaceHard80
 * @property {Projectile} projectile
 * @property {Armor} armor
 * @property {number} velocity - Impact velocity (ft/s)
 * @property {number} obliquity - Impact obliquity (deg)
 */

/**
 * @typedef {Object} RangePenetration
 * @property {number} range - Range (yards)
 * @property {number} striking_velocity - Striking velocity (ft/s)
 * @property {number} striking_angle - Striking angle (deg)
 * @property {number} penetration - Penetration (in)
 */

export {};
