#![allow(dead_code)]
use facehasm::armor::props::BRWWIICA;
use facehasm::facehard80::{ FaceHard80};
use facehasm::projectile::props::br::BPR_9;
use facehasm::types::{Armor, Projectile};

fn main() {
    println!("--- FaceHasm CLI Runner ---");
    let mut facehard = FaceHard80::default();
    let x = (&mut facehard).run_preset(
        Armor::new(BRWWIICA, 26.5, 1.),
        Projectile::new(BPR_9, 15., 1910., Some(1680.)),
        2.,
        2263.,
    );
    println!("{}", x)
}
