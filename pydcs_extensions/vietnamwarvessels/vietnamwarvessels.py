# Requires Vietnam War Vessels for DCS by TeTeT:
# https://forum.dcs.world/topic/338387-tetets-vietnam-war-vessels/
# https://github.com/tspindler-cms/tetet-vwv/releases


from typing import Any, Dict, List, Set

from dcs import task, unittype
from dcs.helicopters import HelicopterType
from dcs.planes import PlaneType
from dcs.unitpropertydescription import UnitPropertyDescription
from dcs.weapon_settings_data import weapon_settings_registry
from dcs.weapons_data import Weapons

from game.modsupport import (
    helicoptermod,
    planemod,
    shipmod,
    vehiclemod,
)
from pydcs_extensions.weapon_injector import inject_weapons


class WeaponsVWV:
    AIM_9C_Sidewinder_SARH_AAM = {
        "clsid": "{F8_AIM-9C}",
        "name": "AIM-9C Sidewinder SARH AAM",
        "weight": 66,
    }
    AIM_9D_Sidewinder_IR_AAM = {
        "clsid": "{F8_AIM-9D}",
        "name": "AIM-9D Sidewinder IR AAM",
        "weight": 74.84,
    }
    BRU_41A_with_4_x_Mk_82_Snakeye___500lb_GP_Bomb_HD_Left = {
        "clsid": "{SB_F8_BRU_41A_M82SE_4 Lt}",
        "name": "BRU-41A with 4 x Mk-82 Snakeye - 500lb GP Bomb HD Left",
        "weight": 2100,
    }
    BRU_41A_with_4_x_Mk_82_Snakeye___500lb_GP_Bomb_HD_Right = {
        "clsid": "{SB_F8_BRU_41A_M82SE_4 Rt}",
        "name": "BRU-41A with 4 x Mk-82 Snakeye - 500lb GP Bomb HD Right",
        "weight": 2100,
    }
    BRU_41A_with_4_x_Mk_82___500lb_GP_Bomb_HD_Left = {
        "clsid": "{SB_F8_BRU_41A_M82_4 Lt}",
        "name": "BRU-41A with 4 x Mk-82 - 500lb GP Bomb HD Left",
        "weight": 2100,
    }
    BRU_41A_with_4_x_Mk_82___500lb_GP_Bomb_HD_Right = {
        "clsid": "{SB_F8_BRU_41A_M82_4 Rt}",
        "name": "BRU-41A with 4 x Mk-82 - 500lb GP Bomb HD Right",
        "weight": 2100,
    }
    M36___100lb_Incendiary_Bomb_LD = {
        "clsid": "{m36}",
        "name": "M36 - 100lb Incendiary Bomb LD",
        "weight": 31.7514659,
    }
    SH2F_Fuel_Tank_120_gallons_L = {
        "clsid": "{SH2F_FUEL_TANK_120L}",
        "name": "SH2F Fuel Tank 120 gallons L",
        "weight": 245.428515,
    }
    SH2F_Fuel_Tank_120_gallons_R = {
        "clsid": "{SH2F_FUEL_TANK_120R}",
        "name": "SH2F Fuel Tank 120 gallons R",
        "weight": 245.428515,
    }
    SH2F_MAD = {
        "clsid": "{SH2F_MAD}",
        "name": "SH2F_MAD",
        "weight": 0,
    }
    _2_x_M36___100lb_Incendiary_Bomb_LD = {
        "clsid": "{m36_rack}",
        "name": "2 x M36 - 100lb Incendiary Bomb LD",
        "weight": 83.5029318,
    }
    _6_x_GBU_12___500lb_Laser_Guided_Bomb = {
        "clsid": "{b57g_bay_gbu12}",
        "name": "6 x GBU-12 - 500lb Laser Guided Bomb",
        "weight": 1662,
        "settings": weapon_settings_registry["c0be62e6"],
    }
    _6_x_M36___100lb_Incendiary_Bomb_LD = {
        "clsid": "{b57g_bay_m36}",
        "name": "6 x M36 - 100lb Incendiary Bomb LD",
        "weight": 190.5087954,
    }
    _6_x_Mk_82___500lb_GP_Bomb_LD = {
        "clsid": "{b57g_bay_mk82}",
        "name": "6 x Mk-82 - 500lb GP Bomb LD",
        "weight": 1368,
        "settings": weapon_settings_registry["2abf3266"],
    }
    _VWV_Tiny_Tim = {
        "clsid": "{vwv_tinytim}",
        "name": "[VWV]Tiny Tim",
        "weight": 50,
    }
    dragonfly_fuel_tanks = {
        "clsid": "dragonfly_fuel_tanks",
        "name": "A-37 Fuel Tank",
        "weight": 466,
    }
    toilet_bomb = {
        "clsid": "{toilet_bomb}",
        "name": "toilet_bomb",
        "weight": 30,
    }


inject_weapons(WeaponsVWV)


@planemod
class vwv_a1_skyraider(PlaneType):
    id = "vwv_a1_skyraider"
    height = 4.77
    width = 15.24
    length = 11.84
    fuel_max = 1036
    max_speed = 522
    chaff = 0
    flare = 0
    charge_total = 0
    chaff_charge_size = 0
    flare_charge_size = 0

    livery_name = "VWV_A1_SKYRAIDER"  # from type

    class Pylon1:
        AN_M30A1___100lb_GP_Bomb_LD = (1, Weapons.AN_M30A1___100lb_GP_Bomb_LD)
        AN_M57___250lb_GP_Bomb_LD = (1, Weapons.AN_M57___250lb_GP_Bomb_LD)
        # ERRR {AN-M81}
        # ERRR {AN-M88}
        AN_M64___500lb_GP_Bomb_LD = (1, Weapons.AN_M64___500lb_GP_Bomb_LD)
        Mk_81___250lb_GP_Bomb_LD = (1, Weapons.Mk_81___250lb_GP_Bomb_LD)
        Mk_82___500lb_GP_Bomb_LD = (1, Weapons.Mk_82___500lb_GP_Bomb_LD)
        Mk_20_Rockeye___490lbs_CBU__247_x_HEAT_Bomblets = (
            1,
            Weapons.Mk_20_Rockeye___490lbs_CBU__247_x_HEAT_Bomblets,
        )
        LAU_68___7_x_UnGd_Rkts__70_mm_Hydra_70_M151_HE = (
            1,
            Weapons.LAU_68___7_x_UnGd_Rkts__70_mm_Hydra_70_M151_HE,
        )
        LAU_61___19_x_UnGd_Rkts__70_mm_Hydra_70_M156_SM = (
            1,
            Weapons.LAU_61___19_x_UnGd_Rkts__70_mm_Hydra_70_M156_SM,
        )
        _3_x_4_5_inch_M8_UnGd_Rocket = (1, Weapons._3_x_4_5_inch_M8_UnGd_Rocket)
        SUU_25___8_x_Illumination_Flare__LUU_2B = (
            1,
            Weapons.SUU_25___8_x_Illumination_Flare__LUU_2B,
        )
        HVAR__UnGd_Rkt = (1, Weapons.HVAR__UnGd_Rkt)
        toilet_bomb = (1, WeaponsVWV.toilet_bomb)

    class Pylon2:
        AN_M30A1___100lb_GP_Bomb_LD = (2, Weapons.AN_M30A1___100lb_GP_Bomb_LD)
        AN_M57___250lb_GP_Bomb_LD = (2, Weapons.AN_M57___250lb_GP_Bomb_LD)
        # ERRR {AN-M81}
        # ERRR {AN-M88}
        AN_M64___500lb_GP_Bomb_LD = (2, Weapons.AN_M64___500lb_GP_Bomb_LD)
        Mk_81___250lb_GP_Bomb_LD = (2, Weapons.Mk_81___250lb_GP_Bomb_LD)
        Mk_82___500lb_GP_Bomb_LD = (2, Weapons.Mk_82___500lb_GP_Bomb_LD)
        Mk_20_Rockeye___490lbs_CBU__247_x_HEAT_Bomblets = (
            2,
            Weapons.Mk_20_Rockeye___490lbs_CBU__247_x_HEAT_Bomblets,
        )
        LAU_68___7_x_UnGd_Rkts__70_mm_Hydra_70_M151_HE = (
            2,
            Weapons.LAU_68___7_x_UnGd_Rkts__70_mm_Hydra_70_M151_HE,
        )
        LAU_61___19_x_UnGd_Rkts__70_mm_Hydra_70_M156_SM = (
            2,
            Weapons.LAU_61___19_x_UnGd_Rkts__70_mm_Hydra_70_M156_SM,
        )
        _3_x_4_5_inch_M8_UnGd_Rocket = (2, Weapons._3_x_4_5_inch_M8_UnGd_Rocket)
        SUU_25___8_x_Illumination_Flare__LUU_2B = (
            2,
            Weapons.SUU_25___8_x_Illumination_Flare__LUU_2B,
        )
        HVAR__UnGd_Rkt = (2, Weapons.HVAR__UnGd_Rkt)
        toilet_bomb = (2, WeaponsVWV.toilet_bomb)

    class Pylon3:
        AN_M30A1___100lb_GP_Bomb_LD = (3, Weapons.AN_M30A1___100lb_GP_Bomb_LD)
        AN_M57___250lb_GP_Bomb_LD = (3, Weapons.AN_M57___250lb_GP_Bomb_LD)
        # ERRR {AN-M81}
        # ERRR {AN-M88}
        AN_M64___500lb_GP_Bomb_LD = (3, Weapons.AN_M64___500lb_GP_Bomb_LD)
        Mk_81___250lb_GP_Bomb_LD = (3, Weapons.Mk_81___250lb_GP_Bomb_LD)
        Mk_82___500lb_GP_Bomb_LD = (3, Weapons.Mk_82___500lb_GP_Bomb_LD)
        Mk_20_Rockeye___490lbs_CBU__247_x_HEAT_Bomblets = (
            3,
            Weapons.Mk_20_Rockeye___490lbs_CBU__247_x_HEAT_Bomblets,
        )
        LAU_68___7_x_UnGd_Rkts__70_mm_Hydra_70_M151_HE = (
            3,
            Weapons.LAU_68___7_x_UnGd_Rkts__70_mm_Hydra_70_M151_HE,
        )
        LAU_61___19_x_UnGd_Rkts__70_mm_Hydra_70_M156_SM = (
            3,
            Weapons.LAU_61___19_x_UnGd_Rkts__70_mm_Hydra_70_M156_SM,
        )
        _3_x_4_5_inch_M8_UnGd_Rocket = (3, Weapons._3_x_4_5_inch_M8_UnGd_Rocket)
        SUU_25___8_x_Illumination_Flare__LUU_2B = (
            3,
            Weapons.SUU_25___8_x_Illumination_Flare__LUU_2B,
        )
        HVAR__UnGd_Rkt = (3, Weapons.HVAR__UnGd_Rkt)
        toilet_bomb = (3, WeaponsVWV.toilet_bomb)

    class Pylon4:
        AN_M30A1___100lb_GP_Bomb_LD = (4, Weapons.AN_M30A1___100lb_GP_Bomb_LD)
        AN_M57___250lb_GP_Bomb_LD = (4, Weapons.AN_M57___250lb_GP_Bomb_LD)
        # ERRR {AN-M81}
        # ERRR {AN-M88}
        AN_M64___500lb_GP_Bomb_LD = (4, Weapons.AN_M64___500lb_GP_Bomb_LD)
        Mk_81___250lb_GP_Bomb_LD = (4, Weapons.Mk_81___250lb_GP_Bomb_LD)
        Mk_82___500lb_GP_Bomb_LD = (4, Weapons.Mk_82___500lb_GP_Bomb_LD)
        Mk_20_Rockeye___490lbs_CBU__247_x_HEAT_Bomblets = (
            4,
            Weapons.Mk_20_Rockeye___490lbs_CBU__247_x_HEAT_Bomblets,
        )
        LAU_68___7_x_UnGd_Rkts__70_mm_Hydra_70_M151_HE = (
            4,
            Weapons.LAU_68___7_x_UnGd_Rkts__70_mm_Hydra_70_M151_HE,
        )
        LAU_61___19_x_UnGd_Rkts__70_mm_Hydra_70_M156_SM = (
            4,
            Weapons.LAU_61___19_x_UnGd_Rkts__70_mm_Hydra_70_M156_SM,
        )
        _3_x_4_5_inch_M8_UnGd_Rocket = (4, Weapons._3_x_4_5_inch_M8_UnGd_Rocket)
        SUU_25___8_x_Illumination_Flare__LUU_2B = (
            4,
            Weapons.SUU_25___8_x_Illumination_Flare__LUU_2B,
        )
        HVAR__UnGd_Rkt = (4, Weapons.HVAR__UnGd_Rkt)
        toilet_bomb = (4, WeaponsVWV.toilet_bomb)

    class Pylon5:
        AN_M30A1___100lb_GP_Bomb_LD = (5, Weapons.AN_M30A1___100lb_GP_Bomb_LD)
        AN_M57___250lb_GP_Bomb_LD = (5, Weapons.AN_M57___250lb_GP_Bomb_LD)
        # ERRR {AN-M81}
        # ERRR {AN-M88}
        AN_M64___500lb_GP_Bomb_LD = (5, Weapons.AN_M64___500lb_GP_Bomb_LD)
        Mk_81___250lb_GP_Bomb_LD = (5, Weapons.Mk_81___250lb_GP_Bomb_LD)
        Mk_82___500lb_GP_Bomb_LD = (5, Weapons.Mk_82___500lb_GP_Bomb_LD)
        Mk_20_Rockeye___490lbs_CBU__247_x_HEAT_Bomblets = (
            5,
            Weapons.Mk_20_Rockeye___490lbs_CBU__247_x_HEAT_Bomblets,
        )
        LAU_68___7_x_UnGd_Rkts__70_mm_Hydra_70_M151_HE = (
            5,
            Weapons.LAU_68___7_x_UnGd_Rkts__70_mm_Hydra_70_M151_HE,
        )
        LAU_61___19_x_UnGd_Rkts__70_mm_Hydra_70_M156_SM = (
            5,
            Weapons.LAU_61___19_x_UnGd_Rkts__70_mm_Hydra_70_M156_SM,
        )
        _3_x_4_5_inch_M8_UnGd_Rocket = (5, Weapons._3_x_4_5_inch_M8_UnGd_Rocket)
        SUU_25___8_x_Illumination_Flare__LUU_2B = (
            5,
            Weapons.SUU_25___8_x_Illumination_Flare__LUU_2B,
        )
        HVAR__UnGd_Rkt = (5, Weapons.HVAR__UnGd_Rkt)
        toilet_bomb = (5, WeaponsVWV.toilet_bomb)

    class Pylon6:
        AN_M30A1___100lb_GP_Bomb_LD = (6, Weapons.AN_M30A1___100lb_GP_Bomb_LD)
        AN_M57___250lb_GP_Bomb_LD = (6, Weapons.AN_M57___250lb_GP_Bomb_LD)
        # ERRR {AN-M81}
        # ERRR {AN-M88}
        AN_M64___500lb_GP_Bomb_LD = (6, Weapons.AN_M64___500lb_GP_Bomb_LD)
        Mk_81___250lb_GP_Bomb_LD = (6, Weapons.Mk_81___250lb_GP_Bomb_LD)
        Mk_82___500lb_GP_Bomb_LD = (6, Weapons.Mk_82___500lb_GP_Bomb_LD)
        Mk_20_Rockeye___490lbs_CBU__247_x_HEAT_Bomblets = (
            6,
            Weapons.Mk_20_Rockeye___490lbs_CBU__247_x_HEAT_Bomblets,
        )
        LAU_68___7_x_UnGd_Rkts__70_mm_Hydra_70_M151_HE = (
            6,
            Weapons.LAU_68___7_x_UnGd_Rkts__70_mm_Hydra_70_M151_HE,
        )
        LAU_61___19_x_UnGd_Rkts__70_mm_Hydra_70_M156_SM = (
            6,
            Weapons.LAU_61___19_x_UnGd_Rkts__70_mm_Hydra_70_M156_SM,
        )
        _3_x_4_5_inch_M8_UnGd_Rocket = (6, Weapons._3_x_4_5_inch_M8_UnGd_Rocket)
        SUU_25___8_x_Illumination_Flare__LUU_2B = (
            6,
            Weapons.SUU_25___8_x_Illumination_Flare__LUU_2B,
        )
        HVAR__UnGd_Rkt = (6, Weapons.HVAR__UnGd_Rkt)
        toilet_bomb = (6, WeaponsVWV.toilet_bomb)

    class Pylon7:
        AN_M30A1___100lb_GP_Bomb_LD = (7, Weapons.AN_M30A1___100lb_GP_Bomb_LD)
        AN_M57___250lb_GP_Bomb_LD = (7, Weapons.AN_M57___250lb_GP_Bomb_LD)
        AN_M64___500lb_GP_Bomb_LD = (7, Weapons.AN_M64___500lb_GP_Bomb_LD)
        AN_M65___1000lb_GP_Bomb_LD = (7, Weapons.AN_M65___1000lb_GP_Bomb_LD)
        # ERRR {AN-M81}
        # ERRR {AN-M88}
        M117___750lb_GP_Bomb_LD = (7, Weapons.M117___750lb_GP_Bomb_LD)
        Mk_20_Rockeye___490lbs_CBU__247_x_HEAT_Bomblets = (
            7,
            Weapons.Mk_20_Rockeye___490lbs_CBU__247_x_HEAT_Bomblets,
        )
        Mk_81___250lb_GP_Bomb_LD = (7, Weapons.Mk_81___250lb_GP_Bomb_LD)
        Mk_82___500lb_GP_Bomb_LD = (7, Weapons.Mk_82___500lb_GP_Bomb_LD)
        Mk_83___1000lb_GP_Bomb_LD = (7, Weapons.Mk_83___1000lb_GP_Bomb_LD)
        Mk_84___2000lb_GP_Bomb_LD = (7, Weapons.Mk_84___2000lb_GP_Bomb_LD)
        SUU_25___8_x_Illumination_Flare__LUU_2B = (
            7,
            Weapons.SUU_25___8_x_Illumination_Flare__LUU_2B,
        )
        AERO_1D_300_Gallons_Fuel_Tank__ = (7, Weapons.AERO_1D_300_Gallons_Fuel_Tank__)
        # ERRR {DFT-150gal}
        # ERRR {DFT-150gal_EMPTY}
        _3_x_4_5_inch_M8_UnGd_Rocket = (7, Weapons._3_x_4_5_inch_M8_UnGd_Rocket)
        LAU_61___19_x_UnGd_Rkts__70_mm_Hydra_70_M156_SM = (
            7,
            Weapons.LAU_61___19_x_UnGd_Rkts__70_mm_Hydra_70_M156_SM,
        )
        LAU_61___19_x_UnGd_Rkts__70_mm_Hydra_70_M151_HE_ = (
            7,
            Weapons.LAU_61___19_x_UnGd_Rkts__70_mm_Hydra_70_M151_HE_,
        )
        LAU_10___4_x_UnGd_Rkts__127_mm_Zuni_Mk__24_Mod__1_HE = (
            7,
            Weapons.LAU_10___4_x_UnGd_Rkts__127_mm_Zuni_Mk__24_Mod__1_HE,
        )
        _VWV_Tiny_Tim = (7, WeaponsVWV._VWV_Tiny_Tim)
        LTF_5b_Aerial_Torpedo = (7, Weapons.LTF_5b_Aerial_Torpedo)
        DIS_mk46torp = (7, Weapons.DIS_mk46torp)
        toilet_bomb = (7, WeaponsVWV.toilet_bomb)

    # ERRR {mk77mod1}
    # ERRR {mk77mod0}

    class Pylon8:
        AN_M30A1___100lb_GP_Bomb_LD = (8, Weapons.AN_M30A1___100lb_GP_Bomb_LD)
        AN_M57___250lb_GP_Bomb_LD = (8, Weapons.AN_M57___250lb_GP_Bomb_LD)
        AN_M64___500lb_GP_Bomb_LD = (8, Weapons.AN_M64___500lb_GP_Bomb_LD)
        AN_M65___1000lb_GP_Bomb_LD = (8, Weapons.AN_M65___1000lb_GP_Bomb_LD)
        # ERRR {AN-M81}
        # ERRR {AN-M88}
        M117___750lb_GP_Bomb_LD = (8, Weapons.M117___750lb_GP_Bomb_LD)
        Mk_20_Rockeye___490lbs_CBU__247_x_HEAT_Bomblets = (
            8,
            Weapons.Mk_20_Rockeye___490lbs_CBU__247_x_HEAT_Bomblets,
        )
        Mk_82___500lb_GP_Bomb_LD = (8, Weapons.Mk_82___500lb_GP_Bomb_LD)
        Mk_83___1000lb_GP_Bomb_LD = (8, Weapons.Mk_83___1000lb_GP_Bomb_LD)
        Mk_84___2000lb_GP_Bomb_LD = (8, Weapons.Mk_84___2000lb_GP_Bomb_LD)
        SUU_25___8_x_Illumination_Flare__LUU_2B = (
            8,
            Weapons.SUU_25___8_x_Illumination_Flare__LUU_2B,
        )
        AERO_1D_300_Gallons_Fuel_Tank__ = (8, Weapons.AERO_1D_300_Gallons_Fuel_Tank__)
        LTF_5b_Aerial_Torpedo = (8, Weapons.LTF_5b_Aerial_Torpedo)
        DIS_mk46torp = (8, Weapons.DIS_mk46torp)

    # ERRR {mk77mod1}
    # ERRR {mk77mod0}

    class Pylon9:
        AN_M30A1___100lb_GP_Bomb_LD = (9, Weapons.AN_M30A1___100lb_GP_Bomb_LD)
        AN_M57___250lb_GP_Bomb_LD = (9, Weapons.AN_M57___250lb_GP_Bomb_LD)
        AN_M64___500lb_GP_Bomb_LD = (9, Weapons.AN_M64___500lb_GP_Bomb_LD)
        AN_M65___1000lb_GP_Bomb_LD = (9, Weapons.AN_M65___1000lb_GP_Bomb_LD)
        # ERRR {AN-M81}
        # ERRR {AN-M88}
        Mk_81___250lb_GP_Bomb_LD = (9, Weapons.Mk_81___250lb_GP_Bomb_LD)
        M117___750lb_GP_Bomb_LD = (9, Weapons.M117___750lb_GP_Bomb_LD)
        Mk_20_Rockeye___490lbs_CBU__247_x_HEAT_Bomblets = (
            9,
            Weapons.Mk_20_Rockeye___490lbs_CBU__247_x_HEAT_Bomblets,
        )
        Mk_82___500lb_GP_Bomb_LD = (9, Weapons.Mk_82___500lb_GP_Bomb_LD)
        Mk_83___1000lb_GP_Bomb_LD = (9, Weapons.Mk_83___1000lb_GP_Bomb_LD)
        Mk_84___2000lb_GP_Bomb_LD = (9, Weapons.Mk_84___2000lb_GP_Bomb_LD)
        SUU_25___8_x_Illumination_Flare__LUU_2B = (
            9,
            Weapons.SUU_25___8_x_Illumination_Flare__LUU_2B,
        )
        AERO_1D_300_Gallons_Fuel_Tank__ = (9, Weapons.AERO_1D_300_Gallons_Fuel_Tank__)
        # ERRR {DFT-150gal}
        # ERRR {DFT-150gal_EMPTY}
        _3_x_4_5_inch_M8_UnGd_Rocket = (9, Weapons._3_x_4_5_inch_M8_UnGd_Rocket)
        LAU_61___19_x_UnGd_Rkts__70_mm_Hydra_70_M156_SM = (
            9,
            Weapons.LAU_61___19_x_UnGd_Rkts__70_mm_Hydra_70_M156_SM,
        )
        LAU_61___19_x_UnGd_Rkts__70_mm_Hydra_70_M151_HE_ = (
            9,
            Weapons.LAU_61___19_x_UnGd_Rkts__70_mm_Hydra_70_M151_HE_,
        )
        LAU_10___4_x_UnGd_Rkts__127_mm_Zuni_Mk__24_Mod__1_HE = (
            9,
            Weapons.LAU_10___4_x_UnGd_Rkts__127_mm_Zuni_Mk__24_Mod__1_HE,
        )
        _VWV_Tiny_Tim = (9, WeaponsVWV._VWV_Tiny_Tim)
        LTF_5b_Aerial_Torpedo = (9, Weapons.LTF_5b_Aerial_Torpedo)
        DIS_mk46torp = (9, Weapons.DIS_mk46torp)
        toilet_bomb = (9, WeaponsVWV.toilet_bomb)

    # ERRR {mk77mod1}
    # ERRR {mk77mod0}

    class Pylon10:
        AN_M30A1___100lb_GP_Bomb_LD = (10, Weapons.AN_M30A1___100lb_GP_Bomb_LD)
        AN_M57___250lb_GP_Bomb_LD = (10, Weapons.AN_M57___250lb_GP_Bomb_LD)
        # ERRR {AN-M81}
        # ERRR {AN-M88}
        AN_M64___500lb_GP_Bomb_LD = (10, Weapons.AN_M64___500lb_GP_Bomb_LD)
        Mk_81___250lb_GP_Bomb_LD = (10, Weapons.Mk_81___250lb_GP_Bomb_LD)
        Mk_82___500lb_GP_Bomb_LD = (10, Weapons.Mk_82___500lb_GP_Bomb_LD)
        Mk_20_Rockeye___490lbs_CBU__247_x_HEAT_Bomblets = (
            10,
            Weapons.Mk_20_Rockeye___490lbs_CBU__247_x_HEAT_Bomblets,
        )
        LAU_68___7_x_UnGd_Rkts__70_mm_Hydra_70_M151_HE = (
            10,
            Weapons.LAU_68___7_x_UnGd_Rkts__70_mm_Hydra_70_M151_HE,
        )
        LAU_61___19_x_UnGd_Rkts__70_mm_Hydra_70_M156_SM = (
            10,
            Weapons.LAU_61___19_x_UnGd_Rkts__70_mm_Hydra_70_M156_SM,
        )
        _3_x_4_5_inch_M8_UnGd_Rocket = (10, Weapons._3_x_4_5_inch_M8_UnGd_Rocket)
        SUU_25___8_x_Illumination_Flare__LUU_2B = (
            10,
            Weapons.SUU_25___8_x_Illumination_Flare__LUU_2B,
        )
        HVAR__UnGd_Rkt = (10, Weapons.HVAR__UnGd_Rkt)
        toilet_bomb = (10, WeaponsVWV.toilet_bomb)

    class Pylon11:
        AN_M30A1___100lb_GP_Bomb_LD = (11, Weapons.AN_M30A1___100lb_GP_Bomb_LD)
        AN_M57___250lb_GP_Bomb_LD = (11, Weapons.AN_M57___250lb_GP_Bomb_LD)
        # ERRR {AN-M81}
        # ERRR {AN-M88}
        AN_M64___500lb_GP_Bomb_LD = (11, Weapons.AN_M64___500lb_GP_Bomb_LD)
        Mk_81___250lb_GP_Bomb_LD = (11, Weapons.Mk_81___250lb_GP_Bomb_LD)
        Mk_82___500lb_GP_Bomb_LD = (11, Weapons.Mk_82___500lb_GP_Bomb_LD)
        Mk_20_Rockeye___490lbs_CBU__247_x_HEAT_Bomblets = (
            11,
            Weapons.Mk_20_Rockeye___490lbs_CBU__247_x_HEAT_Bomblets,
        )
        LAU_68___7_x_UnGd_Rkts__70_mm_Hydra_70_M151_HE = (
            11,
            Weapons.LAU_68___7_x_UnGd_Rkts__70_mm_Hydra_70_M151_HE,
        )
        LAU_61___19_x_UnGd_Rkts__70_mm_Hydra_70_M156_SM = (
            11,
            Weapons.LAU_61___19_x_UnGd_Rkts__70_mm_Hydra_70_M156_SM,
        )
        _3_x_4_5_inch_M8_UnGd_Rocket = (11, Weapons._3_x_4_5_inch_M8_UnGd_Rocket)
        SUU_25___8_x_Illumination_Flare__LUU_2B = (
            11,
            Weapons.SUU_25___8_x_Illumination_Flare__LUU_2B,
        )
        HVAR__UnGd_Rkt = (11, Weapons.HVAR__UnGd_Rkt)
        toilet_bomb = (11, WeaponsVWV.toilet_bomb)

    class Pylon12:
        AN_M30A1___100lb_GP_Bomb_LD = (12, Weapons.AN_M30A1___100lb_GP_Bomb_LD)
        AN_M57___250lb_GP_Bomb_LD = (12, Weapons.AN_M57___250lb_GP_Bomb_LD)
        # ERRR {AN-M81}
        # ERRR {AN-M88}
        AN_M64___500lb_GP_Bomb_LD = (12, Weapons.AN_M64___500lb_GP_Bomb_LD)
        Mk_81___250lb_GP_Bomb_LD = (12, Weapons.Mk_81___250lb_GP_Bomb_LD)
        Mk_82___500lb_GP_Bomb_LD = (12, Weapons.Mk_82___500lb_GP_Bomb_LD)
        Mk_20_Rockeye___490lbs_CBU__247_x_HEAT_Bomblets = (
            12,
            Weapons.Mk_20_Rockeye___490lbs_CBU__247_x_HEAT_Bomblets,
        )
        LAU_68___7_x_UnGd_Rkts__70_mm_Hydra_70_M151_HE = (
            12,
            Weapons.LAU_68___7_x_UnGd_Rkts__70_mm_Hydra_70_M151_HE,
        )
        LAU_61___19_x_UnGd_Rkts__70_mm_Hydra_70_M156_SM = (
            12,
            Weapons.LAU_61___19_x_UnGd_Rkts__70_mm_Hydra_70_M156_SM,
        )
        _3_x_4_5_inch_M8_UnGd_Rocket = (12, Weapons._3_x_4_5_inch_M8_UnGd_Rocket)
        SUU_25___8_x_Illumination_Flare__LUU_2B = (
            12,
            Weapons.SUU_25___8_x_Illumination_Flare__LUU_2B,
        )
        HVAR__UnGd_Rkt = (12, Weapons.HVAR__UnGd_Rkt)
        toilet_bomb = (12, WeaponsVWV.toilet_bomb)

    class Pylon13:
        AN_M30A1___100lb_GP_Bomb_LD = (13, Weapons.AN_M30A1___100lb_GP_Bomb_LD)
        AN_M57___250lb_GP_Bomb_LD = (13, Weapons.AN_M57___250lb_GP_Bomb_LD)
        # ERRR {AN-M81}
        # ERRR {AN-M88}
        AN_M64___500lb_GP_Bomb_LD = (13, Weapons.AN_M64___500lb_GP_Bomb_LD)
        Mk_81___250lb_GP_Bomb_LD = (13, Weapons.Mk_81___250lb_GP_Bomb_LD)
        Mk_82___500lb_GP_Bomb_LD = (13, Weapons.Mk_82___500lb_GP_Bomb_LD)
        Mk_20_Rockeye___490lbs_CBU__247_x_HEAT_Bomblets = (
            13,
            Weapons.Mk_20_Rockeye___490lbs_CBU__247_x_HEAT_Bomblets,
        )
        LAU_68___7_x_UnGd_Rkts__70_mm_Hydra_70_M151_HE = (
            13,
            Weapons.LAU_68___7_x_UnGd_Rkts__70_mm_Hydra_70_M151_HE,
        )
        LAU_61___19_x_UnGd_Rkts__70_mm_Hydra_70_M156_SM = (
            13,
            Weapons.LAU_61___19_x_UnGd_Rkts__70_mm_Hydra_70_M156_SM,
        )
        _3_x_4_5_inch_M8_UnGd_Rocket = (13, Weapons._3_x_4_5_inch_M8_UnGd_Rocket)
        SUU_25___8_x_Illumination_Flare__LUU_2B = (
            13,
            Weapons.SUU_25___8_x_Illumination_Flare__LUU_2B,
        )
        HVAR__UnGd_Rkt = (13, Weapons.HVAR__UnGd_Rkt)
        toilet_bomb = (13, WeaponsVWV.toilet_bomb)

    class Pylon14:
        AN_M30A1___100lb_GP_Bomb_LD = (14, Weapons.AN_M30A1___100lb_GP_Bomb_LD)
        AN_M57___250lb_GP_Bomb_LD = (14, Weapons.AN_M57___250lb_GP_Bomb_LD)
        # ERRR {AN-M81}
        # ERRR {AN-M88}
        AN_M64___500lb_GP_Bomb_LD = (14, Weapons.AN_M64___500lb_GP_Bomb_LD)
        Mk_81___250lb_GP_Bomb_LD = (14, Weapons.Mk_81___250lb_GP_Bomb_LD)
        Mk_82___500lb_GP_Bomb_LD = (14, Weapons.Mk_82___500lb_GP_Bomb_LD)
        Mk_20_Rockeye___490lbs_CBU__247_x_HEAT_Bomblets = (
            14,
            Weapons.Mk_20_Rockeye___490lbs_CBU__247_x_HEAT_Bomblets,
        )
        LAU_68___7_x_UnGd_Rkts__70_mm_Hydra_70_M151_HE = (
            14,
            Weapons.LAU_68___7_x_UnGd_Rkts__70_mm_Hydra_70_M151_HE,
        )
        LAU_61___19_x_UnGd_Rkts__70_mm_Hydra_70_M156_SM = (
            14,
            Weapons.LAU_61___19_x_UnGd_Rkts__70_mm_Hydra_70_M156_SM,
        )
        _3_x_4_5_inch_M8_UnGd_Rocket = (14, Weapons._3_x_4_5_inch_M8_UnGd_Rocket)
        SUU_25___8_x_Illumination_Flare__LUU_2B = (
            14,
            Weapons.SUU_25___8_x_Illumination_Flare__LUU_2B,
        )
        HVAR__UnGd_Rkt = (14, Weapons.HVAR__UnGd_Rkt)
        toilet_bomb = (14, WeaponsVWV.toilet_bomb)

    class Pylon15:
        AN_M30A1___100lb_GP_Bomb_LD = (15, Weapons.AN_M30A1___100lb_GP_Bomb_LD)
        AN_M57___250lb_GP_Bomb_LD = (15, Weapons.AN_M57___250lb_GP_Bomb_LD)
        # ERRR {AN-M81}
        # ERRR {AN-M88}
        AN_M64___500lb_GP_Bomb_LD = (15, Weapons.AN_M64___500lb_GP_Bomb_LD)
        Mk_81___250lb_GP_Bomb_LD = (15, Weapons.Mk_81___250lb_GP_Bomb_LD)
        Mk_82___500lb_GP_Bomb_LD = (15, Weapons.Mk_82___500lb_GP_Bomb_LD)
        Mk_20_Rockeye___490lbs_CBU__247_x_HEAT_Bomblets = (
            15,
            Weapons.Mk_20_Rockeye___490lbs_CBU__247_x_HEAT_Bomblets,
        )
        LAU_68___7_x_UnGd_Rkts__70_mm_Hydra_70_M151_HE = (
            15,
            Weapons.LAU_68___7_x_UnGd_Rkts__70_mm_Hydra_70_M151_HE,
        )
        LAU_61___19_x_UnGd_Rkts__70_mm_Hydra_70_M156_SM = (
            15,
            Weapons.LAU_61___19_x_UnGd_Rkts__70_mm_Hydra_70_M156_SM,
        )
        _3_x_4_5_inch_M8_UnGd_Rocket = (15, Weapons._3_x_4_5_inch_M8_UnGd_Rocket)
        SUU_25___8_x_Illumination_Flare__LUU_2B = (
            15,
            Weapons.SUU_25___8_x_Illumination_Flare__LUU_2B,
        )
        HVAR__UnGd_Rkt = (15, Weapons.HVAR__UnGd_Rkt)
        toilet_bomb = (15, WeaponsVWV.toilet_bomb)

    pylons: Set[int] = {1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15}

    tasks = [
        task.GroundAttack,
        task.CAS,
        task.AFAC,
        task.RunwayAttack,
        task.AntishipStrike,
    ]
    task_default = task.CAS


@planemod
class vwv_ad4_skyraider(PlaneType):
    id = "vwv_ad4_skyraider"
    height = 4.77
    width = 15.24
    length = 11.84
    fuel_max = 1036
    max_speed = 522
    chaff = 0
    flare = 0
    charge_total = 0
    chaff_charge_size = 0
    flare_charge_size = 0

    livery_name = "VWV_AD4_SKYRAIDER"  # from type

    class Pylon1:
        AN_M30A1___100lb_GP_Bomb_LD = (1, Weapons.AN_M30A1___100lb_GP_Bomb_LD)
        AN_M57___250lb_GP_Bomb_LD = (1, Weapons.AN_M57___250lb_GP_Bomb_LD)
        # ERRR {AN-M81}
        # ERRR {AN-M88}
        AN_M64___500lb_GP_Bomb_LD = (1, Weapons.AN_M64___500lb_GP_Bomb_LD)
        Mk_81___250lb_GP_Bomb_LD = (1, Weapons.Mk_81___250lb_GP_Bomb_LD)
        Mk_82___500lb_GP_Bomb_LD = (1, Weapons.Mk_82___500lb_GP_Bomb_LD)
        Mk_20_Rockeye___490lbs_CBU__247_x_HEAT_Bomblets = (
            1,
            Weapons.Mk_20_Rockeye___490lbs_CBU__247_x_HEAT_Bomblets,
        )
        LAU_68___7_x_UnGd_Rkts__70_mm_Hydra_70_M151_HE = (
            1,
            Weapons.LAU_68___7_x_UnGd_Rkts__70_mm_Hydra_70_M151_HE,
        )
        LAU_61___19_x_UnGd_Rkts__70_mm_Hydra_70_M156_SM = (
            1,
            Weapons.LAU_61___19_x_UnGd_Rkts__70_mm_Hydra_70_M156_SM,
        )
        _3_x_4_5_inch_M8_UnGd_Rocket = (1, Weapons._3_x_4_5_inch_M8_UnGd_Rocket)
        SUU_25___8_x_Illumination_Flare__LUU_2B = (
            1,
            Weapons.SUU_25___8_x_Illumination_Flare__LUU_2B,
        )
        HVAR__UnGd_Rkt = (1, Weapons.HVAR__UnGd_Rkt)
        toilet_bomb = (1, WeaponsVWV.toilet_bomb)

    class Pylon2:
        AN_M30A1___100lb_GP_Bomb_LD = (2, Weapons.AN_M30A1___100lb_GP_Bomb_LD)
        AN_M57___250lb_GP_Bomb_LD = (2, Weapons.AN_M57___250lb_GP_Bomb_LD)
        # ERRR {AN-M81}
        # ERRR {AN-M88}
        AN_M64___500lb_GP_Bomb_LD = (2, Weapons.AN_M64___500lb_GP_Bomb_LD)
        Mk_81___250lb_GP_Bomb_LD = (2, Weapons.Mk_81___250lb_GP_Bomb_LD)
        Mk_82___500lb_GP_Bomb_LD = (2, Weapons.Mk_82___500lb_GP_Bomb_LD)
        Mk_20_Rockeye___490lbs_CBU__247_x_HEAT_Bomblets = (
            2,
            Weapons.Mk_20_Rockeye___490lbs_CBU__247_x_HEAT_Bomblets,
        )
        LAU_68___7_x_UnGd_Rkts__70_mm_Hydra_70_M151_HE = (
            2,
            Weapons.LAU_68___7_x_UnGd_Rkts__70_mm_Hydra_70_M151_HE,
        )
        LAU_61___19_x_UnGd_Rkts__70_mm_Hydra_70_M156_SM = (
            2,
            Weapons.LAU_61___19_x_UnGd_Rkts__70_mm_Hydra_70_M156_SM,
        )
        _3_x_4_5_inch_M8_UnGd_Rocket = (2, Weapons._3_x_4_5_inch_M8_UnGd_Rocket)
        SUU_25___8_x_Illumination_Flare__LUU_2B = (
            2,
            Weapons.SUU_25___8_x_Illumination_Flare__LUU_2B,
        )
        HVAR__UnGd_Rkt = (2, Weapons.HVAR__UnGd_Rkt)
        toilet_bomb = (2, WeaponsVWV.toilet_bomb)

    class Pylon3:
        AN_M30A1___100lb_GP_Bomb_LD = (3, Weapons.AN_M30A1___100lb_GP_Bomb_LD)
        AN_M57___250lb_GP_Bomb_LD = (3, Weapons.AN_M57___250lb_GP_Bomb_LD)
        # ERRR {AN-M81}
        # ERRR {AN-M88}
        AN_M64___500lb_GP_Bomb_LD = (3, Weapons.AN_M64___500lb_GP_Bomb_LD)
        Mk_81___250lb_GP_Bomb_LD = (3, Weapons.Mk_81___250lb_GP_Bomb_LD)
        Mk_82___500lb_GP_Bomb_LD = (3, Weapons.Mk_82___500lb_GP_Bomb_LD)
        Mk_20_Rockeye___490lbs_CBU__247_x_HEAT_Bomblets = (
            3,
            Weapons.Mk_20_Rockeye___490lbs_CBU__247_x_HEAT_Bomblets,
        )
        LAU_68___7_x_UnGd_Rkts__70_mm_Hydra_70_M151_HE = (
            3,
            Weapons.LAU_68___7_x_UnGd_Rkts__70_mm_Hydra_70_M151_HE,
        )
        LAU_61___19_x_UnGd_Rkts__70_mm_Hydra_70_M156_SM = (
            3,
            Weapons.LAU_61___19_x_UnGd_Rkts__70_mm_Hydra_70_M156_SM,
        )
        _3_x_4_5_inch_M8_UnGd_Rocket = (3, Weapons._3_x_4_5_inch_M8_UnGd_Rocket)
        SUU_25___8_x_Illumination_Flare__LUU_2B = (
            3,
            Weapons.SUU_25___8_x_Illumination_Flare__LUU_2B,
        )
        HVAR__UnGd_Rkt = (3, Weapons.HVAR__UnGd_Rkt)
        toilet_bomb = (3, WeaponsVWV.toilet_bomb)

    class Pylon4:
        AN_M30A1___100lb_GP_Bomb_LD = (4, Weapons.AN_M30A1___100lb_GP_Bomb_LD)
        AN_M57___250lb_GP_Bomb_LD = (4, Weapons.AN_M57___250lb_GP_Bomb_LD)
        # ERRR {AN-M81}
        # ERRR {AN-M88}
        AN_M64___500lb_GP_Bomb_LD = (4, Weapons.AN_M64___500lb_GP_Bomb_LD)
        Mk_81___250lb_GP_Bomb_LD = (4, Weapons.Mk_81___250lb_GP_Bomb_LD)
        Mk_82___500lb_GP_Bomb_LD = (4, Weapons.Mk_82___500lb_GP_Bomb_LD)
        Mk_20_Rockeye___490lbs_CBU__247_x_HEAT_Bomblets = (
            4,
            Weapons.Mk_20_Rockeye___490lbs_CBU__247_x_HEAT_Bomblets,
        )
        LAU_68___7_x_UnGd_Rkts__70_mm_Hydra_70_M151_HE = (
            4,
            Weapons.LAU_68___7_x_UnGd_Rkts__70_mm_Hydra_70_M151_HE,
        )
        LAU_61___19_x_UnGd_Rkts__70_mm_Hydra_70_M156_SM = (
            4,
            Weapons.LAU_61___19_x_UnGd_Rkts__70_mm_Hydra_70_M156_SM,
        )
        _3_x_4_5_inch_M8_UnGd_Rocket = (4, Weapons._3_x_4_5_inch_M8_UnGd_Rocket)
        SUU_25___8_x_Illumination_Flare__LUU_2B = (
            4,
            Weapons.SUU_25___8_x_Illumination_Flare__LUU_2B,
        )
        HVAR__UnGd_Rkt = (4, Weapons.HVAR__UnGd_Rkt)
        toilet_bomb = (4, WeaponsVWV.toilet_bomb)

    class Pylon5:
        AN_M30A1___100lb_GP_Bomb_LD = (5, Weapons.AN_M30A1___100lb_GP_Bomb_LD)
        AN_M57___250lb_GP_Bomb_LD = (5, Weapons.AN_M57___250lb_GP_Bomb_LD)
        # ERRR {AN-M81}
        # ERRR {AN-M88}
        AN_M64___500lb_GP_Bomb_LD = (5, Weapons.AN_M64___500lb_GP_Bomb_LD)
        Mk_81___250lb_GP_Bomb_LD = (5, Weapons.Mk_81___250lb_GP_Bomb_LD)
        Mk_82___500lb_GP_Bomb_LD = (5, Weapons.Mk_82___500lb_GP_Bomb_LD)
        Mk_20_Rockeye___490lbs_CBU__247_x_HEAT_Bomblets = (
            5,
            Weapons.Mk_20_Rockeye___490lbs_CBU__247_x_HEAT_Bomblets,
        )
        LAU_68___7_x_UnGd_Rkts__70_mm_Hydra_70_M151_HE = (
            5,
            Weapons.LAU_68___7_x_UnGd_Rkts__70_mm_Hydra_70_M151_HE,
        )
        LAU_61___19_x_UnGd_Rkts__70_mm_Hydra_70_M156_SM = (
            5,
            Weapons.LAU_61___19_x_UnGd_Rkts__70_mm_Hydra_70_M156_SM,
        )
        _3_x_4_5_inch_M8_UnGd_Rocket = (5, Weapons._3_x_4_5_inch_M8_UnGd_Rocket)
        SUU_25___8_x_Illumination_Flare__LUU_2B = (
            5,
            Weapons.SUU_25___8_x_Illumination_Flare__LUU_2B,
        )
        HVAR__UnGd_Rkt = (5, Weapons.HVAR__UnGd_Rkt)
        toilet_bomb = (5, WeaponsVWV.toilet_bomb)

    class Pylon6:
        AN_M30A1___100lb_GP_Bomb_LD = (6, Weapons.AN_M30A1___100lb_GP_Bomb_LD)
        AN_M57___250lb_GP_Bomb_LD = (6, Weapons.AN_M57___250lb_GP_Bomb_LD)
        # ERRR {AN-M81}
        # ERRR {AN-M88}
        AN_M64___500lb_GP_Bomb_LD = (6, Weapons.AN_M64___500lb_GP_Bomb_LD)
        Mk_81___250lb_GP_Bomb_LD = (6, Weapons.Mk_81___250lb_GP_Bomb_LD)
        Mk_82___500lb_GP_Bomb_LD = (6, Weapons.Mk_82___500lb_GP_Bomb_LD)
        Mk_20_Rockeye___490lbs_CBU__247_x_HEAT_Bomblets = (
            6,
            Weapons.Mk_20_Rockeye___490lbs_CBU__247_x_HEAT_Bomblets,
        )
        LAU_68___7_x_UnGd_Rkts__70_mm_Hydra_70_M151_HE = (
            6,
            Weapons.LAU_68___7_x_UnGd_Rkts__70_mm_Hydra_70_M151_HE,
        )
        LAU_61___19_x_UnGd_Rkts__70_mm_Hydra_70_M156_SM = (
            6,
            Weapons.LAU_61___19_x_UnGd_Rkts__70_mm_Hydra_70_M156_SM,
        )
        _3_x_4_5_inch_M8_UnGd_Rocket = (6, Weapons._3_x_4_5_inch_M8_UnGd_Rocket)
        SUU_25___8_x_Illumination_Flare__LUU_2B = (
            6,
            Weapons.SUU_25___8_x_Illumination_Flare__LUU_2B,
        )
        HVAR__UnGd_Rkt = (6, Weapons.HVAR__UnGd_Rkt)
        toilet_bomb = (6, WeaponsVWV.toilet_bomb)

    class Pylon7:
        AN_M30A1___100lb_GP_Bomb_LD = (7, Weapons.AN_M30A1___100lb_GP_Bomb_LD)
        AN_M57___250lb_GP_Bomb_LD = (7, Weapons.AN_M57___250lb_GP_Bomb_LD)
        AN_M64___500lb_GP_Bomb_LD = (7, Weapons.AN_M64___500lb_GP_Bomb_LD)
        AN_M65___1000lb_GP_Bomb_LD = (7, Weapons.AN_M65___1000lb_GP_Bomb_LD)
        # ERRR {AN-M81}
        # ERRR {AN-M88}
        M117___750lb_GP_Bomb_LD = (7, Weapons.M117___750lb_GP_Bomb_LD)
        Mk_20_Rockeye___490lbs_CBU__247_x_HEAT_Bomblets = (
            7,
            Weapons.Mk_20_Rockeye___490lbs_CBU__247_x_HEAT_Bomblets,
        )
        Mk_81___250lb_GP_Bomb_LD = (7, Weapons.Mk_81___250lb_GP_Bomb_LD)
        Mk_82___500lb_GP_Bomb_LD = (7, Weapons.Mk_82___500lb_GP_Bomb_LD)
        Mk_83___1000lb_GP_Bomb_LD = (7, Weapons.Mk_83___1000lb_GP_Bomb_LD)
        Mk_84___2000lb_GP_Bomb_LD = (7, Weapons.Mk_84___2000lb_GP_Bomb_LD)
        SUU_25___8_x_Illumination_Flare__LUU_2B = (
            7,
            Weapons.SUU_25___8_x_Illumination_Flare__LUU_2B,
        )
        AERO_1D_300_Gallons_Fuel_Tank__ = (7, Weapons.AERO_1D_300_Gallons_Fuel_Tank__)
        # ERRR {DFT-150gal}
        # ERRR {DFT-150gal_EMPTY}
        _3_x_4_5_inch_M8_UnGd_Rocket = (7, Weapons._3_x_4_5_inch_M8_UnGd_Rocket)
        LAU_61___19_x_UnGd_Rkts__70_mm_Hydra_70_M156_SM = (
            7,
            Weapons.LAU_61___19_x_UnGd_Rkts__70_mm_Hydra_70_M156_SM,
        )
        LAU_61___19_x_UnGd_Rkts__70_mm_Hydra_70_M151_HE_ = (
            7,
            Weapons.LAU_61___19_x_UnGd_Rkts__70_mm_Hydra_70_M151_HE_,
        )
        LAU_10___4_x_UnGd_Rkts__127_mm_Zuni_Mk__24_Mod__1_HE = (
            7,
            Weapons.LAU_10___4_x_UnGd_Rkts__127_mm_Zuni_Mk__24_Mod__1_HE,
        )
        _VWV_Tiny_Tim = (7, WeaponsVWV._VWV_Tiny_Tim)
        LTF_5b_Aerial_Torpedo = (7, Weapons.LTF_5b_Aerial_Torpedo)
        DIS_mk46torp = (7, Weapons.DIS_mk46torp)
        toilet_bomb = (7, WeaponsVWV.toilet_bomb)

    # ERRR {mk77mod1}
    # ERRR {mk77mod0}

    class Pylon8:
        AN_M30A1___100lb_GP_Bomb_LD = (8, Weapons.AN_M30A1___100lb_GP_Bomb_LD)
        AN_M57___250lb_GP_Bomb_LD = (8, Weapons.AN_M57___250lb_GP_Bomb_LD)
        AN_M64___500lb_GP_Bomb_LD = (8, Weapons.AN_M64___500lb_GP_Bomb_LD)
        AN_M65___1000lb_GP_Bomb_LD = (8, Weapons.AN_M65___1000lb_GP_Bomb_LD)
        # ERRR {AN-M81}
        # ERRR {AN-M88}
        M117___750lb_GP_Bomb_LD = (8, Weapons.M117___750lb_GP_Bomb_LD)
        Mk_20_Rockeye___490lbs_CBU__247_x_HEAT_Bomblets = (
            8,
            Weapons.Mk_20_Rockeye___490lbs_CBU__247_x_HEAT_Bomblets,
        )
        Mk_82___500lb_GP_Bomb_LD = (8, Weapons.Mk_82___500lb_GP_Bomb_LD)
        Mk_83___1000lb_GP_Bomb_LD = (8, Weapons.Mk_83___1000lb_GP_Bomb_LD)
        Mk_84___2000lb_GP_Bomb_LD = (8, Weapons.Mk_84___2000lb_GP_Bomb_LD)
        SUU_25___8_x_Illumination_Flare__LUU_2B = (
            8,
            Weapons.SUU_25___8_x_Illumination_Flare__LUU_2B,
        )
        AERO_1D_300_Gallons_Fuel_Tank__ = (8, Weapons.AERO_1D_300_Gallons_Fuel_Tank__)
        LTF_5b_Aerial_Torpedo = (8, Weapons.LTF_5b_Aerial_Torpedo)
        DIS_mk46torp = (8, Weapons.DIS_mk46torp)

    # ERRR {mk77mod1}
    # ERRR {mk77mod0}

    class Pylon9:
        AN_M30A1___100lb_GP_Bomb_LD = (9, Weapons.AN_M30A1___100lb_GP_Bomb_LD)
        AN_M57___250lb_GP_Bomb_LD = (9, Weapons.AN_M57___250lb_GP_Bomb_LD)
        AN_M64___500lb_GP_Bomb_LD = (9, Weapons.AN_M64___500lb_GP_Bomb_LD)
        AN_M65___1000lb_GP_Bomb_LD = (9, Weapons.AN_M65___1000lb_GP_Bomb_LD)
        # ERRR {AN-M81}
        # ERRR {AN-M88}
        Mk_81___250lb_GP_Bomb_LD = (9, Weapons.Mk_81___250lb_GP_Bomb_LD)
        M117___750lb_GP_Bomb_LD = (9, Weapons.M117___750lb_GP_Bomb_LD)
        Mk_20_Rockeye___490lbs_CBU__247_x_HEAT_Bomblets = (
            9,
            Weapons.Mk_20_Rockeye___490lbs_CBU__247_x_HEAT_Bomblets,
        )
        Mk_82___500lb_GP_Bomb_LD = (9, Weapons.Mk_82___500lb_GP_Bomb_LD)
        Mk_83___1000lb_GP_Bomb_LD = (9, Weapons.Mk_83___1000lb_GP_Bomb_LD)
        Mk_84___2000lb_GP_Bomb_LD = (9, Weapons.Mk_84___2000lb_GP_Bomb_LD)
        SUU_25___8_x_Illumination_Flare__LUU_2B = (
            9,
            Weapons.SUU_25___8_x_Illumination_Flare__LUU_2B,
        )
        AERO_1D_300_Gallons_Fuel_Tank__ = (9, Weapons.AERO_1D_300_Gallons_Fuel_Tank__)
        # ERRR {DFT-150gal}
        # ERRR {DFT-150gal_EMPTY}
        _3_x_4_5_inch_M8_UnGd_Rocket = (9, Weapons._3_x_4_5_inch_M8_UnGd_Rocket)
        LAU_61___19_x_UnGd_Rkts__70_mm_Hydra_70_M156_SM = (
            9,
            Weapons.LAU_61___19_x_UnGd_Rkts__70_mm_Hydra_70_M156_SM,
        )
        LAU_61___19_x_UnGd_Rkts__70_mm_Hydra_70_M151_HE_ = (
            9,
            Weapons.LAU_61___19_x_UnGd_Rkts__70_mm_Hydra_70_M151_HE_,
        )
        LAU_10___4_x_UnGd_Rkts__127_mm_Zuni_Mk__24_Mod__1_HE = (
            9,
            Weapons.LAU_10___4_x_UnGd_Rkts__127_mm_Zuni_Mk__24_Mod__1_HE,
        )
        _VWV_Tiny_Tim = (9, WeaponsVWV._VWV_Tiny_Tim)
        LTF_5b_Aerial_Torpedo = (9, Weapons.LTF_5b_Aerial_Torpedo)
        DIS_mk46torp = (9, Weapons.DIS_mk46torp)
        toilet_bomb = (9, WeaponsVWV.toilet_bomb)

    # ERRR {mk77mod1}
    # ERRR {mk77mod0}

    class Pylon10:
        AN_M30A1___100lb_GP_Bomb_LD = (10, Weapons.AN_M30A1___100lb_GP_Bomb_LD)
        AN_M57___250lb_GP_Bomb_LD = (10, Weapons.AN_M57___250lb_GP_Bomb_LD)
        # ERRR {AN-M81}
        # ERRR {AN-M88}
        AN_M64___500lb_GP_Bomb_LD = (10, Weapons.AN_M64___500lb_GP_Bomb_LD)
        Mk_81___250lb_GP_Bomb_LD = (10, Weapons.Mk_81___250lb_GP_Bomb_LD)
        Mk_82___500lb_GP_Bomb_LD = (10, Weapons.Mk_82___500lb_GP_Bomb_LD)
        Mk_20_Rockeye___490lbs_CBU__247_x_HEAT_Bomblets = (
            10,
            Weapons.Mk_20_Rockeye___490lbs_CBU__247_x_HEAT_Bomblets,
        )
        LAU_68___7_x_UnGd_Rkts__70_mm_Hydra_70_M151_HE = (
            10,
            Weapons.LAU_68___7_x_UnGd_Rkts__70_mm_Hydra_70_M151_HE,
        )
        LAU_61___19_x_UnGd_Rkts__70_mm_Hydra_70_M156_SM = (
            10,
            Weapons.LAU_61___19_x_UnGd_Rkts__70_mm_Hydra_70_M156_SM,
        )
        _3_x_4_5_inch_M8_UnGd_Rocket = (10, Weapons._3_x_4_5_inch_M8_UnGd_Rocket)
        SUU_25___8_x_Illumination_Flare__LUU_2B = (
            10,
            Weapons.SUU_25___8_x_Illumination_Flare__LUU_2B,
        )
        HVAR__UnGd_Rkt = (10, Weapons.HVAR__UnGd_Rkt)
        toilet_bomb = (10, WeaponsVWV.toilet_bomb)

    class Pylon11:
        AN_M30A1___100lb_GP_Bomb_LD = (11, Weapons.AN_M30A1___100lb_GP_Bomb_LD)
        AN_M57___250lb_GP_Bomb_LD = (11, Weapons.AN_M57___250lb_GP_Bomb_LD)
        # ERRR {AN-M81}
        # ERRR {AN-M88}
        AN_M64___500lb_GP_Bomb_LD = (11, Weapons.AN_M64___500lb_GP_Bomb_LD)
        Mk_81___250lb_GP_Bomb_LD = (11, Weapons.Mk_81___250lb_GP_Bomb_LD)
        Mk_82___500lb_GP_Bomb_LD = (11, Weapons.Mk_82___500lb_GP_Bomb_LD)
        Mk_20_Rockeye___490lbs_CBU__247_x_HEAT_Bomblets = (
            11,
            Weapons.Mk_20_Rockeye___490lbs_CBU__247_x_HEAT_Bomblets,
        )
        LAU_68___7_x_UnGd_Rkts__70_mm_Hydra_70_M151_HE = (
            11,
            Weapons.LAU_68___7_x_UnGd_Rkts__70_mm_Hydra_70_M151_HE,
        )
        LAU_61___19_x_UnGd_Rkts__70_mm_Hydra_70_M156_SM = (
            11,
            Weapons.LAU_61___19_x_UnGd_Rkts__70_mm_Hydra_70_M156_SM,
        )
        _3_x_4_5_inch_M8_UnGd_Rocket = (11, Weapons._3_x_4_5_inch_M8_UnGd_Rocket)
        SUU_25___8_x_Illumination_Flare__LUU_2B = (
            11,
            Weapons.SUU_25___8_x_Illumination_Flare__LUU_2B,
        )
        HVAR__UnGd_Rkt = (11, Weapons.HVAR__UnGd_Rkt)
        toilet_bomb = (11, WeaponsVWV.toilet_bomb)

    class Pylon12:
        AN_M30A1___100lb_GP_Bomb_LD = (12, Weapons.AN_M30A1___100lb_GP_Bomb_LD)
        AN_M57___250lb_GP_Bomb_LD = (12, Weapons.AN_M57___250lb_GP_Bomb_LD)
        # ERRR {AN-M81}
        # ERRR {AN-M88}
        AN_M64___500lb_GP_Bomb_LD = (12, Weapons.AN_M64___500lb_GP_Bomb_LD)
        Mk_81___250lb_GP_Bomb_LD = (12, Weapons.Mk_81___250lb_GP_Bomb_LD)
        Mk_82___500lb_GP_Bomb_LD = (12, Weapons.Mk_82___500lb_GP_Bomb_LD)
        Mk_20_Rockeye___490lbs_CBU__247_x_HEAT_Bomblets = (
            12,
            Weapons.Mk_20_Rockeye___490lbs_CBU__247_x_HEAT_Bomblets,
        )
        LAU_68___7_x_UnGd_Rkts__70_mm_Hydra_70_M151_HE = (
            12,
            Weapons.LAU_68___7_x_UnGd_Rkts__70_mm_Hydra_70_M151_HE,
        )
        LAU_61___19_x_UnGd_Rkts__70_mm_Hydra_70_M156_SM = (
            12,
            Weapons.LAU_61___19_x_UnGd_Rkts__70_mm_Hydra_70_M156_SM,
        )
        _3_x_4_5_inch_M8_UnGd_Rocket = (12, Weapons._3_x_4_5_inch_M8_UnGd_Rocket)
        SUU_25___8_x_Illumination_Flare__LUU_2B = (
            12,
            Weapons.SUU_25___8_x_Illumination_Flare__LUU_2B,
        )
        HVAR__UnGd_Rkt = (12, Weapons.HVAR__UnGd_Rkt)
        toilet_bomb = (12, WeaponsVWV.toilet_bomb)

    class Pylon13:
        AN_M30A1___100lb_GP_Bomb_LD = (13, Weapons.AN_M30A1___100lb_GP_Bomb_LD)
        AN_M57___250lb_GP_Bomb_LD = (13, Weapons.AN_M57___250lb_GP_Bomb_LD)
        # ERRR {AN-M81}
        # ERRR {AN-M88}
        AN_M64___500lb_GP_Bomb_LD = (13, Weapons.AN_M64___500lb_GP_Bomb_LD)
        Mk_81___250lb_GP_Bomb_LD = (13, Weapons.Mk_81___250lb_GP_Bomb_LD)
        Mk_82___500lb_GP_Bomb_LD = (13, Weapons.Mk_82___500lb_GP_Bomb_LD)
        Mk_20_Rockeye___490lbs_CBU__247_x_HEAT_Bomblets = (
            13,
            Weapons.Mk_20_Rockeye___490lbs_CBU__247_x_HEAT_Bomblets,
        )
        LAU_68___7_x_UnGd_Rkts__70_mm_Hydra_70_M151_HE = (
            13,
            Weapons.LAU_68___7_x_UnGd_Rkts__70_mm_Hydra_70_M151_HE,
        )
        LAU_61___19_x_UnGd_Rkts__70_mm_Hydra_70_M156_SM = (
            13,
            Weapons.LAU_61___19_x_UnGd_Rkts__70_mm_Hydra_70_M156_SM,
        )
        _3_x_4_5_inch_M8_UnGd_Rocket = (13, Weapons._3_x_4_5_inch_M8_UnGd_Rocket)
        SUU_25___8_x_Illumination_Flare__LUU_2B = (
            13,
            Weapons.SUU_25___8_x_Illumination_Flare__LUU_2B,
        )
        HVAR__UnGd_Rkt = (13, Weapons.HVAR__UnGd_Rkt)
        toilet_bomb = (13, WeaponsVWV.toilet_bomb)

    class Pylon14:
        AN_M30A1___100lb_GP_Bomb_LD = (14, Weapons.AN_M30A1___100lb_GP_Bomb_LD)
        AN_M57___250lb_GP_Bomb_LD = (14, Weapons.AN_M57___250lb_GP_Bomb_LD)
        # ERRR {AN-M81}
        # ERRR {AN-M88}
        AN_M64___500lb_GP_Bomb_LD = (14, Weapons.AN_M64___500lb_GP_Bomb_LD)
        Mk_81___250lb_GP_Bomb_LD = (14, Weapons.Mk_81___250lb_GP_Bomb_LD)
        Mk_82___500lb_GP_Bomb_LD = (14, Weapons.Mk_82___500lb_GP_Bomb_LD)
        Mk_20_Rockeye___490lbs_CBU__247_x_HEAT_Bomblets = (
            14,
            Weapons.Mk_20_Rockeye___490lbs_CBU__247_x_HEAT_Bomblets,
        )
        LAU_68___7_x_UnGd_Rkts__70_mm_Hydra_70_M151_HE = (
            14,
            Weapons.LAU_68___7_x_UnGd_Rkts__70_mm_Hydra_70_M151_HE,
        )
        LAU_61___19_x_UnGd_Rkts__70_mm_Hydra_70_M156_SM = (
            14,
            Weapons.LAU_61___19_x_UnGd_Rkts__70_mm_Hydra_70_M156_SM,
        )
        _3_x_4_5_inch_M8_UnGd_Rocket = (14, Weapons._3_x_4_5_inch_M8_UnGd_Rocket)
        SUU_25___8_x_Illumination_Flare__LUU_2B = (
            14,
            Weapons.SUU_25___8_x_Illumination_Flare__LUU_2B,
        )
        HVAR__UnGd_Rkt = (14, Weapons.HVAR__UnGd_Rkt)
        toilet_bomb = (14, WeaponsVWV.toilet_bomb)

    class Pylon15:
        AN_M30A1___100lb_GP_Bomb_LD = (15, Weapons.AN_M30A1___100lb_GP_Bomb_LD)
        AN_M57___250lb_GP_Bomb_LD = (15, Weapons.AN_M57___250lb_GP_Bomb_LD)
        # ERRR {AN-M81}
        # ERRR {AN-M88}
        AN_M64___500lb_GP_Bomb_LD = (15, Weapons.AN_M64___500lb_GP_Bomb_LD)
        Mk_81___250lb_GP_Bomb_LD = (15, Weapons.Mk_81___250lb_GP_Bomb_LD)
        Mk_82___500lb_GP_Bomb_LD = (15, Weapons.Mk_82___500lb_GP_Bomb_LD)
        Mk_20_Rockeye___490lbs_CBU__247_x_HEAT_Bomblets = (
            15,
            Weapons.Mk_20_Rockeye___490lbs_CBU__247_x_HEAT_Bomblets,
        )
        LAU_68___7_x_UnGd_Rkts__70_mm_Hydra_70_M151_HE = (
            15,
            Weapons.LAU_68___7_x_UnGd_Rkts__70_mm_Hydra_70_M151_HE,
        )
        LAU_61___19_x_UnGd_Rkts__70_mm_Hydra_70_M156_SM = (
            15,
            Weapons.LAU_61___19_x_UnGd_Rkts__70_mm_Hydra_70_M156_SM,
        )
        _3_x_4_5_inch_M8_UnGd_Rocket = (15, Weapons._3_x_4_5_inch_M8_UnGd_Rocket)
        SUU_25___8_x_Illumination_Flare__LUU_2B = (
            15,
            Weapons.SUU_25___8_x_Illumination_Flare__LUU_2B,
        )
        HVAR__UnGd_Rkt = (15, Weapons.HVAR__UnGd_Rkt)
        toilet_bomb = (15, WeaponsVWV.toilet_bomb)

    pylons: Set[int] = {1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15}

    tasks = [
        task.GroundAttack,
        task.CAS,
        task.AFAC,
        task.RunwayAttack,
        task.AntishipStrike,
    ]
    task_default = task.CAS


@planemod
class vwv_ra_5(PlaneType):
    id = "vwv_ra-5"
    height = 5.91
    width = 16.16
    length = 23.32
    fuel_max = 10000
    max_speed = 2469.6

    livery_name = "VWV_RA-5"  # from type

    pylons: Set[int] = set()

    tasks = [task.Reconnaissance]
    task_default = task.Reconnaissance


@planemod
class vwv_crusader(PlaneType):
    id = "vwv_crusader"
    flyable = True
    height = 4.8
    width = 10.72
    length = 16.61
    fuel_max = 4096
    max_speed = 1976.4
    chaff = 120
    flare = 120
    charge_total = 240
    chaff_charge_size = 1
    flare_charge_size = 1
    category = "Interceptor"  # {78EFB7A2-FD52-4b57-A6A6-3BF0E1D6555F}
    radio_frequency = 127.5

    livery_name = "VWV_CRUSADER"  # from type

    class Pylon1:
        LAU3_HE151 = (1, Weapons.LAU3_HE151)
        LAU3_HE5 = (1, Weapons.LAU3_HE5)
        BRU_33_2_x_LAU_10___4_x_UnGd_Rkts__127_mm_Zuni_Mk__24_Mod__1_HE = (
            1,
            Weapons.BRU_33_2_x_LAU_10___4_x_UnGd_Rkts__127_mm_Zuni_Mk__24_Mod__1_HE,
        )
        BRU_33_with_2_x_Mk_82___500lb_GP_Bomb_LD = (
            1,
            Weapons.BRU_33_with_2_x_Mk_82___500lb_GP_Bomb_LD,
        )
        BRU_33_with_2_x_Mk_82_Snakeye___500lb_GP_Bomb_HD = (
            1,
            Weapons.BRU_33_with_2_x_Mk_82_Snakeye___500lb_GP_Bomb_HD,
        )
        LAU_10___4_x_UnGd_Rkts__127_mm_Zuni_Mk__24_Mod__1_HE = (
            1,
            Weapons.LAU_10___4_x_UnGd_Rkts__127_mm_Zuni_Mk__24_Mod__1_HE,
        )
        _2_Mk_82_Snakeye____ = (1, Weapons._2_Mk_82_Snakeye____)
        _2_Mk_82____ = (1, Weapons._2_Mk_82____)
        BRU_41A_with_4_x_Mk_82___500lb_GP_Bomb_HD_Left = (
            1,
            WeaponsVWV.BRU_41A_with_4_x_Mk_82___500lb_GP_Bomb_HD_Left,
        )
        BRU_41A_with_4_x_Mk_82_Snakeye___500lb_GP_Bomb_HD_Left = (
            1,
            WeaponsVWV.BRU_41A_with_4_x_Mk_82_Snakeye___500lb_GP_Bomb_HD_Left,
        )
        M117___750lb_GP_Bomb_LD = (1, Weapons.M117___750lb_GP_Bomb_LD)
        Mk_84___2000lb_GP_Bomb_LD = (1, Weapons.Mk_84___2000lb_GP_Bomb_LD)

    # ERRR {DFT-300gal_LR}
    # ERRR {DFT-300gal_LR_EMPTY}
    # ERRR {DFT-150gal}
    # ERRR {DFT-150gal_EMPTY}
    # ERRR <CLEAN>

    class Pylon2:
        AIM_9B_Sidewinder_IR_AAM = (2, Weapons.AIM_9B_Sidewinder_IR_AAM)
        AIM_9C_Sidewinder_SARH_AAM = (2, WeaponsVWV.AIM_9C_Sidewinder_SARH_AAM)
        AIM_9D_Sidewinder_IR_AAM = (2, WeaponsVWV.AIM_9D_Sidewinder_IR_AAM)
        AIM_9J_Sidewinder_IR_AAM = (2, Weapons.AIM_9J_Sidewinder_IR_AAM)
        LAU_10___4_x_UnGd_Rkts__127_mm_Zuni_Mk__24_Mod__1_HE = (
            2,
            Weapons.LAU_10___4_x_UnGd_Rkts__127_mm_Zuni_Mk__24_Mod__1_HE,
        )

    class Pylon3:
        AIM_9B_Sidewinder_IR_AAM = (3, Weapons.AIM_9B_Sidewinder_IR_AAM)
        AIM_9C_Sidewinder_SARH_AAM = (3, WeaponsVWV.AIM_9C_Sidewinder_SARH_AAM)
        AIM_9D_Sidewinder_IR_AAM = (3, WeaponsVWV.AIM_9D_Sidewinder_IR_AAM)
        AIM_9J_Sidewinder_IR_AAM = (3, Weapons.AIM_9J_Sidewinder_IR_AAM)
        LAU_10___4_x_UnGd_Rkts__127_mm_Zuni_Mk__24_Mod__1_HE = (
            3,
            Weapons.LAU_10___4_x_UnGd_Rkts__127_mm_Zuni_Mk__24_Mod__1_HE,
        )

    class Pylon4:
        AIM_9B_Sidewinder_IR_AAM = (4, Weapons.AIM_9B_Sidewinder_IR_AAM)
        AIM_9C_Sidewinder_SARH_AAM = (4, WeaponsVWV.AIM_9C_Sidewinder_SARH_AAM)
        AIM_9D_Sidewinder_IR_AAM = (4, WeaponsVWV.AIM_9D_Sidewinder_IR_AAM)
        AIM_9J_Sidewinder_IR_AAM = (4, Weapons.AIM_9J_Sidewinder_IR_AAM)
        LAU_10___4_x_UnGd_Rkts__127_mm_Zuni_Mk__24_Mod__1_HE = (
            4,
            Weapons.LAU_10___4_x_UnGd_Rkts__127_mm_Zuni_Mk__24_Mod__1_HE,
        )

    class Pylon5:
        AIM_9B_Sidewinder_IR_AAM = (5, Weapons.AIM_9B_Sidewinder_IR_AAM)
        AIM_9C_Sidewinder_SARH_AAM = (5, WeaponsVWV.AIM_9C_Sidewinder_SARH_AAM)
        AIM_9D_Sidewinder_IR_AAM = (5, WeaponsVWV.AIM_9D_Sidewinder_IR_AAM)
        AIM_9J_Sidewinder_IR_AAM = (5, Weapons.AIM_9J_Sidewinder_IR_AAM)
        LAU_10___4_x_UnGd_Rkts__127_mm_Zuni_Mk__24_Mod__1_HE = (
            5,
            Weapons.LAU_10___4_x_UnGd_Rkts__127_mm_Zuni_Mk__24_Mod__1_HE,
        )

    class Pylon6:
        LAU3_HE151 = (6, Weapons.LAU3_HE151)
        LAU3_HE5 = (6, Weapons.LAU3_HE5)
        BRU_33_2_x_LAU_10___4_x_UnGd_Rkts__127_mm_Zuni_Mk__24_Mod__1_HE = (
            6,
            Weapons.BRU_33_2_x_LAU_10___4_x_UnGd_Rkts__127_mm_Zuni_Mk__24_Mod__1_HE,
        )
        BRU_33_with_2_x_Mk_82___500lb_GP_Bomb_LD = (
            6,
            Weapons.BRU_33_with_2_x_Mk_82___500lb_GP_Bomb_LD,
        )
        BRU_33_with_2_x_Mk_82_Snakeye___500lb_GP_Bomb_HD = (
            6,
            Weapons.BRU_33_with_2_x_Mk_82_Snakeye___500lb_GP_Bomb_HD,
        )
        LAU_10___4_x_UnGd_Rkts__127_mm_Zuni_Mk__24_Mod__1_HE = (
            6,
            Weapons.LAU_10___4_x_UnGd_Rkts__127_mm_Zuni_Mk__24_Mod__1_HE,
        )
        _2_Mk_82_Snakeye_____ = (6, Weapons._2_Mk_82_Snakeye_____)
        _2_Mk_82_____ = (6, Weapons._2_Mk_82_____)
        BRU_41A_with_4_x_Mk_82___500lb_GP_Bomb_HD_Right = (
            6,
            WeaponsVWV.BRU_41A_with_4_x_Mk_82___500lb_GP_Bomb_HD_Right,
        )
        BRU_41A_with_4_x_Mk_82_Snakeye___500lb_GP_Bomb_HD_Right = (
            6,
            WeaponsVWV.BRU_41A_with_4_x_Mk_82_Snakeye___500lb_GP_Bomb_HD_Right,
        )
        M117___750lb_GP_Bomb_LD = (6, Weapons.M117___750lb_GP_Bomb_LD)
        Mk_84___2000lb_GP_Bomb_LD = (6, Weapons.Mk_84___2000lb_GP_Bomb_LD)

    # ERRR {DFT-300gal_LR}
    # ERRR {DFT-300gal_LR_EMPTY}
    # ERRR {DFT-150gal}
    # ERRR {DFT-150gal_EMPTY}
    # ERRR <CLEAN>

    pylons: Set[int] = {1, 2, 3, 4, 5, 6}

    tasks = [
        task.CAP,
        task.Escort,
        task.FighterSweep,
        task.Intercept,
        task.Reconnaissance,
        task.GroundAttack,
        task.CAS,
        task.AntishipStrike,
    ]
    task_default = task.CAP


@planemod
class vwv_mig17f(PlaneType):
    id = "vwv_mig17f"
    height = 3.8
    width = 9.628
    length = 11.264
    fuel_max = 1170
    max_speed = 1144.8
    category = "Interceptor"  # {78EFB7A2-FD52-4b57-A6A6-3BF0E1D6555F}
    radio_frequency = 127.5

    livery_name = "VWV_MIG17F"  # from type

    class Pylon1:
        FAB_50 = (1, Weapons.FAB_50)
        OFAB_250_270___250_kg_GP_Bomb_LD = (1, Weapons.OFAB_250_270___250_kg_GP_Bomb_LD)
        B_8V20A_CM = (1, Weapons.B_8V20A_CM)
        B_8V20A_OM = (1, Weapons.B_8V20A_OM)
        B_8M1___20_S_8OFP2 = (1, Weapons.B_8M1___20_S_8OFP2)
        # ERRR B-8V20A - 20 S-8OFP2
        UB_16UM___16_S_5M = (1, Weapons.UB_16UM___16_S_5M)
        FAB_100M = (1, Weapons.FAB_100M)
        UPK_23_250___2_x_23mm__GSh_23L_Autocannon_Pod = (
            1,
            Weapons.UPK_23_250___2_x_23mm__GSh_23L_Autocannon_Pod,
        )
        PTB400_MIG15 = (1, Weapons.PTB400_MIG15)

    class Pylon2:
        FAB_50 = (2, Weapons.FAB_50)
        OFAB_250_270___250_kg_GP_Bomb_LD = (2, Weapons.OFAB_250_270___250_kg_GP_Bomb_LD)
        B_8V20A_CM = (2, Weapons.B_8V20A_CM)
        B_8V20A_OM = (2, Weapons.B_8V20A_OM)
        B_8M1___20_S_8OFP2 = (2, Weapons.B_8M1___20_S_8OFP2)
        # ERRR B-8V20A - 20 S-8OFP2
        UB_16UM___16_S_5M = (2, Weapons.UB_16UM___16_S_5M)
        FAB_100M = (2, Weapons.FAB_100M)
        UPK_23_250___2_x_23mm__GSh_23L_Autocannon_Pod = (
            2,
            Weapons.UPK_23_250___2_x_23mm__GSh_23L_Autocannon_Pod,
        )
        PTB400_MIG15 = (2, Weapons.PTB400_MIG15)

    pylons: Set[int] = {1, 2}

    tasks = [
        task.CAP,
        task.Escort,
        task.FighterSweep,
        task.Intercept,
        task.Reconnaissance,
        task.GroundAttack,
        task.CAS,
        task.AFAC,
        task.RunwayAttack,
        task.AntishipStrike,
    ]
    task_default = task.CAP


@planemod
class vwv_mig21mf(PlaneType):
    id = "vwv_mig21mf"
    height = 4.1
    width = 7.15
    length = 14.5
    fuel_max = 2650
    max_speed = 2232
    category = "Interceptor"  # {78EFB7A2-FD52-4b57-A6A6-3BF0E1D6555F}
    radio_frequency = 127.5

    livery_name = "VWV_MIG21MF"  # from type

    class Pylon1:
        OFAB_100_120___100_kg_GP_Bomb_LD = (1, Weapons.OFAB_100_120___100_kg_GP_Bomb_LD)
        OFAB_250_270___250_kg_GP_Bomb_LD = (1, Weapons.OFAB_250_270___250_kg_GP_Bomb_LD)
        APU_13MT_with_R_13M__AA_2_Atoll_D____IR_AAM = (
            1,
            Weapons.APU_13MT_with_R_13M__AA_2_Atoll_D____IR_AAM,
        )
        APU_13U_2_with_R_3S__AA_2_Atoll_B____IR_AAM = (
            1,
            Weapons.APU_13U_2_with_R_3S__AA_2_Atoll_B____IR_AAM,
        )
        UB_16UM___16_S_5M = (1, Weapons.UB_16UM___16_S_5M)
        APU_60_1M_with_R_60__AA_8_Aphid____IR_AAM = (
            1,
            Weapons.APU_60_1M_with_R_60__AA_8_Aphid____IR_AAM,
        )

    class Pylon2:
        OFAB_100_120___100_kg_GP_Bomb_LD = (2, Weapons.OFAB_100_120___100_kg_GP_Bomb_LD)
        FAB_100_x_4 = (2, Weapons.FAB_100_x_4)
        OFAB_250_270___250_kg_GP_Bomb_LD = (2, Weapons.OFAB_250_270___250_kg_GP_Bomb_LD)
        FAB_500M_62___500_kg_GP_Bomb_LD = (2, Weapons.FAB_500M_62___500_kg_GP_Bomb_LD)
        APU_13MT_with_R_13M__AA_2_Atoll_D____IR_AAM = (
            2,
            Weapons.APU_13MT_with_R_13M__AA_2_Atoll_D____IR_AAM,
        )
        APU_13U_2_with_R_3R__AA_2_Atoll_C____Semi_Active_AAM = (
            2,
            Weapons.APU_13U_2_with_R_3R__AA_2_Atoll_C____Semi_Active_AAM,
        )
        APU_13U_2_with_R_3S__AA_2_Atoll_B____IR_AAM = (
            2,
            Weapons.APU_13U_2_with_R_3S__AA_2_Atoll_B____IR_AAM,
        )
        UB_16UM___16_S_5M = (2, Weapons.UB_16UM___16_S_5M)
        UB_32M___32_S_5M = (2, Weapons.UB_32M___32_S_5M)
        S_24A__21____180_kg__cumulative_unguided_rocket = (
            2,
            Weapons.S_24A__21____180_kg__cumulative_unguided_rocket,
        )
        S_24B__21____180_kg__fragmented_unguided_rocket = (
            2,
            Weapons.S_24B__21____180_kg__fragmented_unguided_rocket,
        )
        APU_60_1M_with_R_60__AA_8_Aphid____IR_AAM = (
            2,
            Weapons.APU_60_1M_with_R_60__AA_8_Aphid____IR_AAM,
        )
        APU_60_2M_with_2_x_R_60__AA_8_Aphid____IR_AAM = (
            2,
            Weapons.APU_60_2M_with_2_x_R_60__AA_8_Aphid____IR_AAM,
        )

    class Pylon3:
        OFAB_100_120___100_kg_GP_Bomb_LD = (3, Weapons.OFAB_100_120___100_kg_GP_Bomb_LD)
        OFAB_250_270___250_kg_GP_Bomb_LD = (3, Weapons.OFAB_250_270___250_kg_GP_Bomb_LD)
        FAB_500M_62___500_kg_GP_Bomb_LD = (3, Weapons.FAB_500M_62___500_kg_GP_Bomb_LD)
        Fuel_Tank_490_L_Central__21_ = (3, Weapons.Fuel_Tank_490_L_Central__21_)
        Fuel_Tank_800_L__21_ = (3, Weapons.Fuel_Tank_800_L__21_)
        RN_28___260_kg__nuclear_bomb__free_fall = (
            3,
            Weapons.RN_28___260_kg__nuclear_bomb__free_fall,
        )

    class Pylon4:
        OFAB_100_120___100_kg_GP_Bomb_LD = (4, Weapons.OFAB_100_120___100_kg_GP_Bomb_LD)
        FAB_100_x_4 = (4, Weapons.FAB_100_x_4)
        OFAB_250_270___250_kg_GP_Bomb_LD = (4, Weapons.OFAB_250_270___250_kg_GP_Bomb_LD)
        FAB_500M_62___500_kg_GP_Bomb_LD = (4, Weapons.FAB_500M_62___500_kg_GP_Bomb_LD)
        APU_13MT_with_R_13M__AA_2_Atoll_D____IR_AAM = (
            4,
            Weapons.APU_13MT_with_R_13M__AA_2_Atoll_D____IR_AAM,
        )
        APU_13U_2_with_R_3R__AA_2_Atoll_C____Semi_Active_AAM = (
            4,
            Weapons.APU_13U_2_with_R_3R__AA_2_Atoll_C____Semi_Active_AAM,
        )
        APU_13U_2_with_R_3S__AA_2_Atoll_B____IR_AAM = (
            4,
            Weapons.APU_13U_2_with_R_3S__AA_2_Atoll_B____IR_AAM,
        )
        UB_16UM___16_S_5M = (4, Weapons.UB_16UM___16_S_5M)
        UB_32M___32_S_5M = (4, Weapons.UB_32M___32_S_5M)
        S_24A__21____180_kg__cumulative_unguided_rocket = (
            4,
            Weapons.S_24A__21____180_kg__cumulative_unguided_rocket,
        )
        S_24B__21____180_kg__fragmented_unguided_rocket = (
            4,
            Weapons.S_24B__21____180_kg__fragmented_unguided_rocket,
        )
        APU_60_1M_with_R_60__AA_8_Aphid____IR_AAM = (
            4,
            Weapons.APU_60_1M_with_R_60__AA_8_Aphid____IR_AAM,
        )
        APU_60_2M_with_2_x_R_60__AA_8_Aphid____IR_AAM_ = (
            4,
            Weapons.APU_60_2M_with_2_x_R_60__AA_8_Aphid____IR_AAM_,
        )

    class Pylon5:
        OFAB_100_120___100_kg_GP_Bomb_LD = (5, Weapons.OFAB_100_120___100_kg_GP_Bomb_LD)
        OFAB_250_270___250_kg_GP_Bomb_LD = (5, Weapons.OFAB_250_270___250_kg_GP_Bomb_LD)
        APU_13MT_with_R_13M__AA_2_Atoll_D____IR_AAM = (
            5,
            Weapons.APU_13MT_with_R_13M__AA_2_Atoll_D____IR_AAM,
        )
        APU_13U_2_with_R_3S__AA_2_Atoll_B____IR_AAM = (
            5,
            Weapons.APU_13U_2_with_R_3S__AA_2_Atoll_B____IR_AAM,
        )
        UB_16UM___16_S_5M = (5, Weapons.UB_16UM___16_S_5M)
        APU_60_1M_with_R_60__AA_8_Aphid____IR_AAM = (
            5,
            Weapons.APU_60_1M_with_R_60__AA_8_Aphid____IR_AAM,
        )

    class Pylon6:
        SPRD_99 = (6, Weapons.SPRD_99)

    pylons: Set[int] = {1, 2, 3, 4, 5, 6}

    tasks = [
        task.CAP,
        task.Escort,
        task.FighterSweep,
        task.Intercept,
        task.GroundAttack,
        task.CAS,
        task.AntishipStrike,
    ]
    task_default = task.CAP


@planemod
class vwv_o_1(PlaneType):
    id = "vwv_o-1"
    height = 2.22
    width = 10.97
    length = 7.85
    fuel_max = 115
    max_speed = 158.4
    radio_frequency = 225

    livery_name = "VWV_O-1"  # from type

    class Pylon1:
        _3_x_4_5_inch_M8_UnGd_Rocket = (1, Weapons._3_x_4_5_inch_M8_UnGd_Rocket)
        SUU_25___8_x_Illumination_Flare__LUU_2B = (
            1,
            Weapons.SUU_25___8_x_Illumination_Flare__LUU_2B,
        )
        LAU_68___7_x_UnGd_Rkts__70_mm_Mk_4_FFAR_M156_SM = (
            1,
            Weapons.LAU_68___7_x_UnGd_Rkts__70_mm_Mk_4_FFAR_M156_SM,
        )
        LAU_68___7_x_UnGd_Rkts__70_mm_Mk_4_FFAR_Mk_1_HE = (
            1,
            Weapons.LAU_68___7_x_UnGd_Rkts__70_mm_Mk_4_FFAR_Mk_1_HE,
        )
        LAU_68___7_x_UnGd_Rkts__70_mm_Mk_4_FFAR_Mk_5_HEAT = (
            1,
            Weapons.LAU_68___7_x_UnGd_Rkts__70_mm_Mk_4_FFAR_Mk_5_HEAT,
        )
        Telson_8___8_x_UnGd_Rkts__68_mm_SNEB_Type_254_H1_SM_Red = (
            1,
            Weapons.Telson_8___8_x_UnGd_Rkts__68_mm_SNEB_Type_254_H1_SM_Red,
        )
        Telson_8___8_x_UnGd_Rkts__68_mm_SNEB_Type_254_H1_SM_Yellow = (
            1,
            Weapons.Telson_8___8_x_UnGd_Rkts__68_mm_SNEB_Type_254_H1_SM_Yellow,
        )
        Telson_8___8_x_UnGd_Rkts__68_mm_SNEB_Type_254_H1_SM_Green = (
            1,
            Weapons.Telson_8___8_x_UnGd_Rkts__68_mm_SNEB_Type_254_H1_SM_Green,
        )
        Telson_8___8_x_UnGd_Rkts__68_mm_SNEB_Type_256_H1_HE_Frag = (
            1,
            Weapons.Telson_8___8_x_UnGd_Rkts__68_mm_SNEB_Type_256_H1_HE_Frag,
        )

    class Pylon2:
        _3_x_4_5_inch_M8_UnGd_Rocket = (2, Weapons._3_x_4_5_inch_M8_UnGd_Rocket)
        SUU_25___8_x_Illumination_Flare__LUU_2B = (
            2,
            Weapons.SUU_25___8_x_Illumination_Flare__LUU_2B,
        )
        LAU_68___7_x_UnGd_Rkts__70_mm_Mk_4_FFAR_M156_SM = (
            2,
            Weapons.LAU_68___7_x_UnGd_Rkts__70_mm_Mk_4_FFAR_M156_SM,
        )
        LAU_68___7_x_UnGd_Rkts__70_mm_Mk_4_FFAR_Mk_1_HE = (
            2,
            Weapons.LAU_68___7_x_UnGd_Rkts__70_mm_Mk_4_FFAR_Mk_1_HE,
        )
        LAU_68___7_x_UnGd_Rkts__70_mm_Mk_4_FFAR_Mk_5_HEAT = (
            2,
            Weapons.LAU_68___7_x_UnGd_Rkts__70_mm_Mk_4_FFAR_Mk_5_HEAT,
        )
        Telson_8___8_x_UnGd_Rkts__68_mm_SNEB_Type_254_H1_SM_Red = (
            2,
            Weapons.Telson_8___8_x_UnGd_Rkts__68_mm_SNEB_Type_254_H1_SM_Red,
        )
        Telson_8___8_x_UnGd_Rkts__68_mm_SNEB_Type_254_H1_SM_Yellow = (
            2,
            Weapons.Telson_8___8_x_UnGd_Rkts__68_mm_SNEB_Type_254_H1_SM_Yellow,
        )
        Telson_8___8_x_UnGd_Rkts__68_mm_SNEB_Type_254_H1_SM_Green = (
            2,
            Weapons.Telson_8___8_x_UnGd_Rkts__68_mm_SNEB_Type_254_H1_SM_Green,
        )
        Telson_8___8_x_UnGd_Rkts__68_mm_SNEB_Type_256_H1_HE_Frag = (
            2,
            Weapons.Telson_8___8_x_UnGd_Rkts__68_mm_SNEB_Type_256_H1_HE_Frag,
        )

    class Pylon3:
        _3_x_4_5_inch_M8_UnGd_Rocket = (3, Weapons._3_x_4_5_inch_M8_UnGd_Rocket)
        SUU_25___8_x_Illumination_Flare__LUU_2B = (
            3,
            Weapons.SUU_25___8_x_Illumination_Flare__LUU_2B,
        )
        LAU_68___7_x_UnGd_Rkts__70_mm_Mk_4_FFAR_M156_SM = (
            3,
            Weapons.LAU_68___7_x_UnGd_Rkts__70_mm_Mk_4_FFAR_M156_SM,
        )
        LAU_68___7_x_UnGd_Rkts__70_mm_Mk_4_FFAR_Mk_1_HE = (
            3,
            Weapons.LAU_68___7_x_UnGd_Rkts__70_mm_Mk_4_FFAR_Mk_1_HE,
        )
        LAU_68___7_x_UnGd_Rkts__70_mm_Mk_4_FFAR_Mk_5_HEAT = (
            3,
            Weapons.LAU_68___7_x_UnGd_Rkts__70_mm_Mk_4_FFAR_Mk_5_HEAT,
        )
        Telson_8___8_x_UnGd_Rkts__68_mm_SNEB_Type_254_H1_SM_Red = (
            3,
            Weapons.Telson_8___8_x_UnGd_Rkts__68_mm_SNEB_Type_254_H1_SM_Red,
        )
        Telson_8___8_x_UnGd_Rkts__68_mm_SNEB_Type_254_H1_SM_Yellow = (
            3,
            Weapons.Telson_8___8_x_UnGd_Rkts__68_mm_SNEB_Type_254_H1_SM_Yellow,
        )
        Telson_8___8_x_UnGd_Rkts__68_mm_SNEB_Type_254_H1_SM_Green = (
            3,
            Weapons.Telson_8___8_x_UnGd_Rkts__68_mm_SNEB_Type_254_H1_SM_Green,
        )
        Telson_8___8_x_UnGd_Rkts__68_mm_SNEB_Type_256_H1_HE_Frag = (
            3,
            Weapons.Telson_8___8_x_UnGd_Rkts__68_mm_SNEB_Type_256_H1_HE_Frag,
        )

    class Pylon4:
        _3_x_4_5_inch_M8_UnGd_Rocket = (4, Weapons._3_x_4_5_inch_M8_UnGd_Rocket)
        SUU_25___8_x_Illumination_Flare__LUU_2B = (
            4,
            Weapons.SUU_25___8_x_Illumination_Flare__LUU_2B,
        )
        LAU_68___7_x_UnGd_Rkts__70_mm_Mk_4_FFAR_M156_SM = (
            4,
            Weapons.LAU_68___7_x_UnGd_Rkts__70_mm_Mk_4_FFAR_M156_SM,
        )
        LAU_68___7_x_UnGd_Rkts__70_mm_Mk_4_FFAR_Mk_1_HE = (
            4,
            Weapons.LAU_68___7_x_UnGd_Rkts__70_mm_Mk_4_FFAR_Mk_1_HE,
        )
        LAU_68___7_x_UnGd_Rkts__70_mm_Mk_4_FFAR_Mk_5_HEAT = (
            4,
            Weapons.LAU_68___7_x_UnGd_Rkts__70_mm_Mk_4_FFAR_Mk_5_HEAT,
        )
        Telson_8___8_x_UnGd_Rkts__68_mm_SNEB_Type_254_H1_SM_Red = (
            4,
            Weapons.Telson_8___8_x_UnGd_Rkts__68_mm_SNEB_Type_254_H1_SM_Red,
        )
        Telson_8___8_x_UnGd_Rkts__68_mm_SNEB_Type_254_H1_SM_Yellow = (
            4,
            Weapons.Telson_8___8_x_UnGd_Rkts__68_mm_SNEB_Type_254_H1_SM_Yellow,
        )
        Telson_8___8_x_UnGd_Rkts__68_mm_SNEB_Type_254_H1_SM_Green = (
            4,
            Weapons.Telson_8___8_x_UnGd_Rkts__68_mm_SNEB_Type_254_H1_SM_Green,
        )
        Telson_8___8_x_UnGd_Rkts__68_mm_SNEB_Type_256_H1_HE_Frag = (
            4,
            Weapons.Telson_8___8_x_UnGd_Rkts__68_mm_SNEB_Type_256_H1_HE_Frag,
        )

    pylons: Set[int] = {1, 2, 3, 4}

    tasks = [task.AFAC, task.CAS, task.Reconnaissance, task.Transport]
    task_default = task.AFAC


@shipmod
class ATCH(unittype.ShipType):
    id = "ATCH"
    name = "[VWV] ATC(H) Tango"
    plane_num = 0
    helicopter_num = 1
    parking = 1
    detection_range = 5000
    threat_range = 3000
    air_weapon_dist = 3000


@shipmod
class ATCH_Heavy(unittype.ShipType):
    id = "ATCH_Heavy"
    name = "[VWV] ATC(H) Tango Heavy"
    plane_num = 0
    helicopter_num = 1
    parking = 1
    detection_range = 5000
    threat_range = 3000
    air_weapon_dist = 3000


@shipmod
class CCB(unittype.ShipType):
    id = "CCB"
    name = "[VWV] CCB Charlie"
    detection_range = 5000
    threat_range = 3000
    air_weapon_dist = 3000


@shipmod
class USS_New_Jersey(unittype.ShipType):
    id = "USS New Jersey"
    name = "[VWV] BB-62 USS New Jersey 1968"
    plane_num = 0
    helicopter_num = 1
    parking = 1
    detection_range = 130000
    threat_range = 16642
    air_weapon_dist = 16642


@shipmod
class USS_Oklahoma_City(unittype.ShipType):
    id = "USS Oklahoma City"
    name = "[VWV] CLG-5 USS Oklahoma City"
    plane_num = 0
    helicopter_num = 1
    parking = 1
    detection_range = 480000
    threat_range = 160000
    air_weapon_dist = 160000


@shipmod
class USS_Bon_Homme_Richard(unittype.ShipType):
    id = "USS Bon Homme Richard"
    name = "[VWV] CVA-31 Bon Homme Richard"
    plane_num = 40
    helicopter_num = 8
    parking = 2
    detection_range = 28000
    threat_range = 16642
    air_weapon_dist = 16642


@shipmod
class Essex_SCB125(unittype.ShipType):
    id = "essex_scb125"
    name = "[VWV] CV Essex Class SCB-125"
    plane_num = 40
    helicopter_num = 8
    parking = 2
    detection_range = 28000
    threat_range = 16642
    air_weapon_dist = 16642


@shipmod
class USS_Enterprise_1966(unittype.ShipType):
    id = "USS Enterprise 1966"
    name = "[VWV] CVAN-65 USS Enterprise '66"
    plane_num = 36
    helicopter_num = 12
    parking = 4
    detection_range = 50000
    threat_range = 25000
    air_weapon_dist = 25000


@shipmod
class USS_Enterprise_1969(unittype.ShipType):
    id = "USS Enterprise 1969"
    name = "[VWV] CVAN-65 USS Enterprise '69"
    plane_num = 36
    helicopter_num = 12
    parking = 4
    detection_range = 250000
    threat_range = 27000
    air_weapon_dist = 27000


@shipmod
class USS_Fletcher(unittype.ShipType):
    id = "USS Fletcher"
    name = "[VWV] DD USS Fletcher FRAM II"
    plane_num = 1
    helicopter_num = 1
    parking = 1
    detection_range = 45000
    threat_range = 18650
    air_weapon_dist = 18650


@shipmod
class USS_Mullany(unittype.ShipType):
    id = "USS Mullany"
    name = "[VWV] DD-528 USS Mullany"
    detection_range = 45000
    threat_range = 16642
    air_weapon_dist = 16642


@shipmod
class USS_Sumner(unittype.ShipType):
    id = "USS Sumner"
    name = "[VWV] DD-692 USS Allen M. Sumner"
    plane_num = 0
    helicopter_num = 1
    parking = 1
    detection_range = 45000
    threat_range = 16642
    air_weapon_dist = 16642


@shipmod
class USS_Laffey(unittype.ShipType):
    id = "USS Laffey"
    name = "[VWV] DD-724 USS Laffey"
    plane_num = 0
    helicopter_num = 1
    parking = 1
    detection_range = 45000
    threat_range = 16642
    air_weapon_dist = 16642


@shipmod
class USS_Forrest_Sherman(unittype.ShipType):
    id = "USS Forrest Sherman"
    name = "[VWV] DD-931 USS Forrest Sherman"
    detection_range = 45000
    threat_range = 15728
    air_weapon_dist = 15728


@shipmod
class USS_Bigelow(unittype.ShipType):
    id = "USS Bigelow"
    name = "[VWV] DD-942 USS Bigelow"
    detection_range = 45000
    threat_range = 15728
    air_weapon_dist = 15728


@shipmod
class USS_Knox(unittype.ShipType):
    id = "USS Knox"
    name = "[VWV] DE-1052 USS Knox"
    plane_num = 0
    helicopter_num = 1
    parking = 1
    detection_range = 45000
    threat_range = 14155
    air_weapon_dist = 14155


@shipmod
class USS_Gray(unittype.ShipType):
    id = "USS Gray"
    name = "[VWV] DE-1054 USS Gray"
    plane_num = 0
    helicopter_num = 1
    parking = 1
    detection_range = 45000
    threat_range = 27000
    air_weapon_dist = 27000


@shipmod
class USS_Kirk(unittype.ShipType):
    id = "USS Kirk"
    name = "[VWV] DE-1087 USS Kirk"
    plane_num = 0
    helicopter_num = 1
    parking = 1
    detection_range = 45000
    threat_range = 14155
    air_weapon_dist = 14155


@shipmod
class PBR_MKII(unittype.ShipType):
    id = "PBR_MKII"
    name = "[VWV] Patrol Boat, River MkII"
    detection_range = 40000
    threat_range = 5200
    air_weapon_dist = 5200


@shipmod
class P4(unittype.ShipType):
    id = "P4"
    name = "[VWV] P 4 Torpedo Boat"
    detection_range = 3000
    threat_range = 1000
    air_weapon_dist = 1000


@shipmod
class vap_us_seafloat(unittype.ShipType):
    id = "vap_us_seafloat"
    name = "VAP US Sea Float Barge"
    helicopter_num = 4
    parking = 4
    detection_range = 0
    threat_range = 0
    air_weapon_dist = 0


@helicoptermod
class vwv_ch46d(HelicopterType):
    id = "vwv_ch46d"
    height = 5.08
    width = 15.24
    length = 13.92
    fuel_max = 1080
    max_speed = 267
    radio_frequency = 225

    property_defaults: Dict[str, Any] = {
        "FoldRotor": False,
    }

    class Properties:

        class FoldRotor:
            id = "FoldRotor"

    properties = {
        "FoldRotor": UnitPropertyDescription(
            identifier="FoldRotor",
            control="checkbox",
            label="Fold Main Rotor",
            default=False,
            weight_when_on=0,
            w_ctrl=20,
        ),
    }

    livery_name = "VWV_CH46D"  # from type

    pylons: Set[int] = set()

    tasks = [task.Transport, task.Reconnaissance]
    task_default = task.Transport


@helicoptermod
class vwv_ch46d_late(HelicopterType):
    id = "vwv_ch46d_late"
    height = 5.08
    width = 15.24
    length = 13.92
    fuel_max = 1080
    max_speed = 267
    chaff = 0
    flare = 60
    charge_total = 60
    chaff_charge_size = 0
    flare_charge_size = 1
    radio_frequency = 225

    property_defaults: Dict[str, Any] = {
        "FoldRotor": False,
        "RemoveCMDS": False,
    }

    class Properties:

        class FoldRotor:
            id = "FoldRotor"

        class RemoveCMDS:
            id = "RemoveCMDS"

    properties = {
        "FoldRotor": UnitPropertyDescription(
            identifier="FoldRotor",
            control="checkbox",
            label="Fold Main Rotor",
            default=False,
            weight_when_on=0,
            w_ctrl=20,
        ),
        "RemoveCMDS": UnitPropertyDescription(
            identifier="RemoveCMDS",
            control="checkbox",
            label="Remove CM Dispensers",
            default=False,
            weight_when_on=-15,
            w_ctrl=20,
        ),
    }

    livery_name = "VWV_CH46D_LATE"  # from type

    pylons: Set[int] = set()

    tasks = [task.Transport, task.Reconnaissance]
    task_default = task.Transport


@planemod
class vwv_crusader_np(PlaneType):
    id = "vwv_crusader_np"
    height = 4.8
    width = 10.72
    length = 16.61
    fuel_max = 4096
    max_speed = 1976.4
    chaff = 120
    flare = 120
    charge_total = 240
    chaff_charge_size = 1
    flare_charge_size = 1
    category = "Interceptor"  # {78EFB7A2-FD52-4b57-A6A6-3BF0E1D6555F}
    radio_frequency = 127.5

    livery_name = "VWV_CRUSADER_NP"  # from type

    class Pylon2:
        AIM_9B_Sidewinder_IR_AAM = (2, Weapons.AIM_9B_Sidewinder_IR_AAM)
        AIM_9J_Sidewinder_IR_AAM = (2, Weapons.AIM_9J_Sidewinder_IR_AAM)
        R550_Magic_1_IR_AAM = (2, Weapons.R550_Magic_1_IR_AAM)

    class Pylon3:
        AIM_9B_Sidewinder_IR_AAM = (3, Weapons.AIM_9B_Sidewinder_IR_AAM)
        AIM_9J_Sidewinder_IR_AAM = (3, Weapons.AIM_9J_Sidewinder_IR_AAM)
        R550_Magic_1_IR_AAM = (3, Weapons.R550_Magic_1_IR_AAM)

    class Pylon4:
        AIM_9B_Sidewinder_IR_AAM = (4, Weapons.AIM_9B_Sidewinder_IR_AAM)
        AIM_9J_Sidewinder_IR_AAM = (4, Weapons.AIM_9J_Sidewinder_IR_AAM)
        R550_Magic_1_IR_AAM = (4, Weapons.R550_Magic_1_IR_AAM)

    class Pylon5:
        AIM_9B_Sidewinder_IR_AAM = (5, Weapons.AIM_9B_Sidewinder_IR_AAM)
        AIM_9J_Sidewinder_IR_AAM = (5, Weapons.AIM_9J_Sidewinder_IR_AAM)
        R550_Magic_1_IR_AAM = (5, Weapons.R550_Magic_1_IR_AAM)

    pylons: Set[int] = {2, 3, 4, 5}

    tasks = [
        task.CAP,
        task.Escort,
        task.FighterSweep,
        task.Intercept,
        task.Reconnaissance,
    ]
    task_default = task.CAP


@planemod
class vwv_ec_121(PlaneType):
    id = "vwv_ec-121"
    height = 7.54
    width = 38.47
    length = 35.41
    fuel_max = 21000
    max_speed = 480.96
    category = "AWACS"  # {D2BC159C-5B7D-40cf-92CD-44DF3E99FAA9}
    radio_frequency = 127.5

    livery_name = "VWV_EC-121"  # from type

    pylons: Set[int] = set()

    tasks = [task.AWACS, task.Transport]
    task_default = task.AWACS


@planemod
class vwv_l_1049(PlaneType):
    id = "vwv_l-1049"
    height = 7.54
    width = 38.47
    length = 35.41
    fuel_max = 17850
    max_speed = 531
    radio_frequency = 127.5

    livery_name = "VWV_L-1049"  # from type

    pylons: Set[int] = set()

    tasks = [task.Transport]
    task_default = task.Transport


@planemod
class vwv_rf101b(PlaneType):
    id = "vwv_rf101b"
    height = 5.49
    width = 12.09
    length = 20.55
    fuel_max = 7770
    max_speed = 2448
    chaff = 0
    flare = 0
    charge_total = 0
    chaff_charge_size = 0
    flare_charge_size = 0
    category = "Interceptor"  # {78EFB7A2-FD52-4b57-A6A6-3BF0E1D6555F}
    radio_frequency = 127.5

    livery_name = "VWV_RF101B"  # from type

    pylons: Set[int] = set()

    tasks = [task.Reconnaissance]
    task_default = task.Reconnaissance


@planemod
class vwv_a_37_dragonfly(PlaneType):
    id = "a_37_dragonfly"
    flyable = True
    height = 2.7
    width = 10.93
    length = 8.92
    fuel_max = 1540
    max_speed = 813.6
    radio_frequency = 225

    livery_name = "A_37_DRAGONFLY"  # from type

    class Pylon1:
        Mk_82___500lb_GP_Bomb_LD = (1, Weapons.Mk_82___500lb_GP_Bomb_LD)
        # ERRR {mk77mod1}
        # ERRR {M260_HYDRA_WP}
        # ERRR {M260_HYDRA}
        LAU_131___7_x_UnGd_Rkts__70_mm_Hydra_70_Mk_1_HE = (
            1,
            Weapons.LAU_131___7_x_UnGd_Rkts__70_mm_Hydra_70_Mk_1_HE,
        )
        AIM_9B_Sidewinder_IR_AAM = (1, Weapons.AIM_9B_Sidewinder_IR_AAM)

    class Pylon2:
        Mk_82___500lb_GP_Bomb_LD = (2, Weapons.Mk_82___500lb_GP_Bomb_LD)
        # ERRR {mk77mod1}
        # ERRR {M260_HYDRA}
        LAU_131___7_x_UnGd_Rkts__70_mm_Hydra_70_Mk_1_HE = (
            2,
            Weapons.LAU_131___7_x_UnGd_Rkts__70_mm_Hydra_70_Mk_1_HE,
        )

    class Pylon3:
        Mk_82___500lb_GP_Bomb_LD = (3, Weapons.Mk_82___500lb_GP_Bomb_LD)
        # ERRR {mk77mod1}
        # ERRR {M260_HYDRA}
        LAU_131___7_x_UnGd_Rkts__70_mm_Hydra_70_Mk_1_HE = (
            3,
            Weapons.LAU_131___7_x_UnGd_Rkts__70_mm_Hydra_70_Mk_1_HE,
        )

    class Pylon4:
        Mk_82___500lb_GP_Bomb_LD = (4, Weapons.Mk_82___500lb_GP_Bomb_LD)
        # ERRR {mk77mod1}
        # ERRR {M260_HYDRA}
        LAU_131___7_x_UnGd_Rkts__70_mm_Hydra_70_Mk_1_HE = (
            4,
            Weapons.LAU_131___7_x_UnGd_Rkts__70_mm_Hydra_70_Mk_1_HE,
        )

    class Pylon5:
        Mk_82___500lb_GP_Bomb_LD = (5, Weapons.Mk_82___500lb_GP_Bomb_LD)
        # ERRR {mk77mod1}
        # ERRR {M260_HYDRA}
        LAU_131___7_x_UnGd_Rkts__70_mm_Hydra_70_Mk_1_HE = (
            5,
            Weapons.LAU_131___7_x_UnGd_Rkts__70_mm_Hydra_70_Mk_1_HE,
        )

    class Pylon6:
        Mk_82___500lb_GP_Bomb_LD = (6, Weapons.Mk_82___500lb_GP_Bomb_LD)
        # ERRR {mk77mod1}
        # ERRR {M260_HYDRA}
        LAU_131___7_x_UnGd_Rkts__70_mm_Hydra_70_Mk_1_HE = (
            6,
            Weapons.LAU_131___7_x_UnGd_Rkts__70_mm_Hydra_70_Mk_1_HE,
        )

    class Pylon7:
        Mk_82___500lb_GP_Bomb_LD = (7, Weapons.Mk_82___500lb_GP_Bomb_LD)
        # ERRR {mk77mod1}
        # ERRR {M260_HYDRA}
        LAU_131___7_x_UnGd_Rkts__70_mm_Hydra_70_Mk_1_HE = (
            7,
            Weapons.LAU_131___7_x_UnGd_Rkts__70_mm_Hydra_70_Mk_1_HE,
        )

    class Pylon8:
        Mk_82___500lb_GP_Bomb_LD = (8, Weapons.Mk_82___500lb_GP_Bomb_LD)
        # ERRR {mk77mod1}
        # ERRR {M260_HYDRA}
        LAU_131___7_x_UnGd_Rkts__70_mm_Hydra_70_Mk_1_HE = (
            8,
            Weapons.LAU_131___7_x_UnGd_Rkts__70_mm_Hydra_70_Mk_1_HE,
        )
        AIM_9B_Sidewinder_IR_AAM = (8, Weapons.AIM_9B_Sidewinder_IR_AAM)

    class Pylon9:
        dragonfly_fuel_tanks = (9, WeaponsVWV.dragonfly_fuel_tanks)

    pylons: Set[int] = {1, 2, 3, 4, 5, 6, 7, 8, 9}

    tasks = [
        task.GroundAttack,
        task.CAS,
        task.AFAC,
        task.RunwayAttack,
        task.AntishipStrike,
    ]
    task_default = task.GroundAttack


@helicoptermod
class uh2a(HelicopterType):
    id = "uh2a"
    height = 4.11
    width = 13.41
    length = 11.48
    fuel_max = 836
    max_speed = 261
    radio_frequency = 225

    property_defaults: Dict[str, Any] = {
        "FoldRotor": False,
    }

    class Properties:

        class FoldRotor:
            id = "FoldRotor"

    properties = {
        "FoldRotor": UnitPropertyDescription(
            identifier="FoldRotor",
            control="checkbox",
            label="Fold Main Rotor",
            default=False,
            weight_when_on=0,
            w_ctrl=150,
        ),
    }

    livery_name = "UH2A"  # from livery_entry

    class Pylon1:
        SH2F_Fuel_Tank_120_gallons_R = (1, WeaponsVWV.SH2F_Fuel_Tank_120_gallons_R)

    class Pylon2:
        SH2F_Fuel_Tank_120_gallons_L = (2, WeaponsVWV.SH2F_Fuel_Tank_120_gallons_L)

    pylons: Set[int] = {1, 2}

    tasks = [task.Transport, task.Reconnaissance]
    task_default = task.Transport


@helicoptermod
class uh2b(HelicopterType):
    id = "uh2b"
    height = 4.11
    width = 13.41
    length = 11.48
    fuel_max = 836
    max_speed = 261
    radio_frequency = 225

    property_defaults: Dict[str, Any] = {
        "FoldRotor": False,
    }

    class Properties:

        class FoldRotor:
            id = "FoldRotor"

    properties = {
        "FoldRotor": UnitPropertyDescription(
            identifier="FoldRotor",
            control="checkbox",
            label="Fold Main Rotor",
            default=False,
            weight_when_on=0,
            w_ctrl=150,
        ),
    }

    livery_name = "UH2B"  # from livery_entry

    class Pylon1:
        SH2F_Fuel_Tank_120_gallons_R = (1, WeaponsVWV.SH2F_Fuel_Tank_120_gallons_R)

    class Pylon2:
        SH2F_Fuel_Tank_120_gallons_L = (2, WeaponsVWV.SH2F_Fuel_Tank_120_gallons_L)

    pylons: Set[int] = {1, 2}

    tasks = [task.Transport, task.Reconnaissance]
    task_default = task.Transport


@helicoptermod
class uh2c(HelicopterType):
    id = "uh2c"
    height = 4.4
    width = 13.41
    length = 11.48
    fuel_max = 836
    max_speed = 265
    radio_frequency = 225

    property_defaults: Dict[str, Any] = {
        "FoldRotor": False,
    }

    class Properties:

        class FoldRotor:
            id = "FoldRotor"

    properties = {
        "FoldRotor": UnitPropertyDescription(
            identifier="FoldRotor",
            control="checkbox",
            label="Fold Main Rotor",
            default=False,
            weight_when_on=0,
            w_ctrl=150,
        ),
    }

    livery_name = "UH2C"  # from livery_entry

    class Pylon1:
        SH2F_Fuel_Tank_120_gallons_R = (1, WeaponsVWV.SH2F_Fuel_Tank_120_gallons_R)

    class Pylon2:
        SH2F_Fuel_Tank_120_gallons_L = (2, WeaponsVWV.SH2F_Fuel_Tank_120_gallons_L)

    pylons: Set[int] = {1, 2}

    tasks = [task.Transport, task.Reconnaissance]
    task_default = task.Transport


@helicoptermod
class sh2f(HelicopterType):
    id = "sh2f"
    height = 4.4
    width = 13.41
    length = 11.68
    fuel_max = 816
    max_speed = 265
    radio_frequency = 225

    property_defaults: Dict[str, Any] = {
        "FoldRotor": False,
    }

    class Properties:

        class FoldRotor:
            id = "FoldRotor"

    properties = {
        "FoldRotor": UnitPropertyDescription(
            identifier="FoldRotor",
            control="checkbox",
            label="Fold Main Rotor",
            default=False,
            weight_when_on=0,
            w_ctrl=150,
        ),
    }

    livery_name = "SH2F"  # from livery_entry

    class Pylon1:
        SH2F_MAD = (1, WeaponsVWV.SH2F_MAD)

    class Pylon2:
        SH2F_Fuel_Tank_120_gallons_R = (2, WeaponsVWV.SH2F_Fuel_Tank_120_gallons_R)

    class Pylon3:
        SH2F_Fuel_Tank_120_gallons_L = (3, WeaponsVWV.SH2F_Fuel_Tank_120_gallons_L)

    class Pylon4:
        DIS_mk46torp = (4, Weapons.DIS_mk46torp)

    pylons: Set[int] = {1, 2, 3, 4}

    tasks = [task.AntishipStrike, task.Transport, task.Reconnaissance]
    task_default = task.AntishipStrike


@vehiclemod
class vwv_vn_guardTower(unittype.VehicleType):
    id = "vwv_vn_guardTower"
    name = "[VWV] VC Guard Tower (armed)"
    detection_range = 1000
    threat_range = 500
    air_weapon_dist = 500


@vehiclemod
class vap_mutt_gun(unittype.VehicleType):
    id = "vap_mutt_gun"
    name = "VAP US MUTT Gun"
    detection_range = 3500
    threat_range = 6850
    air_weapon_dist = 6850


@vehiclemod
class vap_type63_mlrs(unittype.VehicleType):
    id = "vap_type63_mlrs"
    name = "VAP VC Type63 107mm MLRS"
    detection_range = 0
    threat_range = 8500
    air_weapon_dist = 8500


@vehiclemod
class vap_vc_bicycle_mortar(unittype.VehicleType):
    id = "vap_vc_bicycle_mortar"
    name = "VAP VC Bicycle Mortar"
    detection_range = 0
    threat_range = 7000
    air_weapon_dist = 7000


@vehiclemod
class vap_m35_gun_truck(unittype.VehicleType):
    id = "vap_m35_gun_truck"
    name = "VAP US M35 Gun Truck"
    detection_range = 0
    threat_range = 4500
    air_weapon_dist = 4500


@vehiclemod
class vap_zis_150_aa(unittype.VehicleType):
    id = "vap_zis_150_aa"
    name = "VAP VC ZiS-150 AA Type 96"
    detection_range = 7000
    threat_range = 6800
    air_weapon_dist = 6800


@vehiclemod
class vap_vc_bunker_single(unittype.VehicleType):
    id = "vap_vc_bunker_single"
    name = "VAP VC Bunker"
    detection_range = 1500
    threat_range = 550
    air_weapon_dist = 550


@vehiclemod
class vap_vc_mg_nest(unittype.VehicleType):
    id = "vap_vc_mg_nest"
    name = "VAP VC MG Nest"
    detection_range = 1000
    threat_range = 550
    air_weapon_dist = 550


@vehiclemod
class vap_mule(unittype.VehicleType):
    id = "vap_mule"
    name = "VAP US Mule"
    detection_range = 0
    threat_range = 0
    air_weapon_dist = 0


@vehiclemod
class vap_mutt(unittype.VehicleType):
    id = "vap_mutt"
    name = "VAP US MUTT"
    detection_range = 0
    threat_range = 0
    air_weapon_dist = 0


@vehiclemod
class vap_m35_truck(unittype.VehicleType):
    id = "vap_m35_truck"
    name = "VAP US M35 Truck"
    detection_range = 0
    threat_range = 0
    air_weapon_dist = 0


@vehiclemod
class vap_vc_zis(unittype.VehicleType):
    id = "vap_vc_zis"
    name = "VAP VC Zis 150"
    detection_range = 0
    threat_range = 0
    air_weapon_dist = 0


@vehiclemod
class vap_civ_zis_150(unittype.VehicleType):
    id = "vap_civ_zis_150"
    name = "VAP Civilian Zis 150"
    detection_range = 0
    threat_range = 0
    air_weapon_dist = 0


@vehiclemod
class vap_vc_bicycle(unittype.VehicleType):
    id = "vap_vc_bicycle"
    name = "VAP VC Bicycle"
    detection_range = 0
    threat_range = 0
    air_weapon_dist = 0


@vehiclemod
class vap_vc_bicycle_ammo(unittype.VehicleType):
    id = "vap_vc_bicycle_ammo"
    name = "VAP VC Bicycle Ammo"
    detection_range = 0
    threat_range = 0
    air_weapon_dist = 0


@vehiclemod
class _vap_loudspeakersVietnam(unittype.VehicleType):
    id = "_vap_loudspeakersVietnam"
    name = "VAP Loudspeakers Radio Vietnam"
    detection_range = 0
    threat_range = 0
    air_weapon_dist = 0


@vehiclemod
class vap_vc_zil(unittype.VehicleType):
    id = "vap_vc_zil"
    name = "VAP VC Zil 130"
    detection_range = 750
    threat_range = 500
    air_weapon_dist = 500


@vehiclemod
class vap_vc_bicycle_ak(unittype.VehicleType):
    id = "vap_vc_bicycle_ak"
    name = "VAP VC Bicycle AK"
    detection_range = 1500
    threat_range = 1500
    air_weapon_dist = 1500


@planemod
class vwv_b_57g(PlaneType):
    id = "vwv_b-57g"
    height = 4.7
    width = 19.2
    length = 21.29
    fuel_max = 5500
    max_speed = 864

    livery_name = "VWV_B-57G"  # from type

    class Pylon1:
        Mk_82___500lb_GP_Bomb_LD = (1, Weapons.Mk_82___500lb_GP_Bomb_LD)
        GBU_12___500lb_Laser_Guided_Bomb = (1, Weapons.GBU_12___500lb_Laser_Guided_Bomb)
        M36___100lb_Incendiary_Bomb_LD = (1, WeaponsVWV.M36___100lb_Incendiary_Bomb_LD)
        _2_x_M36___100lb_Incendiary_Bomb_LD = (
            1,
            WeaponsVWV._2_x_M36___100lb_Incendiary_Bomb_LD,
        )

    # ERRR <CLEAN>

    class Pylon2:
        Mk_82___500lb_GP_Bomb_LD = (2, Weapons.Mk_82___500lb_GP_Bomb_LD)
        GBU_12___500lb_Laser_Guided_Bomb = (2, Weapons.GBU_12___500lb_Laser_Guided_Bomb)
        M36___100lb_Incendiary_Bomb_LD = (2, WeaponsVWV.M36___100lb_Incendiary_Bomb_LD)
        _2_x_M36___100lb_Incendiary_Bomb_LD = (
            2,
            WeaponsVWV._2_x_M36___100lb_Incendiary_Bomb_LD,
        )

    # ERRR <CLEAN>

    class Pylon3:
        Mk_82___500lb_GP_Bomb_LD = (3, Weapons.Mk_82___500lb_GP_Bomb_LD)
        GBU_12___500lb_Laser_Guided_Bomb = (3, Weapons.GBU_12___500lb_Laser_Guided_Bomb)
        M36___100lb_Incendiary_Bomb_LD = (3, WeaponsVWV.M36___100lb_Incendiary_Bomb_LD)
        _2_x_M36___100lb_Incendiary_Bomb_LD = (
            3,
            WeaponsVWV._2_x_M36___100lb_Incendiary_Bomb_LD,
        )

    # ERRR <CLEAN>

    class Pylon4:
        Mk_82___500lb_GP_Bomb_LD = (4, Weapons.Mk_82___500lb_GP_Bomb_LD)
        GBU_12___500lb_Laser_Guided_Bomb = (4, Weapons.GBU_12___500lb_Laser_Guided_Bomb)
        M36___100lb_Incendiary_Bomb_LD = (4, WeaponsVWV.M36___100lb_Incendiary_Bomb_LD)
        _2_x_M36___100lb_Incendiary_Bomb_LD = (
            4,
            WeaponsVWV._2_x_M36___100lb_Incendiary_Bomb_LD,
        )

    # ERRR <CLEAN>

    class Pylon5:
        _6_x_Mk_82___500lb_GP_Bomb_LD = (5, WeaponsVWV._6_x_Mk_82___500lb_GP_Bomb_LD)
        _6_x_GBU_12___500lb_Laser_Guided_Bomb = (
            5,
            WeaponsVWV._6_x_GBU_12___500lb_Laser_Guided_Bomb,
        )
        _6_x_M36___100lb_Incendiary_Bomb_LD = (
            5,
            WeaponsVWV._6_x_M36___100lb_Incendiary_Bomb_LD,
        )

    # ERRR <CLEAN>

    pylons: Set[int] = {1, 2, 3, 4, 5}

    tasks = [task.GroundAttack, task.CAS, task.RunwayAttack, task.Reconnaissance]
    task_default = task.GroundAttack


@shipmod
class AD_30_Solon_Turman(unittype.ShipType):
    id = "AD-30 Solon Turman"
    name = "[VWV] AD-30 Solon Turman"
    helicopter_num = 2
    parking = 1
    detection_range = 15000
    threat_range = 13000
    air_weapon_dist = 13000


@shipmod
class SAMPAN_CANOPY(unittype.ShipType):
    id = "SAMPAN_CANOPY"
    name = "[VWV] Sampan, Canopy"
    detection_range = 0
    threat_range = 0
    air_weapon_dist = 0


@shipmod
class SAMPAN_COVERED(unittype.ShipType):
    id = "SAMPAN_COVERED"
    name = "[VWV] Sampan, Covered"
    detection_range = 0
    threat_range = 0
    air_weapon_dist = 0


@shipmod
class USNS_Card(unittype.ShipType):
    id = "USNS Card"
    name = "[VWV] T-AKV-40 USNS Card"
    plane_num = 3
    helicopter_num = 3
    parking = 3
    detection_range = 45000
    threat_range = 18650
    air_weapon_dist = 18650


@shipmod
class USS_Bradley_1969(unittype.ShipType):
    id = "USS Bradley 1969"
    name = "[VWV] DE-1041 USS Bradley 1969"
    plane_num = 0
    helicopter_num = 1
    parking = 1
    detection_range = 296000
    threat_range = 16642
    air_weapon_dist = 16642


@shipmod
class USS_Brooke_1969(unittype.ShipType):
    id = "USS Brooke 1969"
    name = "[VWV] DEG-1 USS Brooke 1969"
    plane_num = 0
    helicopter_num = 1
    parking = 1
    detection_range = 296000
    threat_range = 29630
    air_weapon_dist = 29630


@shipmod
class USS_Epperson(unittype.ShipType):
    id = "USS Epperson"
    name = "[VWV] DD-719 USS Epperson"
    plane_num = 0
    helicopter_num = 1
    parking = 1
    detection_range = 45000
    threat_range = 16642
    air_weapon_dist = 16642


@shipmod
class USS_Everett_F_Larson(unittype.ShipType):
    id = "USS Everett F Larson"
    name = "[VWV] DD-830 USS Everett F. Larson"
    plane_num = 0
    helicopter_num = 1
    parking = 1
    detection_range = 45000
    threat_range = 16642
    air_weapon_dist = 16642


@shipmod
class USS_Maddox_T(unittype.ShipType):
    id = "USS Maddox T"
    name = "[VWV] DD-731 USS Maddox Tonkin Incident"
    detection_range = 45000
    threat_range = 16642
    air_weapon_dist = 16642


@shipmod
class USS_Radford(unittype.ShipType):
    id = "USS Radford"
    name = "[VWV] DD-446 USS Radford"
    plane_num = 0
    helicopter_num = 1
    parking = 1
    detection_range = 45000
    threat_range = 16642
    air_weapon_dist = 16642


@shipmod
class USS_Sacramento_1968(unittype.ShipType):
    id = "USS Sacramento 1968"
    name = "[VWV] AOE-1 USS Sacramento"
    plane_num = 0
    helicopter_num = 1
    parking = 1
    detection_range = 130000
    threat_range = 14630
    air_weapon_dist = 14630


@shipmod
class USS_Sample_1969(unittype.ShipType):
    id = "USS Sample 1969"
    name = "[VWV] DE-1048 USS Sample 1969"
    plane_num = 0
    helicopter_num = 1
    parking = 1
    detection_range = 296000
    threat_range = 16642
    air_weapon_dist = 16642


@shipmod
class sampan_covered_ak47(unittype.ShipType):
    id = "sampan_covered_ak47"
    name = "[VWV] Sampan, Covered, AK47"
    detection_range = 0
    threat_range = 0
    air_weapon_dist = 0


@shipmod
class sampan_open(unittype.ShipType):
    id = "sampan_open"
    name = "[VWV] Sampan"
    detection_range = 0
    threat_range = 0
    air_weapon_dist = 0


@shipmod
class sampan_open_box(unittype.ShipType):
    id = "sampan_open_box"
    name = "[VWV] Sampan, Open, Ammo Box"
    detection_range = 0
    threat_range = 0
    air_weapon_dist = 0


@vehiclemod
class VWV_DSHK_HMG(unittype.VehicleType):
    id = "VWV_DSHK_HMG"
    name = "[VWV] DShK HMG"
    detection_range = 5000
    threat_range = 1800
    air_weapon_dist = 1800
    eplrs = True
