from facehard.constants import Projectiles

# Mapping based on previous analysis of NavWeaps and BASIC source

MAPPING = {
    '12"/50 gun, Mk 15 Mod 6 (Midvale Unbreakable, 1916-45)': Projectiles.US.MIDVALE_UNBREAKABLE_APC,
    '12"/50 gun, Mk 18-1 (1944-47, Alaska class)': Projectiles.US._3IN_MK29_6IN_MK35_8IN_MK21_12IN_MK18_14IN_MK16_16IN_MK5_8_APC,
    '14"/45 gun, Mk 16 1-6 (1937-44)': Projectiles.US._8IN_MK21_14IN_MK16_16IN_MK5_APC,
    '14"/45 gun, Mk 16 7-11 (1944-46)': Projectiles.US._3IN_MK29_6IN_MK35_8IN_MK21_12IN_MK18_14IN_MK16_16IN_MK5_8_APC,
    '14"/45 gun, Mk 20-1 (1943-45, New York class)': Projectiles.US._8IN_MK21_14IN_MK16_16IN_MK5_APC,
    '14"/50 gun, Mk 16 1-6 (1937-44)': Projectiles.US._8IN_MK21_14IN_MK16_16IN_MK5_APC,
    '14"/50 gun, Mk 16 7-11 (1944-46)': Projectiles.US._3IN_MK29_6IN_MK35_8IN_MK21_12IN_MK18_14IN_MK16_16IN_MK5_8_APC,
    '16"/45 gun, Mk 5 1-4 (1939-44)': Projectiles.US._8IN_MK21_14IN_MK16_16IN_MK5_APC,
    '16"/45 gun, Mk 5 5-5 (1945-46)': Projectiles.US._3IN_MK29_6IN_MK35_8IN_MK21_12IN_MK18_14IN_MK16_16IN_MK5_8_APC,
    '16"/45 gun, Mk 8 1-5 (1939-44)': Projectiles.US._6IN_MK35_16IN_MK8_APC,
    '16"/45 gun, Mk 8 6-8 (1945-47)': Projectiles.US._3IN_MK29_6IN_MK35_8IN_MK21_12IN_MK18_14IN_MK16_16IN_MK5_8_APC,
    '16"/50 gun, Mk 8 1-5 (1943-44)': Projectiles.US._6IN_MK35_16IN_MK8_APC,
    '16"/50 gun, Mk 8 6-8 (1945-92)': Projectiles.US._3IN_MK29_6IN_MK35_8IN_MK21_12IN_MK18_14IN_MK16_16IN_MK5_8_APC,
    '5"/38 gun, MK38 base-fuzed special common projectile (1940-60)': Projectiles.US.POST_WWI_BASE_FUZED_SPECIAL_COMMON,
    '5"/51 gun, Mk 15 base-fuzed common projectile (1905 to 1950)': Projectiles.US.POST_WWI_BASE_FUZED_COMMON,
    '6"/47 gun, Mk 35 1-8 (1941-43)': Projectiles.US._6IN_MK35_16IN_MK8_APC,
    '6"/47 gun, Mk 35 9-11 (1943-80)': Projectiles.US._3IN_MK29_6IN_MK35_8IN_MK21_12IN_MK18_14IN_MK16_16IN_MK5_8_APC,
    '6"/53 gun, Mk 27 1-6 hooded base-fuzed Special Common (1933-45)': Projectiles.US._6IN_MK27_SPECIAL_COMMON,
    '8"/55 gun, Mk 15 Hard-Nose Special Common (1930-45)': Projectiles.US._8IN_MK15_1_HARD_CAPPED_SPECIAL_COMMON,
    '8"/55 gun, Mk 19 1-3 (1938-45)': Projectiles.US._3IN_MK29_8IN_MK19_ACD_MK20_APC,
    '8"/55 gun, Mk 19 4-6 (1940-45)': Projectiles.US._8IN_MK19_4_6_APC,
    '8"/55 gun, Mk 21 1-4 (1941-44)': Projectiles.US._8IN_MK21_14IN_MK16_16IN_MK5_APC,
    '8"/55 gun, Mk 21-5 (1944-72)': Projectiles.US._3IN_MK29_6IN_MK35_8IN_MK21_12IN_MK18_14IN_MK16_16IN_MK5_8_APC
}

if __name__ == "__main__":
    for table, enum_val in MAPPING.items():
        print(f"'{table}': {enum_val.name} ({enum_val.value})")
