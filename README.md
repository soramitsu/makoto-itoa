# Decimal integer formatting

This Makoto source package writes the decimal ASCII representation produced by
Rust `itoa` 1.0.18. Call `itoa::format_u64` or `itoa::format_i64` with a mutable
byte buffer, starting offset and value. Widen smaller integers to the matching
64-bit type. For 128-bit inputs use `format_u128` or `format_i128` with the
high limb followed by the unsigned low limb. A signed high limb supplies the
sign and the upper bits of the two's-complement value.

The return value is the exclusive end offset. Only bytes in the output field
change. An invalid offset or insufficient room returns `None` and preserves the
buffer. The representation omits a terminator. Reserve 20 bytes for either
64-bit type, 39 for unsigned 128-bit values or 40 for signed 128-bit values.

The [specification](src/itoa.spec.mkt) describes the exact decimal digits,
sign and write boundaries. The implementation uses a fixed 40-byte scratch
buffer. To exercise the checked source package, run these commands from the
package directory.

```sh
kamotsu test --native
python3 conformance/compare.py --kamotsu "$(command -v kamotsu)"
```

The second command uses an offline, pinned Rust reference. It compares the
interpreter and checked native consumer across 364 records, including decimal
digit transitions, limb carries and both signed extrema. Native ABI integration
and release certification remain open.

## Use with Kamotsu

This [Makoto](https://github.com/soramitsu/makoto) source library uses the package name `itoa`. With a matching Kamotsu toolchain on your path, run these commands from a directory for sibling checkouts.

```sh
git clone https://github.com/soramitsu/makoto-itoa.git itoa
kamotsu --package itoa check
kamotsu --package itoa test
```

A sibling application can import the package from its `Kamotsu.toml`.

```toml
[dependencies]
itoa = { path = "../itoa" }
```

## License

[Apache License 2.0](LICENSE).
