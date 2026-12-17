"""Tests for the PreIPOPrices operations added in ATR-10343.

Draft: written against the generated SDK; not yet run against UAT.
"""

import os

import pytest


@pytest.fixture(scope="module")
def pre_ipo_company_id(create_sdk):
    company_id = os.getenv("PRE_IPO_COMPANY_ID")
    if company_id:
        return company_id

    res = create_sdk.pre_ipo_companies.list_pre_ipo_companies(page_size=1)
    companies = res.list_pre_ipo_companies_response.pre_ipo_companies or []
    if not companies:
        pytest.skip("no pre-IPO companies in UAT; set PRE_IPO_COMPANY_ID")
    return companies[0].pre_ipo_company_id


@pytest.fixture(scope="module")
def pre_ipo_company_price_id(create_sdk, pre_ipo_company_id):
    res = create_sdk.pre_ipo_prices.list_pre_ipo_company_prices(
        pre_ipo_company_id=pre_ipo_company_id, page_size=1
    )
    prices = res.list_pre_ipo_company_prices_response.pre_ipo_company_prices or []
    if not prices:
        pytest.skip(f"pre-IPO company {pre_ipo_company_id} has no prices in UAT")
    return prices[0].price_id


def test_pre_ipo_prices_list_pre_ipo_company_prices(create_sdk, pre_ipo_company_id):
    s = create_sdk

    res = s.pre_ipo_prices.list_pre_ipo_company_prices(
        pre_ipo_company_id=pre_ipo_company_id, page_size=25
    )

    assert res.http_meta is not None
    assert res.http_meta.response is not None
    assert res.http_meta.response.status_code == 200
    assert res.list_pre_ipo_company_prices_response is not None


def test_pre_ipo_prices_get_pre_ipo_company_price(
    create_sdk, pre_ipo_company_id, pre_ipo_company_price_id
):
    s = create_sdk

    res = s.pre_ipo_prices.get_pre_ipo_company_price(
        pre_ipo_company_id=pre_ipo_company_id, price_id=pre_ipo_company_price_id
    )

    assert res.http_meta is not None
    assert res.http_meta.response is not None
    assert res.http_meta.response.status_code == 200
    assert res.pre_ipo_company_price.price_id == pre_ipo_company_price_id
