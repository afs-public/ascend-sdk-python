"""Tests for Orders.report_rejected_order and OptionOrders.report_rejected_option_order,
added in ATR-10343.

These RPCs report an order that was rejected before Apex assigned an order ID, so
Apex can file a CAT report for the correspondent. They create no order. Each test
uses a fresh client_order_id, and the three timestamps satisfy the documented rule
client_received_time < client_sent_time < cancel_confirmed_time, all within the
last 7 days.

Draft: written against the generated SDK; not yet run against UAT. They only run
when RUN_REPORT_REJECTED_ORDER_TESTS is set, until the trading team confirms that
filing these reports from the SDK test account in UAT is acceptable.
"""

import os
import uuid
from datetime import date, datetime, timedelta, timezone

import pytest

from ascend_sdk.models import components

pytestmark = pytest.mark.skipif(
    not os.getenv("RUN_REPORT_REJECTED_ORDER_TESTS"),
    reason="set RUN_REPORT_REJECTED_ORDER_TESTS to file rejected-order reports in UAT",
)


def _report_times():
    now = datetime.now(timezone.utc)
    return now - timedelta(minutes=3), now - timedelta(minutes=2), now - timedelta(minutes=1)


def _order_date():
    today = date.today()
    return components.DateCreate(
        year=str(today.year), month=str(today.month), day=str(today.day)
    )


def test_orders_report_rejected_order(create_sdk, enrolled_account_id):
    s = create_sdk
    received, sent, confirmed = _report_times()

    request = components.ReportRejectedOrderRequestCreate(
        parent=f"accounts/{enrolled_account_id}",
        order=components.OrderCreate(
            asset_type=components.AssetType.EQUITY,
            client_order_id=str(uuid.uuid4()),
            identifier="SBUX",
            identifier_type=components.IdentifierType.SYMBOL,
            side=components.Side.BUY,
            order_type=components.OrderType.MARKET,
            quantity=components.DecimalCreate(value="1"),
            time_in_force=components.TimeInForce.DAY,
            order_date=_order_date(),
            client_received_time=received,
            client_sent_time=sent,
        ),
        cancel_confirmed_time=confirmed,
        reject_initiator=components.RejectInitiator.FIRM,
        reject_reason="SDK test: rejected before reaching Apex",
    )

    res = s.orders.report_rejected_order(
        account_id=enrolled_account_id, report_rejected_order_request_create=request
    )

    assert res.http_meta is not None
    assert res.http_meta.response is not None
    assert res.http_meta.response.status_code == 200


def test_option_orders_report_rejected_option_order(create_sdk, enrolled_account_id):
    s = create_sdk
    received, sent, confirmed = _report_times()

    request = components.ReportRejectedOptionOrderRequestCreate(
        parent=f"accounts/{enrolled_account_id}",
        option_order=components.OptionOrderCreate(
            broker_capacity=components.OptionOrderCreateBrokerCapacity.AGENCY,
            client_order_id=str(uuid.uuid4()),
            currency_code="USD",
            legs=[
                components.OptionOrderLegCreate(
                    asset_type=components.OptionOrderLegCreateAssetType.OPTION,
                    identifier="SBUX250221C00084000",
                    identifier_type=components.OptionOrderLegCreateIdentifierType.OSI,
                    ratio_quantity=1,
                    side=components.OptionOrderLegCreateSide.BUY,
                    side_modifier=components.SideModifier.OPEN,
                ),
            ],
            limit_price=components.DecimalCreate(value="5.00"),
            order_date=_order_date(),
            order_type=components.OptionOrderCreateOrderType.LIMIT,
            price_direction=components.PriceDirection.DEBIT,
            quantity=components.DecimalCreate(value="1"),
            time_in_force=components.OptionOrderCreateTimeInForce.DAY,
            client_received_time=received,
            client_sent_time=sent,
        ),
        cancel_confirmed_time=confirmed,
        reject_initiator=components.ReportRejectedOptionOrderRequestCreateRejectInitiator.FIRM,
        reject_reason="SDK test: rejected before reaching Apex",
    )

    res = s.option_orders.report_rejected_option_order(
        account_id=enrolled_account_id,
        report_rejected_option_order_request_create=request,
    )

    assert res.http_meta is not None
    assert res.http_meta.response is not None
    assert res.http_meta.response.status_code == 200
