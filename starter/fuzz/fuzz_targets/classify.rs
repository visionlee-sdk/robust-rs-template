#![no_main]

use libfuzzer_sys::fuzz_target;
use starter::classify;

fuzz_target!(|data: &[u8]| {
    if data.len() >= 4 {
        let n = i32::from_le_bytes([data[0], data[1], data[2], data[3]]);
        let out = classify(n);

        assert!(matches!(out, "negative" | "zero" | "positive"));

        if n < 0 {
            assert_eq!(out, "negative");
        } else if n == 0 {
            assert_eq!(out, "zero");
        } else {
            assert_eq!(out, "positive");
        }
    }
});
