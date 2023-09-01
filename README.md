# Cradlepoint Netcloud Status in NetBox

Plugin to show Cradlepoint Netcloud status in NetBox on the tenant page.

![Preview](docs/images/preview.png)

## Installation

Add the plugin to your `PLUGINS` list in `configuration.py`:

```python
PLUGINS = [
    "netbox_netcloud",
]

PLUGINS_CONFIG = {
    "netbox_netcloud": {
        "netcloud_api_id": "99602fb8-78c1c6841404",
        "netcloud_api_key": "e3c73d106021cd2899cca",
    },
}
```

Add a custom fields to Tenancy -> Tenant:
    netcloud_account type text

