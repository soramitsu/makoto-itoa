//! Capture the decimal ASCII bytes produced by Iroha's locked itoa version.

fn emit(value: impl itoa::Integer) {
    let mut buffer = itoa::Buffer::new();
    for byte in buffer.format(value).bytes() {
        print!("{byte} ");
    }
    println!();
}

fn main() {
    let limbs = [
        0_u64,
        1,
        9,
        10,
        99,
        100,
        u32::MAX as u64,
        1 << 32,
        9_999_999_999_999_999_999,
        10_000_000_000_000_000_000,
        i64::MAX as u64,
        1 << 63,
        u64::MAX,
    ];
    for high in limbs {
        emit(high);
        emit(high as i64);
        for low in limbs {
            let value = (u128::from(high) << 64) | u128::from(low);
            emit(value);
            emit(value as i128);
        }
    }
}
