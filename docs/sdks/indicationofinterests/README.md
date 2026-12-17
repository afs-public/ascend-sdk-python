# IndicationOfInterests
(*indication_of_interests*)

## Overview

### Available Operations

* [create_indication_of_interest](#create_indication_of_interest) - Create Indication of Interest
* [list_indication_of_interests](#list_indication_of_interests) - List Indication of Interests
* [get_indication_of_interest](#get_indication_of_interest) - Get Indication of Interest
* [update_indication_of_interest](#update_indication_of_interest) - Update Indication of Interest
* [delete_indication_of_interest](#delete_indication_of_interest) - Delete Indication of Interest

## create_indication_of_interest

Creates an Indication of Interest.

### Example Usage

<!-- UsageSnippet language="python" operationID="IndicationOfInterests_CreateIndicationOfInterest" method="post" path="/trading/v1/accounts/{account_id}/indicationOfInterests" -->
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

    res = sdk.indication_of_interests.create_indication_of_interest(account_id="01JR8YQT40WAQT8S95ZQGS1QN0", indication_of_interest_create={
        "amount": {},
        "company_id": "3fa85f64-5717-4562-b3fc-2c963f66afa6",
        "offering_type": components.OfferingType.PRE_IPO_COMPANY,
    })

    assert res.indication_of_interest is not None

    # Handle response
    print(res.indication_of_interest)

```

### Parameters

| Parameter                                                                                      | Type                                                                                           | Required                                                                                       | Description                                                                                    | Example                                                                                        |
| ---------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------- |
| `account_id`                                                                                   | *str*                                                                                          | :heavy_check_mark:                                                                             | The account id.                                                                                | 01JR8YQT40WAQT8S95ZQGS1QN0                                                                     |
| `indication_of_interest_create`                                                                | [components.IndicationOfInterestCreate](../../models/components/indicationofinterestcreate.md) | :heavy_check_mark:                                                                             | N/A                                                                                            |                                                                                                |
| `retries`                                                                                      | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)                               | :heavy_minus_sign:                                                                             | Configuration to override the default retry behavior of the client.                            |                                                                                                |

### Response

**[operations.IndicationOfInterestsCreateIndicationOfInterestResponse](../../models/operations/indicationofinterestscreateindicationofinterestresponse.md)**

### Errors

| Error Type         | Status Code        | Content Type       |
| ------------------ | ------------------ | ------------------ |
| errors.Status      | 400, 401, 403, 409 | application/json   |
| errors.Status      | 500                | application/json   |
| errors.SDKError    | 4XX, 5XX           | \*/\*              |

## list_indication_of_interests

Lists Indication of Interests.

### Example Usage

<!-- UsageSnippet language="python" operationID="IndicationOfInterests_ListIndicationOfInterests" method="get" path="/trading/v1/accounts/{account_id}/indicationOfInterests" -->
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

    res = sdk.indication_of_interests.list_indication_of_interests(account_id="01JR8YQT40WAQT8S95ZQGS1QN0", page_size=50, page_token="eyJzaXplIjoxMCwib2Zmc2V0IjoxMDAsInBhcmVudElkIjoicGFyZW50SWQifQ==")

    assert res.list_indication_of_interests_response is not None

    # Handle response
    print(res.list_indication_of_interests_response)

```

### Parameters

| Parameter                                                                                                                                                                                                                                                            | Type                                                                                                                                                                                                                                                                 | Required                                                                                                                                                                                                                                                             | Description                                                                                                                                                                                                                                                          | Example                                                                                                                                                                                                                                                              |
| -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `account_id`                                                                                                                                                                                                                                                         | *str*                                                                                                                                                                                                                                                                | :heavy_check_mark:                                                                                                                                                                                                                                                   | The account id.                                                                                                                                                                                                                                                      | 01JR8YQT40WAQT8S95ZQGS1QN0                                                                                                                                                                                                                                           |
| `page_size`                                                                                                                                                                                                                                                          | *Optional[int]*                                                                                                                                                                                                                                                      | :heavy_minus_sign:                                                                                                                                                                                                                                                   | The maximum number of Indication of Interests to return. The service may return fewer than this value. If unspecified, at most 100 Indication of Interests will be returned. The maximum value is 100; values above 100 will be coerced to 100.                      | 50                                                                                                                                                                                                                                                                   |
| `page_token`                                                                                                                                                                                                                                                         | *Optional[str]*                                                                                                                                                                                                                                                      | :heavy_minus_sign:                                                                                                                                                                                                                                                   | A page token, received from a previous `ListIndicationOfInterestsRequest` call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `ListIndicationOfInterestsRequest` must match the call that provided the page token. | eyJzaXplIjoxMCwib2Zmc2V0IjoxMDAsInBhcmVudElkIjoicGFyZW50SWQifQ==                                                                                                                                                                                                     |
| `retries`                                                                                                                                                                                                                                                            | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)                                                                                                                                                                                                     | :heavy_minus_sign:                                                                                                                                                                                                                                                   | Configuration to override the default retry behavior of the client.                                                                                                                                                                                                  |                                                                                                                                                                                                                                                                      |

### Response

**[operations.IndicationOfInterestsListIndicationOfInterestsResponse](../../models/operations/indicationofinterestslistindicationofinterestsresponse.md)**

### Errors

| Error Type       | Status Code      | Content Type     |
| ---------------- | ---------------- | ---------------- |
| errors.Status    | 400, 401, 403    | application/json |
| errors.Status    | 500              | application/json |
| errors.SDKError  | 4XX, 5XX         | \*/\*            |

## get_indication_of_interest

Gets an Indication of Interest.

### Example Usage

<!-- UsageSnippet language="python" operationID="IndicationOfInterests_GetIndicationOfInterest" method="get" path="/trading/v1/accounts/{account_id}/indicationOfInterests/{indicationOfInterest_id}" -->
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

    res = sdk.indication_of_interests.get_indication_of_interest(account_id="01JR8YQT40WAQT8S95ZQGS1QN0", indication_of_interest_id="3fa85f64-5717-4562-b3fc-2c963f66afa6")

    assert res.indication_of_interest is not None

    # Handle response
    print(res.indication_of_interest)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         | Example                                                             |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `account_id`                                                        | *str*                                                               | :heavy_check_mark:                                                  | The account id.                                                     | 01JR8YQT40WAQT8S95ZQGS1QN0                                          |
| `indication_of_interest_id`                                         | *str*                                                               | :heavy_check_mark:                                                  | The indicationOfInterest id.                                        | 3fa85f64-5717-4562-b3fc-2c963f66afa6                                |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |                                                                     |

### Response

**[operations.IndicationOfInterestsGetIndicationOfInterestResponse](../../models/operations/indicationofinterestsgetindicationofinterestresponse.md)**

### Errors

| Error Type         | Status Code        | Content Type       |
| ------------------ | ------------------ | ------------------ |
| errors.Status      | 400, 401, 403, 404 | application/json   |
| errors.Status      | 500                | application/json   |
| errors.SDKError    | 4XX, 5XX           | \*/\*              |

## update_indication_of_interest

Updates an Indication of Interest.

### Example Usage

<!-- UsageSnippet language="python" operationID="IndicationOfInterests_UpdateIndicationOfInterest" method="patch" path="/trading/v1/accounts/{account_id}/indicationOfInterests/{indicationOfInterest_id}" -->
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

    res = sdk.indication_of_interests.update_indication_of_interest(account_id="01JR8YQT40WAQT8S95ZQGS1QN0", indication_of_interest_id="3fa85f64-5717-4562-b3fc-2c963f66afa6", indication_of_interest_update={}, update_mask="[object Object]")

    assert res.indication_of_interest is not None

    # Handle response
    print(res.indication_of_interest)

```

### Parameters

| Parameter                                                                                      | Type                                                                                           | Required                                                                                       | Description                                                                                    | Example                                                                                        |
| ---------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------- |
| `account_id`                                                                                   | *str*                                                                                          | :heavy_check_mark:                                                                             | The account id.                                                                                | 01JR8YQT40WAQT8S95ZQGS1QN0                                                                     |
| `indication_of_interest_id`                                                                    | *str*                                                                                          | :heavy_check_mark:                                                                             | The indicationOfInterest id.                                                                   | 3fa85f64-5717-4562-b3fc-2c963f66afa6                                                           |
| `indication_of_interest_update`                                                                | [components.IndicationOfInterestUpdate](../../models/components/indicationofinterestupdate.md) | :heavy_check_mark:                                                                             | N/A                                                                                            |                                                                                                |
| `update_mask`                                                                                  | *Optional[str]*                                                                                | :heavy_minus_sign:                                                                             | The list of fields to update. The only updatable field is `amount`.                            | {<br/>"update_mask": "amount"<br/>}                                                            |
| `retries`                                                                                      | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)                               | :heavy_minus_sign:                                                                             | Configuration to override the default retry behavior of the client.                            |                                                                                                |

### Response

**[operations.IndicationOfInterestsUpdateIndicationOfInterestResponse](../../models/operations/indicationofinterestsupdateindicationofinterestresponse.md)**

### Errors

| Error Type         | Status Code        | Content Type       |
| ------------------ | ------------------ | ------------------ |
| errors.Status      | 400, 401, 403, 404 | application/json   |
| errors.Status      | 500                | application/json   |
| errors.SDKError    | 4XX, 5XX           | \*/\*              |

## delete_indication_of_interest

Deletes an Indication of Interest.

### Example Usage

<!-- UsageSnippet language="python" operationID="IndicationOfInterests_DeleteIndicationOfInterest" method="delete" path="/trading/v1/accounts/{account_id}/indicationOfInterests/{indicationOfInterest_id}" -->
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

    res = sdk.indication_of_interests.delete_indication_of_interest(account_id="01JR8YQT40WAQT8S95ZQGS1QN0", indication_of_interest_id="3fa85f64-5717-4562-b3fc-2c963f66afa6")

    assert res is not None

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         | Example                                                             |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `account_id`                                                        | *str*                                                               | :heavy_check_mark:                                                  | The account id.                                                     | 01JR8YQT40WAQT8S95ZQGS1QN0                                          |
| `indication_of_interest_id`                                         | *str*                                                               | :heavy_check_mark:                                                  | The indicationOfInterest id.                                        | 3fa85f64-5717-4562-b3fc-2c963f66afa6                                |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |                                                                     |

### Response

**[operations.IndicationOfInterestsDeleteIndicationOfInterestResponse](../../models/operations/indicationofinterestsdeleteindicationofinterestresponse.md)**

### Errors

| Error Type         | Status Code        | Content Type       |
| ------------------ | ------------------ | ------------------ |
| errors.Status      | 400, 401, 403, 404 | application/json   |
| errors.Status      | 500                | application/json   |
| errors.SDKError    | 4XX, 5XX           | \*/\*              |