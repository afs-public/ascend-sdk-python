"""Tests for the AlternativeProspectiveOfferings operations added in ATR-10343.

Draft: written against the generated SDK; not yet run against UAT.
"""

import pytest


@pytest.fixture(scope="module")
def alternative_prospective_offering(create_sdk):
    res = create_sdk.alternative_prospective_offerings.list_alternative_prospective_offerings(
        page_size=1
    )
    offerings = (
        res.list_alternative_prospective_offerings_response.alternative_prospective_offerings
        or []
    )
    if not offerings:
        pytest.skip("no alternative prospective offerings in UAT")
    return offerings[0]


def test_alternative_prospective_offerings_list_alternative_prospective_offerings(
    create_sdk,
):
    s = create_sdk

    res = s.alternative_prospective_offerings.list_alternative_prospective_offerings(
        page_size=25
    )

    assert res.http_meta is not None
    assert res.http_meta.response is not None
    assert res.http_meta.response.status_code == 200
    assert res.list_alternative_prospective_offerings_response is not None


def test_alternative_prospective_offerings_get_alternative_prospective_offering(
    create_sdk, alternative_prospective_offering
):
    s = create_sdk
    offering_id = alternative_prospective_offering.alternative_prospective_offering_id

    res = s.alternative_prospective_offerings.get_alternative_prospective_offering(
        alternative_prospective_offering_id=offering_id
    )

    assert res.http_meta is not None
    assert res.http_meta.response is not None
    assert res.http_meta.response.status_code == 200
    assert (
        res.alternative_prospective_offering.alternative_prospective_offering_id
        == offering_id
    )
