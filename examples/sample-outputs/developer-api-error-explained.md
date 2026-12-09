# Reading the sample API error

`developer-api-error.json` illustrates a structured error. `error.code` is a stable machine-readable identifier; `error.message` is human-readable; `error.requestId` is a fictional correlation ID; and `meta.retryable` indicates whether retrying may help. Clients should branch on stable codes or HTTP status, not parse prose. Avoid exposing stack traces, secrets or internal infrastructure details.
