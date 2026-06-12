use std::sync::Once;
use tracing::instrument;

static INIT: Once = Once::new();

pub fn init_tracing() {
    INIT.call_once(|| {
        let _ = tracing_subscriber::fmt()
            .with_env_filter("info")
            .with_test_writer()
            .try_init();
    });
}

// r[impl classify.zero]
// r[impl classify.positive]
// r[impl classify.negative]
#[instrument]
pub fn classify(n: i32) -> &'static str {
    init_tracing();

    match n.cmp(&0) {
        std::cmp::Ordering::Less => "negative",
        std::cmp::Ordering::Equal => "zero",
        std::cmp::Ordering::Greater => "positive",
    }
}

#[cfg(test)]
mod tests {
    use super::*;
    use proptest::prelude::*;
    // r[verify classify.zero]
    #[test]
    fn classifies_zero() {
        assert_eq!(classify(0), "zero");
    }

    // r[verify classify.positive]
    #[test]
    fn classifies_positive() {
        assert_eq!(classify(10), "positive");
    }

    // r[verify classify.negative]
    #[test]
    fn classifies_negative() {
        assert_eq!(classify(-4), "negative");
    }

    proptest! {
        #[test]
        fn prop_classify_is_consistent(n in -10_000i32..10_000i32) {
            let actual = classify(n);
            let expected = if n < 0 {
                "negative"
            } else if n == 0 {
                "zero"
            } else {
                "positive"
            };

            prop_assert_eq!(actual, expected);
        }
    }
}
