# PreIPOPrices
(*pre_ipo_prices*)

## Overview

### Available Operations

* [list_pre_ipo_company_prices](#list_pre_ipo_company_prices) - List Pre IPO Company Prices
* [get_pre_ipo_company_price](#get_pre_ipo_company_price) - Get Pre IPO Company Price

## list_pre_ipo_company_prices

Lists all price records.

 Returns a paginated list of price records with optional filtering.

### Example Usage

<!-- UsageSnippet language="python" operationID="PreIpoCompanyPrices_ListPreIpoCompanyPrices" method="get" path="/trading/v1/preIpoCompanies/{preIpoCompany_id}/prices" -->
```python
from ascend_sdk import SDK
from ascend_sdk.models import components


with SDK(
    security=components.Security(
        api_key="ABCDEFGHIJ0123456789abcdefghij0123456789",
        service_account_creds=components.ServiceAccountCreds(
            private_key="-----BEGIN PRIVATE KEY--{OMITTED FOR BREVITY}",
            name="FinFirm",
            organization="correspondents/00000000-0000-0000-0000-000000000000",
            type="serviceAccount",
        ),
    ),
) as sdk:

    res = sdk.pre_ipo_prices.list_pre_ipo_company_prices(pre_ipo_company_id="770e8400-e29b-41d4-a716-446655440002", page_size=50, page_token="ChQKEjM0NTY3ODkwMTIzNDU2Nzg5MA==", filter_="date >= \"2024-01-01\" && date <= \"2024-12-31\"")

    assert res.list_pre_ipo_company_prices_response is not None

    # Handle response
    print(res.list_pre_ipo_company_prices_response)

```

### Parameters

| Parameter                                                                                                                                                                                                                                                                                                                | Type                                                                                                                                                                                                                                                                                                                     | Required                                                                                                                                                                                                                                                                                                                 | Description                                                                                                                                                                                                                                                                                                              | Example                                                                                                                                                                                                                                                                                                                  |
| ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `pre_ipo_company_id`                                                                                                                                                                                                                                                                                                     | *str*                                                                                                                                                                                                                                                                                                                    | :heavy_check_mark:                                                                                                                                                                                                                                                                                                       | The preIpoCompany id.                                                                                                                                                                                                                                                                                                    | 770e8400-e29b-41d4-a716-446655440002                                                                                                                                                                                                                                                                                     |
| `page_size`                                                                                                                                                                                                                                                                                                              | *Optional[int]*                                                                                                                                                                                                                                                                                                          | :heavy_minus_sign:                                                                                                                                                                                                                                                                                                       | The maximum number of price records to return. The service may return fewer than this value. If unspecified, at most 100 records will be returned. The maximum value is 1000; values above 1000 will be coerced to 1000.                                                                                                 | 50                                                                                                                                                                                                                                                                                                                       |
| `page_token`                                                                                                                                                                                                                                                                                                             | *Optional[str]*                                                                                                                                                                                                                                                                                                          | :heavy_minus_sign:                                                                                                                                                                                                                                                                                                       | A page token, received from a previous `ListPreIpoCompanyPricesRequest` call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `ListPreIpoCompanyPricesRequest` must match the call that provided the page token.                                                         | ChQKEjM0NTY3ODkwMTIzNDU2Nzg5MA==                                                                                                                                                                                                                                                                                         |
| `filter_`                                                                                                                                                                                                                                                                                                                | *Optional[str]*                                                                                                                                                                                                                                                                                                          | :heavy_minus_sign:                                                                                                                                                                                                                                                                                                       | A CEL string to filter results. Supports filtering by:<br/> - date: Minimum date filter (YYYY-MM-DD)<br/> - date: Maximum date filter (YYYY-MM-DD)<br/><br/> Supports CEL operators: &&, <=, =><br/><br/> See the [CEL Search](https://developer.apexclearing.com/apex-fintech-solutions/docs/cel-search) guide for syntax details and examples. | date >= "2024-01-01" && date <= "2024-12-31"                                                                                                                                                                                                                                                                             |
| `retries`                                                                                                                                                                                                                                                                                                                | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)                                                                                                                                                                                                                                                         | :heavy_minus_sign:                                                                                                                                                                                                                                                                                                       | Configuration to override the default retry behavior of the client.                                                                                                                                                                                                                                                      |                                                                                                                                                                                                                                                                                                                          |

### Response

**[operations.PreIpoCompanyPricesListPreIpoCompanyPricesResponse](../../models/operations/preipocompanypriceslistpreipocompanypricesresponse.md)**

### Errors

| Error Type         | Status Code        | Content Type       |
| ------------------ | ------------------ | ------------------ |
| errors.Status      | 400, 401, 403, 404 | application/json   |
| errors.Status      | 500                | application/json   |
| errors.SDKError    | 4XX, 5XX           | \*/\*              |

## get_pre_ipo_company_price

Gets price by resource name.

 Returns a single price record for the specified resource name.

### Example Usage

<!-- UsageSnippet language="python" operationID="PreIpoCompanyPrices_GetPreIpoCompanyPrice" method="get" path="/trading/v1/preIpoCompanies/{preIpoCompany_id}/prices/{price_id}" -->
```python
from ascend_sdk import SDK
from ascend_sdk.models import components


with SDK(
    security=components.Security(
        api_key="ABCDEFGHIJ0123456789abcdefghij0123456789",
        service_account_creds=components.ServiceAccountCreds(
            private_key="-----BEGIN PRIVATE KEY--{OMITTED FOR BREVITY}",
            name="FinFirm",
            organization="correspondents/00000000-0000-0000-0000-000000000000",
            type="serviceAccount",
        ),
    ),
) as sdk:

    res = sdk.pre_ipo_prices.get_pre_ipo_company_price(pre_ipo_company_id="770e8400-e29b-41d4-a716-446655440002", price_id="550e8400-e29b-41d4-a716-446655440000")

    assert res.pre_ipo_company_price is not None

    # Handle response
    print(res.pre_ipo_company_price)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         | Example                                                             |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `pre_ipo_company_id`                                                | *str*                                                               | :heavy_check_mark:                                                  | The preIpoCompany id.                                               | 770e8400-e29b-41d4-a716-446655440002                                |
| `price_id`                                                          | *str*                                                               | :heavy_check_mark:                                                  | The price id.                                                       | 550e8400-e29b-41d4-a716-446655440000                                |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |                                                                     |

### Response

**[operations.PreIpoCompanyPricesGetPreIpoCompanyPriceResponse](../../models/operations/preipocompanypricesgetpreipocompanypriceresponse.md)**

### Errors

| Error Type         | Status Code        | Content Type       |
| ------------------ | ------------------ | ------------------ |
| errors.Status      | 400, 401, 403, 404 | application/json   |
| errors.Status      | 500                | application/json   |
| errors.SDKError    | 4XX, 5XX           | \*/\*              |