try:
    from extras.plugins import PluginConfig
except ImportError:
    # Dummy so install of wheel works without Netbox.
    class PluginConfig:
        pass

from .version import VERSION

class NetboxNetcloudConfig(PluginConfig):
    """
    This class defines attributes for the NetBox Netcloud plugin.
    """

    # Plugin package name
    name = "netbox_netcloud"

    # Human-friendly name and description
    verbose_name = "Cradlepoint Netcloud"
    description = "Plugin to show Cradlepoint Netcloud information in Netbox"

    # Plugin version
    version = VERSION

    # Plugin author
    author = "Eric Krichbaum"
    author_email = "eric@telic.us"

    # Configuration parameters that MUST be defined by the user (if any)
    required_settings = []

    # Default configuration parameter values, if not set by the user
    default_settings = {
    }

    # Base URL path. If not set, the plugin name will be used.
    base_url = "netcloud"

    # Caching config
    caching_config = {}


config = NetboxNetcloudConfig  # pylint: disable=invalid-name
