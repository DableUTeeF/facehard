pub mod ah;
pub mod br;
pub mod default;
pub mod fr;
pub mod ger;
pub mod it;
pub mod jp;
pub mod ru;
pub mod us;

pub(crate) const ALL_PROJS: [crate::types::ProjectileProps; 103] = [
    ah::APR_1, ah::APR_2, ah::APR_3, ah::APR_4, ah::APR_5, ah::APR_6, ah::APR_7, ah::APR_8,
    br::BPR_1, br::BPR_2, br::BPR_3, br::BPR_4, br::BPR_5, br::BPR_6, br::BPR_7, br::BPR_8, br::BPR_9, br::BPR_10, br::BPR_11, br::BPR_12, br::BPR_13, br::BPR_14, br::BPR_15, br::BPR_16, br::BPR_17,
    fr::FPR_1, fr::FPR_2, fr::FPR_3, fr::FPR_4, fr::FPR_5, fr::FPR_6, fr::FPR_7, fr::FPR_8, fr::FPR_9,
    ger::GPR_1, ger::GPR_2, ger::GPR_3, ger::GPR_4, ger::GPR_5, ger::GPR_6, ger::GPR_7, ger::GPR_8, ger::GPR_9, ger::GPR_10, ger::GPR_11, ger::GPR_12, ger::GPR_13, ger::GPR_14, ger::GPR_15, ger::GPR_16, ger::GPR_17, ger::GPR_18,
    it::IPR_1, it::IPR_2, it::IPR_3, it::IPR_4, it::IPR_5, it::IPR_6, it::IPR_7, it::IPR_8, it::IPR_9, it::IPR_10, it::IPR_11, it::IPR_12,
    jp::JPR_1, jp::JPR_2, jp::JPR_3, jp::JPR_4, jp::JPR_5, jp::JPR_6, jp::JPR_7, jp::JPR_8, jp::JPR_9, jp::JPR_10, jp::JPR_11, jp::JPR_12,
    ru::RPR_1, ru::RPR_2, ru::RPR_3, ru::RPR_4, ru::RPR_5, ru::RPR_6, ru::RPR_7,
    us::UPR_1, us::UPR_2, us::UPR_3, us::UPR_4, us::UPR_5, us::UPR_6, us::UPR_7, us::UPR_8, us::UPR_9, us::UPR_10, us::UPR_11, us::UPR_12, us::UPR_13, us::UPR_14, us::UPR_15, us::UPR_16, us::UPR_17, us::UPR_18, us::UPR_19, us::UPR_20,];

pub fn get_proj_props(description: &str) -> crate::types::ProjectileProps{
    for prop in ALL_PROJS.clone(){
        if prop.description == description{
            return prop
        }
    }
    default::DEFAULT_6
}
