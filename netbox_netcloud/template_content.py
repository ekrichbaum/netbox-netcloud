import re

from netbox.plugins import PluginTemplateExtension  # pylint: disable=import-error
from . import netcloud

class NetcloudStatus(PluginTemplateExtension):
    def __init__(self, context):
        super().__init__(context)
        self.settings = self.context["settings"].PLUGINS_CONFIG["netbox_netcloud"]
        self.tenant = self.context["object"].name or ""  # name can be None.
        self.netcloud_account = self.context["object"].cf["netcloud_account"]
        self.netcloud_api_id = self.settings["netcloud_api_id"]
        self.netcloud_api_key = self.settings["netcloud_api_key"]
    def left_page(self):
        """Adds a status table to the page."""
        extra_context = {
        }
        if not((self.netcloud_api_id in (None, '')) or (self.netcloud_api_key in (None, '')) or (self.netcloud_account in (None, ''))):
            try:
                extra_context["netcloud"] = netcloud.get_netclouddata(
                    self.netcloud_account,
                    self.netcloud_api_id,
                    self.netcloud_api_key,
                )
            except Exception as err:  # pylint: disable=broad-except
                # Be very defensive so that broken Prometheus doesn't break Netbox.
                extra_context["err"]=err
                pass
        return self.render("tenant_netcloud_box.html", extra_context=extra_context)

class NetcloudStatusTenant(NetcloudStatus):
    models = ("tenancy.tenant", )

template_extensions = [  # pylint: disable=invalid-name
    NetcloudStatusTenant,
]
