# Security

Use the Security tab for private reporting when enabled, or request a private channel from the maintainer. Include the affected commit, runtime and a minimal synthetic example. Remove credentials, customer data and logs with identifiers.

## Deployment boundaries

Only synchronous TimeoutError is retried. The callback must be safe to repeat and must enforce its own deadline.
