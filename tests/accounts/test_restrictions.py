"""Tests for AccountManagement.list_restrictions, added in ATR-10343.

Draft: written against the generated SDK; not yet run against UAT.
"""

from ascend_sdk.models import operations


def test_account_management_list_restrictions(create_sdk, enrolled_account_id):
    s = create_sdk

    res = s.account_management.list_restrictions(
        request=operations.AccountsListRestrictionsRequest(
            account_id=enrolled_account_id,
            page_size=50,
        )
    )

    assert res.http_meta is not None
    assert res.http_meta.response is not None
    assert res.http_meta.response.status_code == 200
    assert res.list_restrictions_response is not None
