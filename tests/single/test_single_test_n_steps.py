import allure
import pytest
from conftest import _should_fail


LONG_FAILURE_MESSAGE = (
    "Failure due to reason ODD. The verification step could not be completed because the system under test "
    "returned a state that does not match the expected contract. Expected the order service to respond with "
    "HTTP 200 and a JSON body containing fields 'orderId', 'status', 'items', 'totals' and 'audit', where "
    "'status' equals 'CONFIRMED' and 'totals.grandTotal' equals the sum of all line items including taxes, "
    "discounts and shipping fees. Instead, the service responded with HTTP 200 but the body contained "
    "'status': 'PENDING_REVIEW', 'totals.grandTotal': 1047.93 while the computed expected value is 1074.39, "
    "and the 'audit' block was missing entirely. Additional diagnostics: request id 7f3c2a91-5e4b-4d0a-9c1e-"
    "2b8f6d4a0e17, correlation id ord-2026-11-25-000451, upstream pricing service latency 4312 ms (threshold "
    "is 2000 ms), inventory service returned a stale reservation for SKU-000123 (reserved quantity 3, requested "
    "quantity 5), and the payment gateway sandbox reported a soft decline with code 05 'Do not honor'. The "
    "retry policy was exhausted after 3 attempts with exponential backoff of 250 ms, 500 ms and 1000 ms. "
    "Possible causes include a misconfigured feature flag 'checkout.v2.pricing', a race condition between the "
    "reservation and confirmation handlers, or outdated test data in the shared staging environment. Please "
    "inspect the attached logs, compare the request payload with the previous green run, and verify that the "
    "pricing rules snapshot used by this environment is the one published for the current release candidate."
)


@allure.feature("test results processing")
@allure.story("single api test")
@allure.title("Assert a tuple 001 and it will fail")
def test_unit_always_passing_001():
    with allure.step("Start stuff"):
        allure.global_attach("This is a global attachment", "text/plain")
        allure.global_error("This is a global error message")
        assert not _should_fail(), LONG_FAILURE_MESSAGE
    with allure.step("Click stuff"):
        assert not _should_fail(), LONG_FAILURE_MESSAGE
    with allure.step("Click stuff harder"):
        assert not _should_fail(), LONG_FAILURE_MESSAGE
    with allure.step("Czech stuff"):
        assert not _should_fail(), LONG_FAILURE_MESSAGE
    with allure.step("Check stuff"):
        assert not _should_fail(), LONG_FAILURE_MESSAGE
