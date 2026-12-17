"""Tests for the holdings-group operations added in ATR-10343.

Covers HoldingsGroupManagement, HoldingsGroupTransfers and the holdings-group
TestSimulation methods. The tests run in file order against one holdings group:
create, get, list, list restrictions, enroll, list available enrollments,
enrollments and entitlements, create and end a restriction, deactivate a
non-registration enrollment, deposits, withdrawals, locate the recon report, then
close.

A holdings group needs a parent FCA account that is on the correspondent's
HoldingsGroupParentAccounts allow-list, and a foreign legal entity as its primary
owner. The SDK test correspondent is not known to have either, so these tests skip
unless HOLDINGS_GROUP_PARENT_ACCOUNT_ID and HOLDINGS_GROUP_LEGAL_ENTITY_ID are set.

Draft: written against the generated SDK; not yet run against UAT.
"""

import os
import uuid
from datetime import date, timedelta

import pytest

from ascend_sdk.models import components
from ascend_sdk.models import errors
from ascend_sdk.models import operations

# The tax region the accounts team's holdings-group happy-path test enrolls with.
TAX_REGION = "GB"

# gRPC status codes the server returns when a transfer is not in a state the
# simulation or cancel call accepts.
FAILED_PRECONDITION = 9


def _skip_unless_precondition_ok(op):
    try:
        return op()
    except errors.Status as status:
        if status.data.code == FAILED_PRECONDITION:
            pytest.skip(f"transfer not in an eligible state: {status.data.message}")
        raise


@pytest.fixture(scope="module")
def holdings_group_id(create_sdk):
    parent_account_id = os.getenv("HOLDINGS_GROUP_PARENT_ACCOUNT_ID")
    legal_entity_id = os.getenv("HOLDINGS_GROUP_LEGAL_ENTITY_ID")
    if not parent_account_id or not legal_entity_id:
        pytest.skip(
            "set HOLDINGS_GROUP_PARENT_ACCOUNT_ID and HOLDINGS_GROUP_LEGAL_ENTITY_ID "
            "to run the holdings-group tests"
        )

    res = create_sdk.holdings_group_management.create_holdings_group(
        request=components.CreateHoldingsGroupRequestCreate(
            holdings_group=components.HoldingsGroupCreate(
                account_group_id=os.getenv("ACCOUNT_GROUP_ID"),
            ),
            parent_account_id=parent_account_id,
            legal_entity_id=legal_entity_id,
        )
    )
    if res.http_meta.response.status_code == 200:
        return res.holdings_group.holdings_group_id
    return None


def _deposit(s, holdings_group_id, amount="100.00"):
    res = s.holdings_group_transfers.create_holdings_group_deposit(
        holdings_group_id=holdings_group_id,
        holdings_group_deposit_create=components.HoldingsGroupDepositCreate(
            amount=components.DecimalCreate(value=amount),
            client_transfer_id=str(uuid.uuid4()),
        ),
    )
    assert res.http_meta.response.status_code == 200
    return res.holdings_group_deposit.name


def _withdrawal(s, holdings_group_id, amount="10.00"):
    res = s.holdings_group_transfers.create_holdings_group_withdrawal(
        holdings_group_id=holdings_group_id,
        holdings_group_withdrawal_create=components.HoldingsGroupWithdrawalCreate(
            amount=components.DecimalCreate(value=amount),
            client_transfer_id=str(uuid.uuid4()),
        ),
    )
    assert res.http_meta.response.status_code == 200
    return res.holdings_group_withdrawal.name


def _id(name):
    return name.split("/")[-1]


def test_holdings_group_management_create_holdings_group(holdings_group_id):
    assert holdings_group_id is not None


def test_holdings_group_management_get_holdings_group(create_sdk, holdings_group_id):
    s = create_sdk

    res = s.holdings_group_management.get_holdings_group(
        holdings_group_id=holdings_group_id
    )

    assert res.http_meta is not None
    assert res.http_meta.response is not None
    assert res.http_meta.response.status_code == 200
    assert res.holdings_group.holdings_group_id == holdings_group_id


def test_holdings_group_management_list_holdings_groups(create_sdk, holdings_group_id):
    s = create_sdk

    res = s.holdings_group_management.list_holdings_groups(page_size=25)

    assert res.http_meta is not None
    assert res.http_meta.response is not None
    assert res.http_meta.response.status_code == 200
    assert res.list_holdings_groups_response is not None


def test_holdings_group_management_list_restrictions(create_sdk, holdings_group_id):
    s = create_sdk

    res = s.holdings_group_management.list_restrictions(
        request=operations.AccountsListRestrictions1Request(
            holdings_group_id=holdings_group_id,
            page_size=50,
        )
    )

    assert res.http_meta is not None
    assert res.http_meta.response is not None
    assert res.http_meta.response.status_code == 200
    assert res.list_restrictions_response is not None


def test_holdings_group_management_enroll_holdings_group(create_sdk, holdings_group_id):
    s = create_sdk

    res = s.holdings_group_management.enroll_holdings_group(
        holdings_group_id=holdings_group_id,
        enroll_holdings_group_request_create=components.EnrollHoldingsGroupRequestCreate(
            name=f"holdingsGroups/{holdings_group_id}",
            enrollment=components.EnrollmentCreate(
                type=components.EnrollmentCreateType.REGISTRATION_HOLDINGS_GROUP,
                holdings_group_enrollment_metadata=components.HoldingsGroupEnrollmentMetadataCreate(
                    legal_tax_region_code=TAX_REGION,
                    treaty_region_code=TAX_REGION,
                    treaty_benefits_requested=True,
                    w8_certified=True,
                ),
            ),
        ),
    )

    assert res.http_meta is not None
    assert res.http_meta.response is not None
    assert res.http_meta.response.status_code == 200


def test_holdings_group_management_list_available_enrollments(
    create_sdk, holdings_group_id
):
    s = create_sdk

    res = s.holdings_group_management.list_available_enrollments(
        holdings_group_id=holdings_group_id, page_size=50
    )

    assert res.http_meta is not None
    assert res.http_meta.response is not None
    assert res.http_meta.response.status_code == 200
    assert res.list_available_enrollments_response is not None


def test_holdings_group_management_list_enrollments(create_sdk, holdings_group_id):
    s = create_sdk

    res = s.holdings_group_management.list_enrollments(
        holdings_group_id=holdings_group_id, page_size=50
    )

    assert res.http_meta is not None
    assert res.http_meta.response is not None
    assert res.http_meta.response.status_code == 200
    assert res.list_enrollments_response is not None
    # The group was enrolled in REGISTRATION_HOLDINGS_GROUP above.
    types = [e.type for e in res.list_enrollments_response.enrollments or []]
    assert components.EnrollmentType1.REGISTRATION_HOLDINGS_GROUP in types


def test_holdings_group_management_list_entitlements(create_sdk, holdings_group_id):
    s = create_sdk

    res = s.holdings_group_management.list_entitlements(
        holdings_group_id=holdings_group_id, page_size=50
    )

    assert res.http_meta is not None
    assert res.http_meta.response is not None
    assert res.http_meta.response.status_code == 200
    assert res.list_entitlements_response is not None


def test_holdings_group_management_create_end_restriction(
    create_sdk, holdings_group_id
):
    s = create_sdk

    # The same correspondent-administered code the account restriction tests use.
    res = s.holdings_group_management.create_restriction(
        holdings_group_id=holdings_group_id,
        restriction_create=components.RestrictionCreate(
            create_reason="SDK test",
            restriction_code="TRADING_LIQUIDATION_ONLY_BY_CORRESPONDENT",
        ),
    )
    assert res.http_meta is not None
    assert res.http_meta.response is not None
    assert res.http_meta.response.status_code == 200
    restriction_code = res.restriction.restriction_code
    assert restriction_code == "TRADING_LIQUIDATION_ONLY_BY_CORRESPONDENT"

    # A restriction is addressed by its code, as in the account tests. End it
    # straight away so it doesn't block the transfer tests that follow.
    res = s.holdings_group_management.end_restriction(
        holdings_group_id=holdings_group_id,
        restriction_id=restriction_code,
        end_restriction_request_create=components.EndRestrictionRequestCreate(
            reason="SDK test"
        ),
    )
    assert res.http_meta is not None
    assert res.http_meta.response is not None
    assert res.http_meta.response.status_code == 200


def test_holdings_group_management_deactivate_enrollment(
    create_sdk, holdings_group_id
):
    s = create_sdk

    res = s.holdings_group_management.list_enrollments(
        holdings_group_id=holdings_group_id, page_size=50
    )
    assert res.http_meta.response.status_code == 200

    # Never deactivate the registration enrollment: the group needs it for the
    # transfer and close tests that follow.
    candidates = [
        e
        for e in res.list_enrollments_response.enrollments or []
        if e.state == components.EnrollmentState.ACTIVE
        and e.enrollment_id
        # type is an open enum: a member, or a plain string for unknown values.
        and not str(getattr(e.type, "value", e.type)).startswith("REGISTRATION_")
    ]
    if not candidates:
        pytest.skip(
            "the holdings group has no active non-registration enrollment "
            "that is safe to deactivate"
        )

    res = s.holdings_group_management.deactivate_enrollment(
        holdings_group_id=holdings_group_id,
        deactivate_enrollment_request_create=components.DeactivateEnrollmentRequestCreate(
            enrollment_id=candidates[0].enrollment_id,
        ),
    )

    assert res.http_meta is not None
    assert res.http_meta.response is not None
    assert res.http_meta.response.status_code == 200
    assert res.enrollment.enrollment_id == candidates[0].enrollment_id


def test_holdings_group_transfers_create_get_cancel_holdings_group_deposit(
    create_sdk, holdings_group_id
):
    s = create_sdk
    name = _deposit(s, holdings_group_id)

    res = s.holdings_group_transfers.get_holdings_group_deposit(
        holdings_group_id=holdings_group_id, deposit_id=_id(name)
    )
    assert res.http_meta.response.status_code == 200
    assert res.holdings_group_deposit.name == name

    res = _skip_unless_precondition_ok(
        lambda: s.holdings_group_transfers.cancel_holdings_group_deposit(
            holdings_group_id=holdings_group_id,
            deposit_id=_id(name),
            cancel_holdings_group_deposit_request_create=components.CancelHoldingsGroupDepositRequestCreate(
                name=name, reason="SDK test"
            ),
        )
    )
    assert res.http_meta.response.status_code == 200


def test_test_simulation_force_approve_holdings_group_deposit(
    create_sdk, holdings_group_id
):
    s = create_sdk
    name = _deposit(s, holdings_group_id)

    res = _skip_unless_precondition_ok(
        lambda: s.test_simulation.force_approve_holdings_group_deposit(
            holdings_group_id=holdings_group_id,
            deposit_id=_id(name),
            force_approve_holdings_group_deposit_request_create=components.ForceApproveHoldingsGroupDepositRequestCreate(
                name=name
            ),
        )
    )
    assert res.http_meta.response.status_code == 200


def test_test_simulation_force_reject_holdings_group_deposit(
    create_sdk, holdings_group_id
):
    s = create_sdk
    name = _deposit(s, holdings_group_id)

    res = _skip_unless_precondition_ok(
        lambda: s.test_simulation.force_reject_holdings_group_deposit(
            holdings_group_id=holdings_group_id,
            deposit_id=_id(name),
            force_reject_holdings_group_deposit_request_create=components.ForceRejectHoldingsGroupDepositRequestCreate(
                name=name, reason="SDK test"
            ),
        )
    )
    assert res.http_meta.response.status_code == 200


def test_holdings_group_transfers_create_get_cancel_holdings_group_withdrawal(
    create_sdk, holdings_group_id
):
    s = create_sdk
    name = _withdrawal(s, holdings_group_id)

    res = s.holdings_group_transfers.get_holdings_group_withdrawal(
        holdings_group_id=holdings_group_id, withdrawal_id=_id(name)
    )
    assert res.http_meta.response.status_code == 200
    assert res.holdings_group_withdrawal.name == name

    res = _skip_unless_precondition_ok(
        lambda: s.holdings_group_transfers.cancel_holdings_group_withdrawal(
            holdings_group_id=holdings_group_id,
            withdrawal_id=_id(name),
            cancel_holdings_group_withdrawal_request_create=components.CancelHoldingsGroupWithdrawalRequestCreate(
                name=name, reason="SDK test"
            ),
        )
    )
    assert res.http_meta.response.status_code == 200


def test_test_simulation_force_approve_holdings_group_withdrawal(
    create_sdk, holdings_group_id
):
    s = create_sdk
    name = _withdrawal(s, holdings_group_id)

    res = _skip_unless_precondition_ok(
        lambda: s.test_simulation.force_approve_holdings_group_withdrawal(
            holdings_group_id=holdings_group_id,
            withdrawal_id=_id(name),
            force_approve_holdings_group_withdrawal_request_create=components.ForceApproveHoldingsGroupWithdrawalRequestCreate(
                name=name
            ),
        )
    )
    assert res.http_meta.response.status_code == 200


def test_test_simulation_force_reject_holdings_group_withdrawal(
    create_sdk, holdings_group_id
):
    s = create_sdk
    name = _withdrawal(s, holdings_group_id)

    res = _skip_unless_precondition_ok(
        lambda: s.test_simulation.force_reject_holdings_group_withdrawal(
            holdings_group_id=holdings_group_id,
            withdrawal_id=_id(name),
            force_reject_holdings_group_withdrawal_request_create=components.ForceRejectHoldingsGroupWithdrawalRequestCreate(
                name=name, reason="SDK test"
            ),
        )
    )
    assert res.http_meta.response.status_code == 200


def test_holdings_group_transfers_locate_holdings_group_report(
    create_sdk, correspondent_id
):
    s = create_sdk
    process_date = date.today() - timedelta(days=1)

    try:
        res = s.holdings_group_transfers.locate_holdings_group_report(
            request=operations.HoldingsGroupReconReportsLocateHoldingsGroupReportRequest(
                correspondent_id=correspondent_id,
                process_date_year=process_date.year,
                process_date_month=process_date.month,
                process_date_day=process_date.day,
            )
        )
    except errors.Status as status:
        if status.data.code == 5:  # NOT_FOUND
            pytest.skip(f"no holdings-group recon report for {process_date}")
        raise

    assert res.http_meta is not None
    assert res.http_meta.response is not None
    assert res.http_meta.response.status_code == 200
    assert res.locate_holdings_group_report_response.download_uri


def test_holdings_group_management_close_holdings_group(create_sdk, holdings_group_id):
    s = create_sdk

    res = s.holdings_group_management.close_holdings_group(
        holdings_group_id=holdings_group_id,
        close_holdings_group_request_create=components.CloseHoldingsGroupRequestCreate(
            name=f"holdingsGroups/{holdings_group_id}",
        ),
    )

    assert res.http_meta is not None
    assert res.http_meta.response is not None
    assert res.http_meta.response.status_code == 200
