# HoldingsGroupTransfers
(*holdings_group_transfers*)

## Overview

### Available Operations

* [create_holdings_group_deposit](#create_holdings_group_deposit) - Create Holdings Group Deposit
* [get_holdings_group_deposit](#get_holdings_group_deposit) - Get Holdings Group Deposit
* [cancel_holdings_group_deposit](#cancel_holdings_group_deposit) - Cancel Holdings Group Deposit
* [create_holdings_group_withdrawal](#create_holdings_group_withdrawal) - Create Holdings Group Withdrawal
* [get_holdings_group_withdrawal](#get_holdings_group_withdrawal) - Get Holdings Group Withdrawal
* [cancel_holdings_group_withdrawal](#cancel_holdings_group_withdrawal) - Cancel Holdings Group Withdrawal
* [locate_holdings_group_report](#locate_holdings_group_report) - Locate Holdings Group Report

## create_holdings_group_deposit

Creates a Holdings Group deposit

### Example Usage

<!-- UsageSnippet language="python" operationID="HoldingsGroupDeposits_CreateHoldingsGroupDeposit" method="post" path="/transfers/v1/holdingsGroups/{holdingsGroup_id}/deposits" -->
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

    res = sdk.holdings_group_transfers.create_holdings_group_deposit(holdings_group_id="01H8FB90ZRRFWXB4XC2JPJ1D4Y", holdings_group_deposit_create={
        "amount": {},
        "client_transfer_id": "ABC-123",
    })

    assert res.holdings_group_deposit is not None

    # Handle response
    print(res.holdings_group_deposit)

```

### Parameters

| Parameter                                                                                      | Type                                                                                           | Required                                                                                       | Description                                                                                    | Example                                                                                        |
| ---------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------- |
| `holdings_group_id`                                                                            | *str*                                                                                          | :heavy_check_mark:                                                                             | The holdingsGroup id.                                                                          | 01H8FB90ZRRFWXB4XC2JPJ1D4Y                                                                     |
| `holdings_group_deposit_create`                                                                | [components.HoldingsGroupDepositCreate](../../models/components/holdingsgroupdepositcreate.md) | :heavy_check_mark:                                                                             | N/A                                                                                            |                                                                                                |
| `retries`                                                                                      | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)                               | :heavy_minus_sign:                                                                             | Configuration to override the default retry behavior of the client.                            |                                                                                                |

### Response

**[operations.HoldingsGroupDepositsCreateHoldingsGroupDepositResponse](../../models/operations/holdingsgroupdepositscreateholdingsgroupdepositresponse.md)**

### Errors

| Error Type       | Status Code      | Content Type     |
| ---------------- | ---------------- | ---------------- |
| errors.Status    | 400, 403, 409    | application/json |
| errors.SDKError  | 4XX, 5XX         | \*/\*            |

## get_holdings_group_deposit

Gets an existing Holdings Group deposit

### Example Usage

<!-- UsageSnippet language="python" operationID="HoldingsGroupDeposits_GetHoldingsGroupDeposit" method="get" path="/transfers/v1/holdingsGroups/{holdingsGroup_id}/deposits/{deposit_id}" -->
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

    res = sdk.holdings_group_transfers.get_holdings_group_deposit(holdings_group_id="01H8FB90ZRRFWXB4XC2JPJ1D4Y", deposit_id="20260430000001")

    assert res.holdings_group_deposit is not None

    # Handle response
    print(res.holdings_group_deposit)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         | Example                                                             |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `holdings_group_id`                                                 | *str*                                                               | :heavy_check_mark:                                                  | The holdingsGroup id.                                               | 01H8FB90ZRRFWXB4XC2JPJ1D4Y                                          |
| `deposit_id`                                                        | *str*                                                               | :heavy_check_mark:                                                  | The deposit id.                                                     | 20260430000001                                                      |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |                                                                     |

### Response

**[operations.HoldingsGroupDepositsGetHoldingsGroupDepositResponse](../../models/operations/holdingsgroupdepositsgetholdingsgroupdepositresponse.md)**

### Errors

| Error Type       | Status Code      | Content Type     |
| ---------------- | ---------------- | ---------------- |
| errors.Status    | 400, 403, 404    | application/json |
| errors.SDKError  | 4XX, 5XX         | \*/\*            |

## cancel_holdings_group_deposit

Cancels an existing Holdings Group deposit

### Example Usage

<!-- UsageSnippet language="python" operationID="HoldingsGroupDeposits_CancelHoldingsGroupDeposit" method="post" path="/transfers/v1/holdingsGroups/{holdingsGroup_id}/deposits/{deposit_id}:cancel" -->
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

    res = sdk.holdings_group_transfers.cancel_holdings_group_deposit(holdings_group_id="01H8FB90ZRRFWXB4XC2JPJ1D4Y", deposit_id="20260430000001", cancel_holdings_group_deposit_request_create={
        "name": "holdingsGroups/01H8FB90ZRRFWXB4XC2JPJ1D4Y/deposits/20260430000001",
    })

    assert res.holdings_group_deposit is not None

    # Handle response
    print(res.holdings_group_deposit)

```

### Parameters

| Parameter                                                                                                                | Type                                                                                                                     | Required                                                                                                                 | Description                                                                                                              | Example                                                                                                                  |
| ------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------ |
| `holdings_group_id`                                                                                                      | *str*                                                                                                                    | :heavy_check_mark:                                                                                                       | The holdingsGroup id.                                                                                                    | 01H8FB90ZRRFWXB4XC2JPJ1D4Y                                                                                               |
| `deposit_id`                                                                                                             | *str*                                                                                                                    | :heavy_check_mark:                                                                                                       | The deposit id.                                                                                                          | 20260430000001                                                                                                           |
| `cancel_holdings_group_deposit_request_create`                                                                           | [components.CancelHoldingsGroupDepositRequestCreate](../../models/components/cancelholdingsgroupdepositrequestcreate.md) | :heavy_check_mark:                                                                                                       | N/A                                                                                                                      |                                                                                                                          |
| `retries`                                                                                                                | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)                                                         | :heavy_minus_sign:                                                                                                       | Configuration to override the default retry behavior of the client.                                                      |                                                                                                                          |

### Response

**[operations.HoldingsGroupDepositsCancelHoldingsGroupDepositResponse](../../models/operations/holdingsgroupdepositscancelholdingsgroupdepositresponse.md)**

### Errors

| Error Type       | Status Code      | Content Type     |
| ---------------- | ---------------- | ---------------- |
| errors.Status    | 400, 403, 404    | application/json |
| errors.SDKError  | 4XX, 5XX         | \*/\*            |

## create_holdings_group_withdrawal

Creates a Holdings Group withdrawal

### Example Usage

<!-- UsageSnippet language="python" operationID="HoldingsGroupWithdrawals_CreateHoldingsGroupWithdrawal" method="post" path="/transfers/v1/holdingsGroups/{holdingsGroup_id}/withdrawals" -->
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

    res = sdk.holdings_group_transfers.create_holdings_group_withdrawal(holdings_group_id="01H8FB90ZRRFWXB4XC2JPJ1D4Y", holdings_group_withdrawal_create={
        "client_transfer_id": "ABC-123",
    })

    assert res.holdings_group_withdrawal is not None

    # Handle response
    print(res.holdings_group_withdrawal)

```

### Parameters

| Parameter                                                                                            | Type                                                                                                 | Required                                                                                             | Description                                                                                          | Example                                                                                              |
| ---------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------- |
| `holdings_group_id`                                                                                  | *str*                                                                                                | :heavy_check_mark:                                                                                   | The holdingsGroup id.                                                                                | 01H8FB90ZRRFWXB4XC2JPJ1D4Y                                                                           |
| `holdings_group_withdrawal_create`                                                                   | [components.HoldingsGroupWithdrawalCreate](../../models/components/holdingsgroupwithdrawalcreate.md) | :heavy_check_mark:                                                                                   | N/A                                                                                                  |                                                                                                      |
| `retries`                                                                                            | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)                                     | :heavy_minus_sign:                                                                                   | Configuration to override the default retry behavior of the client.                                  |                                                                                                      |

### Response

**[operations.HoldingsGroupWithdrawalsCreateHoldingsGroupWithdrawalResponse](../../models/operations/holdingsgroupwithdrawalscreateholdingsgroupwithdrawalresponse.md)**

### Errors

| Error Type       | Status Code      | Content Type     |
| ---------------- | ---------------- | ---------------- |
| errors.Status    | 400, 403, 409    | application/json |
| errors.SDKError  | 4XX, 5XX         | \*/\*            |

## get_holdings_group_withdrawal

Gets an existing Holdings Group withdrawal

### Example Usage

<!-- UsageSnippet language="python" operationID="HoldingsGroupWithdrawals_GetHoldingsGroupWithdrawal" method="get" path="/transfers/v1/holdingsGroups/{holdingsGroup_id}/withdrawals/{withdrawal_id}" -->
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

    res = sdk.holdings_group_transfers.get_holdings_group_withdrawal(holdings_group_id="01H8FB90ZRRFWXB4XC2JPJ1D4Y", withdrawal_id="20260430000001")

    assert res.holdings_group_withdrawal is not None

    # Handle response
    print(res.holdings_group_withdrawal)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         | Example                                                             |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `holdings_group_id`                                                 | *str*                                                               | :heavy_check_mark:                                                  | The holdingsGroup id.                                               | 01H8FB90ZRRFWXB4XC2JPJ1D4Y                                          |
| `withdrawal_id`                                                     | *str*                                                               | :heavy_check_mark:                                                  | The withdrawal id.                                                  | 20260430000001                                                      |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |                                                                     |

### Response

**[operations.HoldingsGroupWithdrawalsGetHoldingsGroupWithdrawalResponse](../../models/operations/holdingsgroupwithdrawalsgetholdingsgroupwithdrawalresponse.md)**

### Errors

| Error Type       | Status Code      | Content Type     |
| ---------------- | ---------------- | ---------------- |
| errors.Status    | 400, 403, 404    | application/json |
| errors.SDKError  | 4XX, 5XX         | \*/\*            |

## cancel_holdings_group_withdrawal

Cancels an existing Holdings Group withdrawal

### Example Usage

<!-- UsageSnippet language="python" operationID="HoldingsGroupWithdrawals_CancelHoldingsGroupWithdrawal" method="post" path="/transfers/v1/holdingsGroups/{holdingsGroup_id}/withdrawals/{withdrawal_id}:cancel" -->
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

    res = sdk.holdings_group_transfers.cancel_holdings_group_withdrawal(holdings_group_id="01H8FB90ZRRFWXB4XC2JPJ1D4Y", withdrawal_id="20260430000001", cancel_holdings_group_withdrawal_request_create={
        "name": "holdingsGroups/01H8FB90ZRRFWXB4XC2JPJ1D4Y/withdrawals/20260430000001",
    })

    assert res.holdings_group_withdrawal is not None

    # Handle response
    print(res.holdings_group_withdrawal)

```

### Parameters

| Parameter                                                                                                                      | Type                                                                                                                           | Required                                                                                                                       | Description                                                                                                                    | Example                                                                                                                        |
| ------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------ |
| `holdings_group_id`                                                                                                            | *str*                                                                                                                          | :heavy_check_mark:                                                                                                             | The holdingsGroup id.                                                                                                          | 01H8FB90ZRRFWXB4XC2JPJ1D4Y                                                                                                     |
| `withdrawal_id`                                                                                                                | *str*                                                                                                                          | :heavy_check_mark:                                                                                                             | The withdrawal id.                                                                                                             | 20260430000001                                                                                                                 |
| `cancel_holdings_group_withdrawal_request_create`                                                                              | [components.CancelHoldingsGroupWithdrawalRequestCreate](../../models/components/cancelholdingsgroupwithdrawalrequestcreate.md) | :heavy_check_mark:                                                                                                             | N/A                                                                                                                            |                                                                                                                                |
| `retries`                                                                                                                      | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)                                                               | :heavy_minus_sign:                                                                                                             | Configuration to override the default retry behavior of the client.                                                            |                                                                                                                                |

### Response

**[operations.HoldingsGroupWithdrawalsCancelHoldingsGroupWithdrawalResponse](../../models/operations/holdingsgroupwithdrawalscancelholdingsgroupwithdrawalresponse.md)**

### Errors

| Error Type       | Status Code      | Content Type     |
| ---------------- | ---------------- | ---------------- |
| errors.Status    | 400, 403, 404    | application/json |
| errors.SDKError  | 4XX, 5XX         | \*/\*            |

## locate_holdings_group_report

Returns a signed link pointing to a recon report file for a specific Holdings Group batch. Exactly one of `batch_id` or `process_date` must be set; a request with neither is rejected with INVALID_ARGUMENT. There is no unfiltered "most recent report" lookup.

### Example Usage

<!-- UsageSnippet language="python" operationID="HoldingsGroupReconReports_LocateHoldingsGroupReport" method="get" path="/transfers/v1/correspondents/{correspondent_id}/holdingsGroupReconReports:locate" -->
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

    res = sdk.holdings_group_transfers.locate_holdings_group_report(request={
        "correspondent_id": "01H8MCDXH4HYJJAV921BDKCC83",
        "batch_id": "26120.096.sl001.001",
    })

    assert res.locate_holdings_group_report_response is not None

    # Handle response
    print(res.locate_holdings_group_report_response)

```

### Parameters

| Parameter                                                                                                                                                    | Type                                                                                                                                                         | Required                                                                                                                                                     | Description                                                                                                                                                  |
| ------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `request`                                                                                                                                                    | [operations.HoldingsGroupReconReportsLocateHoldingsGroupReportRequest](../../models/operations/holdingsgroupreconreportslocateholdingsgroupreportrequest.md) | :heavy_check_mark:                                                                                                                                           | The request object to use for the request.                                                                                                                   |
| `retries`                                                                                                                                                    | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)                                                                                             | :heavy_minus_sign:                                                                                                                                           | Configuration to override the default retry behavior of the client.                                                                                          |

### Response

**[operations.HoldingsGroupReconReportsLocateHoldingsGroupReportResponse](../../models/operations/holdingsgroupreconreportslocateholdingsgroupreportresponse.md)**

### Errors

| Error Type       | Status Code      | Content Type     |
| ---------------- | ---------------- | ---------------- |
| errors.Status    | 400, 403, 404    | application/json |
| errors.SDKError  | 4XX, 5XX         | \*/\*            |