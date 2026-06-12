use starter::classify;
use sealed_test::prelude::*;

#[sealed_test]
fn sealed_test_can_set_env_vars() {
    unsafe {
        std::env::set_var("APP_MODE", "test");
    }

    assert_eq!(std::env::var("APP_MODE").unwrap(), "test");
    assert_eq!(classify(5), "positive");
}
