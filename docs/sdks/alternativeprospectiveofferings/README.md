# AlternativeProspectiveOfferings
(*alternative_prospective_offerings*)

## Overview

### Available Operations

* [list_alternative_prospective_offerings](#list_alternative_prospective_offerings) - List Prospective Offerings
* [get_alternative_prospective_offering](#get_alternative_prospective_offering) - Get Prospective Offering

## list_alternative_prospective_offerings

Lists Prospective Offerings.

### Example Usage

<!-- UsageSnippet language="python" operationID="AlternativeProspectiveOfferings_ListAlternativeProspectiveOfferings" method="get" path="/trading/v1/alternativeProspectiveOfferings" -->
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

    res = sdk.alternative_prospective_offerings.list_alternative_prospective_offerings(page_size=50, page_token="eyJzaXplIjoxMCwib2Zmc2V0IjoxMDAsInBhcmVudElkIjoicGFyZW50SWQifQ==")

    assert res.list_alternative_prospective_offerings_response is not None

    # Handle response
    print(res.list_alternative_prospective_offerings_response)

```

### Parameters

| Parameter                                                                                                                                                                                                                                                                                | Type                                                                                                                                                                                                                                                                                     | Required                                                                                                                                                                                                                                                                                 | Description                                                                                                                                                                                                                                                                              | Example                                                                                                                                                                                                                                                                                  |
| ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `page_size`                                                                                                                                                                                                                                                                              | *Optional[int]*                                                                                                                                                                                                                                                                          | :heavy_minus_sign:                                                                                                                                                                                                                                                                       | The maximum number of Prospective Offerings to return. The service may return fewer than this value. If unspecified, at most 100 Prospective Offerings will be returned. The maximum value is 100; values above 100 will be coerced to 100.                                              | 50                                                                                                                                                                                                                                                                                       |
| `page_token`                                                                                                                                                                                                                                                                             | *Optional[str]*                                                                                                                                                                                                                                                                          | :heavy_minus_sign:                                                                                                                                                                                                                                                                       | A page token, received from a previous `ListAlternativeProspectiveOfferingsRequest` call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `ListAlternativeProspectiveOfferingsRequest` must match the call that provided the page token. | eyJzaXplIjoxMCwib2Zmc2V0IjoxMDAsInBhcmVudElkIjoicGFyZW50SWQifQ==                                                                                                                                                                                                                         |
| `retries`                                                                                                                                                                                                                                                                                | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)                                                                                                                                                                                                                         | :heavy_minus_sign:                                                                                                                                                                                                                                                                       | Configuration to override the default retry behavior of the client.                                                                                                                                                                                                                      |                                                                                                                                                                                                                                                                                          |

### Response

**[operations.AlternativeProspectiveOfferingsListAlternativeProspectiveOfferingsResponse](../../models/operations/alternativeprospectiveofferingslistalternativeprospectiveofferingsresponse.md)**

### Errors

| Error Type       | Status Code      | Content Type     |
| ---------------- | ---------------- | ---------------- |
| errors.Status    | 400, 401, 403    | application/json |
| errors.Status    | 500              | application/json |
| errors.SDKError  | 4XX, 5XX         | \*/\*            |

## get_alternative_prospective_offering

Gets a Prospective Offering.

### Example Usage

<!-- UsageSnippet language="python" operationID="AlternativeProspectiveOfferings_GetAlternativeProspectiveOffering" method="get" path="/trading/v1/alternativeProspectiveOfferings/{alternativeProspectiveOffering_id}" -->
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

    res = sdk.alternative_prospective_offerings.get_alternative_prospective_offering(alternative_prospective_offering_id="3fa85f64-5717-4562-b3fc-2c963f66afa6")

    assert res.alternative_prospective_offering is not None

    # Handle response
    print(res.alternative_prospective_offering)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         | Example                                                             |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `alternative_prospective_offering_id`                               | *str*                                                               | :heavy_check_mark:                                                  | The alternativeProspectiveOffering id.                              | 3fa85f64-5717-4562-b3fc-2c963f66afa6                                |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |                                                                     |

### Response

**[operations.AlternativeProspectiveOfferingsGetAlternativeProspectiveOfferingResponse](../../models/operations/alternativeprospectiveofferingsgetalternativeprospectiveofferingresponse.md)**

### Errors

| Error Type         | Status Code        | Content Type       |
| ------------------ | ------------------ | ------------------ |
| errors.Status      | 400, 401, 403, 404 | application/json   |
| errors.Status      | 500                | application/json   |
| errors.SDKError    | 4XX, 5XX           | \*/\*              |