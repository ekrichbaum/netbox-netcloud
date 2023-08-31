try:
    from extras.plugins import PluginConfig
except ImportError:
    # Dummy so install of wheel works without Netbox.
    class PluginConfig:
        pass

from .version import VERSION

class NetboxVelocloudConfig(PluginConfig):
    """
    This class defines attributes for the NetBox Velocloud plugin.
    """

    # Plugin package name
    name = "netbox_vmware_sase"

    # Human-friendly name and description
    verbose_name = "VMWare SASE"
    description = "Plugin to show VMWare SASE information in Netbox"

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
    base_url = "velocloud"

    # Caching config
    caching_config = {}


config = NetboxVelocloudConfig  # pylint: disable=invalid-name
