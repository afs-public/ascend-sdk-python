"""Tests for the IndicationOfInterests operations added in ATR-10343.

The tests run in file order: create, get, list, update, then delete.

Draft: written against the generated SDK; not yet run against UAT. The
company_id sent for a PROSPECTIVE_OFFERING interest is the offering's
pre_ipo_company_id; confirm that with the alts team.
"""

import pytest

from ascend_sdk.models import components
from tests.conftest import ALTS_ACCOUNT_ID


@pytest.fixture(scope="module")
def prospective_offering_company_id(create_sdk):
    res = create_sdk.alternative_prospective_offerings.list_alternative_prospective_offerings(
        page_size=1
    )
    offerings = (
        res.list_alternative_prospective_offerings_response.alternative_prospective_offerings
        or []
    )
    if not offerings:
        pytest.skip("no alternative prospective offerings in UAT")
    return offerings[0].pre_ipo_company_id


@pytest.fixture(scope="module")
def create_indication_of_interest_id(create_sdk, prospective_offering_company_id):
    request = components.IndicationOfInterestCreate(
        amount=components.DecimalCreate(value="1000.00"),
        company_id=prospective_offering_company_id,
        offering_type=components.OfferingType.PROSPECTIVE_OFFERING,
    )

    res = create_sdk.indication_of_interests.create_indication_of_interest(
        account_id=ALTS_ACCOUNT_ID, indication_of_interest_create=request
    )
    if res.http_meta.response.status_code == 200:
        return res.indication_of_interest.indication_of_interest_id
    return None


def test_indication_of_interests_create_indication_of_interest(
    create_indication_of_interest_id,
):
    assert create_indication_of_interest_id is not None


def test_indication_of_interests_get_indication_of_interest(
    create_sdk, create_indication_of_interest_id
):
    s = create_sdk

    res = s.indication_of_interests.get_indication_of_interest(
        account_id=ALTS_ACCOUNT_ID,
        indication_of_interest_id=create_indication_of_interest_id,
    )

    assert res.http_meta is not None
    assert res.http_meta.response is not None
    assert res.http_meta.response.status_code == 200
    assert (
        res.indication_of_interest.indication_of_interest_id
        == create_indication_of_interest_id
    )


def test_indication_of_interests_list_indication_of_interests(
    create_sdk, create_indication_of_interest_id
):
    s = create_sdk

    res = s.indication_of_interests.list_indication_of_interests(
        account_id=ALTS_ACCOUNT_ID, page_size=100
    )

    assert res.http_meta is not None
    assert res.http_meta.response is not None
    assert res.http_meta.response.status_code == 200
    ids = [
        i.indication_of_interest_id
        for i in res.list_indication_of_interests_response.indication_of_interests or []
    ]
    assert create_indication_of_interest_id in ids


def test_indication_of_interests_update_indication_of_interest(
    create_sdk, create_indication_of_interest_id
):
    s = create_sdk

    res = s.indication_of_interests.update_indication_of_interest(
        account_id=ALTS_ACCOUNT_ID,
        indication_of_interest_id=create_indication_of_interest_id,
        indication_of_interest_update=components.IndicationOfInterestUpdate(
            amount=components.DecimalUpdate(value="2000.00"),
        ),
        update_mask="amount",
    )

    assert res.http_meta is not None
    assert res.http_meta.response is not None
    assert res.http_meta.response.status_code == 200


def test_indication_of_interests_delete_indication_of_interest(
    create_sdk, create_indication_of_interest_id
):
    s = create_sdk

    res = s.indication_of_interests.delete_indication_of_interest(
        account_id=ALTS_ACCOUNT_ID,
        indication_of_interest_id=create_indication_of_interest_id,
    )

    assert res.http_meta is not None
    assert res.http_meta.response is not None
    assert res.http_meta.response.status_code == 200
