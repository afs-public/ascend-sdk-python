# HoldingsGroupManagement
(*holdings_group_management*)

## Overview

### Available Operations

* [create_holdings_group](#create_holdings_group) - Create Holdings Group
* [list_holdings_groups](#list_holdings_groups) - List Holdings Groups
* [get_holdings_group](#get_holdings_group) - Get Holdings Group
* [enroll_holdings_group](#enroll_holdings_group) - Enroll Holdings Group
* [list_entitlements](#list_entitlements) - List Holdings Group Entitlements
* [list_restrictions](#list_restrictions) - List Holdings Group Restrictions
* [create_restriction](#create_restriction) - Create Holdings Group Restriction
* [end_restriction](#end_restriction) - End Holdings Group Restriction
* [close_holdings_group](#close_holdings_group) - Close Holdings Group
* [list_available_enrollments](#list_available_enrollments) - List Available Enrollments (by Holdings Group)
* [list_enrollments](#list_enrollments) - List Holdings Group Enrollments
* [deactivate_enrollment](#deactivate_enrollment) - Deactivate Enrollment (Holdings Group)

## create_holdings_group

Creates a Holdings Group.

### Example Usage

<!-- UsageSnippet language="python" operationID="Accounts_CreateHoldingsGroup" method="post" path="/accounts/v1/holdingsGroups" -->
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

    res = sdk.holdings_group_management.create_holdings_group(request={
        "holdings_group": {
            "account_group_id": "01ARZ3NDEKTSV4RRFFQ69G5FAV",
        },
        "legal_entity_id": "42567868-9373-4872-9d24-2e33f6c19b75",
        "parent_account_id": "01HXYZ1234567890ABCDEFGHIJ",
    })

    assert res.holdings_group is not None

    # Handle response
    print(res.holdings_group)

```

### Parameters

| Parameter                                                                                                  | Type                                                                                                       | Required                                                                                                   | Description                                                                                                |
| ---------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------- |
| `request`                                                                                                  | [components.CreateHoldingsGroupRequestCreate](../../models/components/createholdingsgrouprequestcreate.md) | :heavy_check_mark:                                                                                         | The request object to use for the request.                                                                 |
| `retries`                                                                                                  | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)                                           | :heavy_minus_sign:                                                                                         | Configuration to override the default retry behavior of the client.                                        |

### Response

**[operations.AccountsCreateHoldingsGroupResponse](../../models/operations/accountscreateholdingsgroupresponse.md)**

### Errors

| Error Type       | Status Code      | Content Type     |
| ---------------- | ---------------- | ---------------- |
| errors.Status    | 400, 403         | application/json |
| errors.Status    | 500, 503         | application/json |
| errors.SDKError  | 4XX, 5XX         | \*/\*            |

## list_holdings_groups

Lists Holdings Groups with pagination and filtering.

### Example Usage

<!-- UsageSnippet language="python" operationID="Accounts_ListHoldingsGroups" method="get" path="/accounts/v1/holdingsGroups" -->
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

    res = sdk.holdings_group_management.list_holdings_groups(page_size=25, page_token="AbTYnwAkMjIyZDNjYTAtZmVjZS00N2Q5LTgyMDctNzI3MDdkMjFiZj3h", filter_="correspondent_id == \"01HPMZZM6RKMVZA1JQ63RQKJRP\"")

    assert res.list_holdings_groups_response is not None

    # Handle response
    print(res.list_holdings_groups_response)

```

### Parameters

| Parameter                                                                                                                                                                                                                                                                                                                                                                                                                                      | Type                                                                                                                                                                                                                                                                                                                                                                                                                                           | Required                                                                                                                                                                                                                                                                                                                                                                                                                                       | Description                                                                                                                                                                                                                                                                                                                                                                                                                                    | Example                                                                                                                                                                                                                                                                                                                                                                                                                                        |
| ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `page_size`                                                                                                                                                                                                                                                                                                                                                                                                                                    | *Optional[int]*                                                                                                                                                                                                                                                                                                                                                                                                                                | :heavy_minus_sign:                                                                                                                                                                                                                                                                                                                                                                                                                             | The maximum number of holdings groups to return. The service may return fewer than this value. The maximum value is 100; values above 100 will be coerced to 100.                                                                                                                                                                                                                                                                              | 25                                                                                                                                                                                                                                                                                                                                                                                                                                             |
| `page_token`                                                                                                                                                                                                                                                                                                                                                                                                                                   | *Optional[str]*                                                                                                                                                                                                                                                                                                                                                                                                                                | :heavy_minus_sign:                                                                                                                                                                                                                                                                                                                                                                                                                             | A page token, received from a previous `ListHoldingsGroups` call. Provide this to retrieve the subsequent page.                                                                                                                                                                                                                                                                                                                                | AbTYnwAkMjIyZDNjYTAtZmVjZS00N2Q5LTgyMDctNzI3MDdkMjFiZj3h                                                                                                                                                                                                                                                                                                                                                                                       |
| `filter_`                                                                                                                                                                                                                                                                                                                                                                                                                                      | *Optional[str]*                                                                                                                                                                                                                                                                                                                                                                                                                                | :heavy_minus_sign:                                                                                                                                                                                                                                                                                                                                                                                                                             | A CEL string to filter results; See the [CEL Search](https://developer.apexclearing.com/apex-fintech-solutions/docs/cel-search) page in Guides for more information. Filter options include:<br/> `holdings_group_id`<br/> `holdings_group_number`<br/> `correspondent_id`<br/> `account_group_id`<br/> `state`<br/> `title`<br/> `reserve_class`<br/> `funding_type`<br/> `enrollments.type`<br/> `enrollments.state`<br/> `create_time` with format of timestamp("2026-04-20T12:00:00Z") | correspondent_id == "01HPMZZM6RKMVZA1JQ63RQKJRP"                                                                                                                                                                                                                                                                                                                                                                                               |
| `retries`                                                                                                                                                                                                                                                                                                                                                                                                                                      | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)                                                                                                                                                                                                                                                                                                                                                                               | :heavy_minus_sign:                                                                                                                                                                                                                                                                                                                                                                                                                             | Configuration to override the default retry behavior of the client.                                                                                                                                                                                                                                                                                                                                                                            |                                                                                                                                                                                                                                                                                                                                                                                                                                                |

### Response

**[operations.AccountsListHoldingsGroupsResponse](../../models/operations/accountslistholdingsgroupsresponse.md)**

### Errors

| Error Type       | Status Code      | Content Type     |
| ---------------- | ---------------- | ---------------- |
| errors.Status    | 400, 403         | application/json |
| errors.Status    | 500, 503         | application/json |
| errors.SDKError  | 4XX, 5XX         | \*/\*            |

## get_holdings_group

Gets a Holdings Group by ID.

### Example Usage

<!-- UsageSnippet language="python" operationID="Accounts_GetHoldingsGroup" method="get" path="/accounts/v1/holdingsGroups/{holdingsGroup_id}" -->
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

    res = sdk.holdings_group_management.get_holdings_group(holdings_group_id="01HXYZ1234567890ABCDEFGHIJ")

    assert res.holdings_group is not None

    # Handle response
    print(res.holdings_group)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         | Example                                                             |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `holdings_group_id`                                                 | *str*                                                               | :heavy_check_mark:                                                  | The holdingsGroup id.                                               | 01HXYZ1234567890ABCDEFGHIJ                                          |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |                                                                     |

### Response

**[operations.AccountsGetHoldingsGroupResponse](../../models/operations/accountsgetholdingsgroupresponse.md)**

### Errors

| Error Type       | Status Code      | Content Type     |
| ---------------- | ---------------- | ---------------- |
| errors.Status    | 400, 403, 404    | application/json |
| errors.Status    | 500, 503         | application/json |
| errors.SDKError  | 4XX, 5XX         | \*/\*            |

## enroll_holdings_group

Adds an Enrollment to a Holdings Group.

### Example Usage

<!-- UsageSnippet language="python" operationID="Accounts_EnrollHoldingsGroup" method="post" path="/accounts/v1/holdingsGroups/{holdingsGroup_id}:enroll" -->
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

    res = sdk.holdings_group_management.enroll_holdings_group(holdings_group_id="01HXYZ1234567890ABCDEFGHIJ", enroll_holdings_group_request_create=components.EnrollHoldingsGroupRequestCreate(
        enrollment=components.EnrollmentCreate(
            type=components.EnrollmentCreateType.REGISTRATION_INDIVIDUAL,
        ),
        name="holdingsGroups/01HXYZ1234567890ABCDEFGHIJ",
    ))

    assert res.enroll_holdings_group_response is not None

    # Handle response
    print(res.enroll_holdings_group_response)

```

### Parameters

| Parameter                                                                                                  | Type                                                                                                       | Required                                                                                                   | Description                                                                                                | Example                                                                                                    |
| ---------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------- |
| `holdings_group_id`                                                                                        | *str*                                                                                                      | :heavy_check_mark:                                                                                         | The holdingsGroup id.                                                                                      | 01HXYZ1234567890ABCDEFGHIJ                                                                                 |
| `enroll_holdings_group_request_create`                                                                     | [components.EnrollHoldingsGroupRequestCreate](../../models/components/enrollholdingsgrouprequestcreate.md) | :heavy_check_mark:                                                                                         | N/A                                                                                                        |                                                                                                            |
| `retries`                                                                                                  | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)                                           | :heavy_minus_sign:                                                                                         | Configuration to override the default retry behavior of the client.                                        |                                                                                                            |

### Response

**[operations.AccountsEnrollHoldingsGroupResponse](../../models/operations/accountsenrollholdingsgroupresponse.md)**

### Errors

| Error Type       | Status Code      | Content Type     |
| ---------------- | ---------------- | ---------------- |
| errors.Status    | 400, 403, 404    | application/json |
| errors.Status    | 500, 503         | application/json |
| errors.SDKError  | 4XX, 5XX         | \*/\*            |

## list_entitlements

Gets a list of Entitlements for an Account.

### Example Usage

<!-- UsageSnippet language="python" operationID="Accounts_ListEntitlements_1" method="get" path="/accounts/v1/holdingsGroups/{holdingsGroup_id}/entitlements" -->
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

    res = sdk.holdings_group_management.list_entitlements(holdings_group_id="01HC3MAQ4DR9QN1V8MJ4CN1HMK", page_size=5, page_token="4ZHd3wAaMD1IQ0ZKS2BKV0FSRVdLW4VLWkY1R1B3MU4")

    assert res.list_entitlements_response is not None

    # Handle response
    print(res.list_entitlements_response)

```

### Parameters

| Parameter                                                                                                                                                                                                                              | Type                                                                                                                                                                                                                                   | Required                                                                                                                                                                                                                               | Description                                                                                                                                                                                                                            | Example                                                                                                                                                                                                                                |
| -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `holdings_group_id`                                                                                                                                                                                                                    | *str*                                                                                                                                                                                                                                  | :heavy_check_mark:                                                                                                                                                                                                                     | The holdingsGroup id.                                                                                                                                                                                                                  | 01HC3MAQ4DR9QN1V8MJ4CN1HMK                                                                                                                                                                                                             |
| `page_size`                                                                                                                                                                                                                            | *Optional[int]*                                                                                                                                                                                                                        | :heavy_minus_sign:                                                                                                                                                                                                                     | The maximum number of entitlements to return.                                                                                                                                                                                          | 5                                                                                                                                                                                                                                      |
| `page_token`                                                                                                                                                                                                                           | *Optional[str]*                                                                                                                                                                                                                        | :heavy_minus_sign:                                                                                                                                                                                                                     | A page token, received from a previous `ListEntitlements` call. Provide this to retrieve the subsequent page.<br/><br/> When paginating, all other parameters provided to `ListEntitlements` must match the call that provided the page token. | 4ZHd3wAaMD1IQ0ZKS2BKV0FSRVdLW4VLWkY1R1B3MU4                                                                                                                                                                                            |
| `retries`                                                                                                                                                                                                                              | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)                                                                                                                                                                       | :heavy_minus_sign:                                                                                                                                                                                                                     | Configuration to override the default retry behavior of the client.                                                                                                                                                                    |                                                                                                                                                                                                                                        |

### Response

**[operations.AccountsListEntitlements1Response](../../models/operations/accountslistentitlements1response.md)**

### Errors

| Error Type       | Status Code      | Content Type     |
| ---------------- | ---------------- | ---------------- |
| errors.Status    | 400, 403, 404    | application/json |
| errors.Status    | 500, 503         | application/json |
| errors.SDKError  | 4XX, 5XX         | \*/\*            |

## list_restrictions

Gets a list of Restrictions on an Account, including both active and historical restrictions.

### Example Usage

<!-- UsageSnippet language="python" operationID="Accounts_ListRestrictions_1" method="get" path="/accounts/v1/holdingsGroups/{holdingsGroup_id}/restrictions" -->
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

    res = sdk.holdings_group_management.list_restrictions(request={
        "holdings_group_id": "01HC3MAQ4DR9QN1V8MJ4CN1HMK",
        "page_size": 50,
        "page_token": "4ZHd3wAaMD1IQ0ZKS2BKV0FSRVdLW4VLWkY1R1B3MU4",
        "order_by": "create_time desc",
        "filter_": "active == true",
    })

    assert res.list_restrictions_response is not None

    # Handle response
    print(res.list_restrictions_response)

```

### Parameters

| Parameter                                                                                                  | Type                                                                                                       | Required                                                                                                   | Description                                                                                                |
| ---------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------- |
| `request`                                                                                                  | [operations.AccountsListRestrictions1Request](../../models/operations/accountslistrestrictions1request.md) | :heavy_check_mark:                                                                                         | The request object to use for the request.                                                                 |
| `retries`                                                                                                  | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)                                           | :heavy_minus_sign:                                                                                         | Configuration to override the default retry behavior of the client.                                        |

### Response

**[operations.AccountsListRestrictions1Response](../../models/operations/accountslistrestrictions1response.md)**

### Errors

| Error Type       | Status Code      | Content Type     |
| ---------------- | ---------------- | ---------------- |
| errors.Status    | 400, 403, 404    | application/json |
| errors.Status    | 500, 503         | application/json |
| errors.SDKError  | 4XX, 5XX         | \*/\*            |

## create_restriction

Applies a Restriction to an account that suspends one or more Entitlements.

### Example Usage

<!-- UsageSnippet language="python" operationID="Accounts_CreateRestriction_1" method="post" path="/accounts/v1/holdingsGroups/{holdingsGroup_id}/restrictions" -->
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

    res = sdk.holdings_group_management.create_restriction(holdings_group_id="01HC3MAQ4DR9QN1V8MJ4CN1HMK", restriction_create={
        "create_reason": "Some reason for creating",
        "restriction_code": "MARGIN_CALL_VIOLATION_REG_T",
    })

    assert res.restriction is not None

    # Handle response
    print(res.restriction)

```

### Parameters

| Parameter                                                                    | Type                                                                         | Required                                                                     | Description                                                                  | Example                                                                      |
| ---------------------------------------------------------------------------- | ---------------------------------------------------------------------------- | ---------------------------------------------------------------------------- | ---------------------------------------------------------------------------- | ---------------------------------------------------------------------------- |
| `holdings_group_id`                                                          | *str*                                                                        | :heavy_check_mark:                                                           | The holdingsGroup id.                                                        | 01HC3MAQ4DR9QN1V8MJ4CN1HMK                                                   |
| `restriction_create`                                                         | [components.RestrictionCreate](../../models/components/restrictioncreate.md) | :heavy_check_mark:                                                           | N/A                                                                          |                                                                              |
| `retries`                                                                    | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)             | :heavy_minus_sign:                                                           | Configuration to override the default retry behavior of the client.          |                                                                              |

### Response

**[operations.AccountsCreateRestriction1Response](../../models/operations/accountscreaterestriction1response.md)**

### Errors

| Error Type       | Status Code      | Content Type     |
| ---------------- | ---------------- | ---------------- |
| errors.Status    | 400, 403, 409    | application/json |
| errors.Status    | 500, 503         | application/json |
| errors.SDKError  | 4XX, 5XX         | \*/\*            |

## end_restriction

Ends a Restriction on an Account.

### Example Usage

<!-- UsageSnippet language="python" operationID="Accounts_EndRestriction_1" method="post" path="/accounts/v1/holdingsGroups/{holdingsGroup_id}/restrictions/{restriction_id}:end" -->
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

    res = sdk.holdings_group_management.end_restriction(holdings_group_id="01HC3MAQ4DR9QN1V8MJ4CN1HMK", restriction_id="FRAUD_SUSPENDED_BY_CORRESPONDENT", end_restriction_request_create={
        "reason": "Reason for ending the restriction",
    })

    assert res is not None

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                                                        | Type                                                                                             | Required                                                                                         | Description                                                                                      | Example                                                                                          |
| ------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------ |
| `holdings_group_id`                                                                              | *str*                                                                                            | :heavy_check_mark:                                                                               | The holdingsGroup id.                                                                            | 01HC3MAQ4DR9QN1V8MJ4CN1HMK                                                                       |
| `restriction_id`                                                                                 | *str*                                                                                            | :heavy_check_mark:                                                                               | The restriction id.                                                                              | FRAUD_SUSPENDED_BY_CORRESPONDENT                                                                 |
| `end_restriction_request_create`                                                                 | [components.EndRestrictionRequestCreate](../../models/components/endrestrictionrequestcreate.md) | :heavy_check_mark:                                                                               | N/A                                                                                              |                                                                                                  |
| `retries`                                                                                        | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)                                 | :heavy_minus_sign:                                                                               | Configuration to override the default retry behavior of the client.                              |                                                                                                  |

### Response

**[operations.AccountsEndRestriction1Response](../../models/operations/accountsendrestriction1response.md)**

### Errors

| Error Type       | Status Code      | Content Type     |
| ---------------- | ---------------- | ---------------- |
| errors.Status    | 400, 403, 404    | application/json |
| errors.Status    | 500, 503         | application/json |
| errors.SDKError  | 4XX, 5XX         | \*/\*            |

## close_holdings_group

Closes a Holdings Group.

### Example Usage

<!-- UsageSnippet language="python" operationID="Accounts_CloseHoldingsGroup" method="post" path="/accounts/v1/holdingsGroups/{holdingsGroup_id}:close" -->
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

    res = sdk.holdings_group_management.close_holdings_group(holdings_group_id="01HXYZ1234567890ABCDEFGHIJ", close_holdings_group_request_create={
        "name": "holdingsGroups/01HXYZ1234567890ABCDEFGHIJ",
    })

    assert res.holdings_group is not None

    # Handle response
    print(res.holdings_group)

```

### Parameters

| Parameter                                                                                                | Type                                                                                                     | Required                                                                                                 | Description                                                                                              | Example                                                                                                  |
| -------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------- |
| `holdings_group_id`                                                                                      | *str*                                                                                                    | :heavy_check_mark:                                                                                       | The holdingsGroup id.                                                                                    | 01HXYZ1234567890ABCDEFGHIJ                                                                               |
| `close_holdings_group_request_create`                                                                    | [components.CloseHoldingsGroupRequestCreate](../../models/components/closeholdingsgrouprequestcreate.md) | :heavy_check_mark:                                                                                       | N/A                                                                                                      |                                                                                                          |
| `retries`                                                                                                | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)                                         | :heavy_minus_sign:                                                                                       | Configuration to override the default retry behavior of the client.                                      |                                                                                                          |

### Response

**[operations.AccountsCloseHoldingsGroupResponse](../../models/operations/accountscloseholdingsgroupresponse.md)**

### Errors

| Error Type         | Status Code        | Content Type       |
| ------------------ | ------------------ | ------------------ |
| errors.Status      | 400, 403, 404, 409 | application/json   |
| errors.Status      | 500, 503           | application/json   |
| errors.SDKError    | 4XX, 5XX           | \*/\*              |

## list_available_enrollments

Get a list of Enrollments available for an Account.

### Example Usage

<!-- UsageSnippet language="python" operationID="Accounts_ListAvailableEnrollments_2" method="get" path="/accounts/v1/holdingsGroups/{holdingsGroup_id}/availableEnrollments" -->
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

    res = sdk.holdings_group_management.list_available_enrollments(holdings_group_id="01HC3MAQ4DR9QN1V8MJ4CN1HMK", page_size=25, page_token="AbTYnwAkMjIyZDNjYTAtZmVjZS00N2Q5LTgyMDctNzI3MDdkMjFiZj3h", filter_="enrollment_type == \"REGISTRATION_INDIVIDUAL\"")

    assert res.list_available_enrollments_response is not None

    # Handle response
    print(res.list_available_enrollments_response)

```

### Parameters

| Parameter                                                                                                                                                                                                                                              | Type                                                                                                                                                                                                                                                   | Required                                                                                                                                                                                                                                               | Description                                                                                                                                                                                                                                            | Example                                                                                                                                                                                                                                                |
| ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `holdings_group_id`                                                                                                                                                                                                                                    | *str*                                                                                                                                                                                                                                                  | :heavy_check_mark:                                                                                                                                                                                                                                     | The holdingsGroup id.                                                                                                                                                                                                                                  | 01HC3MAQ4DR9QN1V8MJ4CN1HMK                                                                                                                                                                                                                             |
| `page_size`                                                                                                                                                                                                                                            | *Optional[int]*                                                                                                                                                                                                                                        | :heavy_minus_sign:                                                                                                                                                                                                                                     | The maximum number of available enrollments to return. The service may return fewer than this value. The maximum value is 100; values above 100 will be coerced to 100.                                                                                | 25                                                                                                                                                                                                                                                     |
| `page_token`                                                                                                                                                                                                                                           | *Optional[str]*                                                                                                                                                                                                                                        | :heavy_minus_sign:                                                                                                                                                                                                                                     | A page token, received from a previous `ListAvailableEnrollments` call. Provide this to retrieve the subsequent page.<br/><br/> When paginating, all other parameters provided to `ListAvailableEnrollments` must match the call that provided the page token. | AbTYnwAkMjIyZDNjYTAtZmVjZS00N2Q5LTgyMDctNzI3MDdkMjFiZj3h                                                                                                                                                                                               |
| `filter_`                                                                                                                                                                                                                                              | *Optional[str]*                                                                                                                                                                                                                                        | :heavy_minus_sign:                                                                                                                                                                                                                                     | A CEL string to filter results; See the [CEL Search](https://developer.apexclearing.com/apex-fintech-solutions/docs/cel-search) page in Guides for more information; Filter options include:<br/> `enrollment_type`                                    | enrollment_type == "REGISTRATION_INDIVIDUAL"                                                                                                                                                                                                           |
| `retries`                                                                                                                                                                                                                                              | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)                                                                                                                                                                                       | :heavy_minus_sign:                                                                                                                                                                                                                                     | Configuration to override the default retry behavior of the client.                                                                                                                                                                                    |                                                                                                                                                                                                                                                        |

### Response

**[operations.AccountsListAvailableEnrollments2Response](../../models/operations/accountslistavailableenrollments2response.md)**

### Errors

| Error Type       | Status Code      | Content Type     |
| ---------------- | ---------------- | ---------------- |
| errors.Status    | 400, 403, 404    | application/json |
| errors.Status    | 500, 503         | application/json |
| errors.SDKError  | 4XX, 5XX         | \*/\*            |

## list_enrollments

Gets a list of Enrollments for an Account.

### Example Usage

<!-- UsageSnippet language="python" operationID="Accounts_ListEnrollments_1" method="get" path="/accounts/v1/holdingsGroups/{holdingsGroup_id}/enrollments" -->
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

    res = sdk.holdings_group_management.list_enrollments(holdings_group_id="01HC3MAQ4DR9QN1V8MJ4CN1HMK", page_size=5, page_token="4ZHd3wAaMD1IQ0ZKS2BKV0FSRVdLW4VLWkY1R1B3MU4")

    assert res.list_enrollments_response is not None

    # Handle response
    print(res.list_enrollments_response)

```

### Parameters

| Parameter                                                                                                                                                                                                                            | Type                                                                                                                                                                                                                                 | Required                                                                                                                                                                                                                             | Description                                                                                                                                                                                                                          | Example                                                                                                                                                                                                                              |
| ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `holdings_group_id`                                                                                                                                                                                                                  | *str*                                                                                                                                                                                                                                | :heavy_check_mark:                                                                                                                                                                                                                   | The holdingsGroup id.                                                                                                                                                                                                                | 01HC3MAQ4DR9QN1V8MJ4CN1HMK                                                                                                                                                                                                           |
| `page_size`                                                                                                                                                                                                                          | *Optional[int]*                                                                                                                                                                                                                      | :heavy_minus_sign:                                                                                                                                                                                                                   | The maximum number of enrollments to return.                                                                                                                                                                                         | 5                                                                                                                                                                                                                                    |
| `page_token`                                                                                                                                                                                                                         | *Optional[str]*                                                                                                                                                                                                                      | :heavy_minus_sign:                                                                                                                                                                                                                   | A page token, received from a previous `ListEnrollments` call. Provide this to retrieve the subsequent page.<br/><br/> When paginating, all other parameters provided to `ListEnrollments` must match the call that provided the page token. | 4ZHd3wAaMD1IQ0ZKS2BKV0FSRVdLW4VLWkY1R1B3MU4                                                                                                                                                                                          |
| `retries`                                                                                                                                                                                                                            | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)                                                                                                                                                                     | :heavy_minus_sign:                                                                                                                                                                                                                   | Configuration to override the default retry behavior of the client.                                                                                                                                                                  |                                                                                                                                                                                                                                      |

### Response

**[operations.AccountsListEnrollments1Response](../../models/operations/accountslistenrollments1response.md)**

### Errors

| Error Type       | Status Code      | Content Type     |
| ---------------- | ---------------- | ---------------- |
| errors.Status    | 400, 403, 404    | application/json |
| errors.Status    | 500, 503         | application/json |
| errors.SDKError  | 4XX, 5XX         | \*/\*            |

## deactivate_enrollment

Deactivates an Account Enrollment.

### Example Usage

<!-- UsageSnippet language="python" operationID="Accounts_DeactivateEnrollment_1" method="post" path="/accounts/v1/holdingsGroups/{holdingsGroup_id}/enrollments:deactivate" -->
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

    res = sdk.holdings_group_management.deactivate_enrollment(holdings_group_id="01HC3MAQ4DR9QN1V8MJ4CN1HMK", deactivate_enrollment_request_create={})

    assert res.enrollment is not None

    # Handle response
    print(res.enrollment)

```

### Parameters

| Parameter                                                                                                    | Type                                                                                                         | Required                                                                                                     | Description                                                                                                  | Example                                                                                                      |
| ------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------ |
| `holdings_group_id`                                                                                          | *str*                                                                                                        | :heavy_check_mark:                                                                                           | The holdingsGroup id.                                                                                        | 01HC3MAQ4DR9QN1V8MJ4CN1HMK                                                                                   |
| `deactivate_enrollment_request_create`                                                                       | [components.DeactivateEnrollmentRequestCreate](../../models/components/deactivateenrollmentrequestcreate.md) | :heavy_check_mark:                                                                                           | N/A                                                                                                          |                                                                                                              |
| `retries`                                                                                                    | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)                                             | :heavy_minus_sign:                                                                                           | Configuration to override the default retry behavior of the client.                                          |                                                                                                              |

### Response

**[operations.AccountsDeactivateEnrollment1Response](../../models/operations/accountsdeactivateenrollment1response.md)**

### Errors

| Error Type       | Status Code      | Content Type     |
| ---------------- | ---------------- | ---------------- |
| errors.Status    | 400, 403, 404    | application/json |
| errors.Status    | 500, 503         | application/json |
| errors.SDKError  | 4XX, 5XX         | \*/\*            |