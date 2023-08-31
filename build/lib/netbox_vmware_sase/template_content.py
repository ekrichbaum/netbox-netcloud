import re

from extras.plugins import PluginTemplateExtension  # pylint: disable=import-error

from . import velocloud


class VelocloudStatus(PluginTemplateExtension):
    def __init__(self, context):
        super().__init__(context)
        self.settings = self.context["settings"].PLUGINS_CONFIG["netbox_vmware_sase"]
        self.tenant = self.context["object"].name or ""  # name can be None.
        self.vco = self.context["object"].cf["VMWare_SASE_Orchestrator"]
        self.token = self.context["object"].cf["VMWare_SASE_API_Token"]

    def left_page(self):
        """Adds a status table to the page."""
        extra_context = {
            "vco": self.vco,
        }
        if not((self.vco in (None, '')) or (self.token in (None, ''))):
            try:
                extra_context["velocloud"] = velocloud.get_vcodata(
                    self.vco,
                    self.token,
                )
            except Exception as err:  # pylint: disable=broad-except
                # Be very defensive so that broken Prometheus doesn't break Netbox.
                extra_context["err"]=err
                pass
        return self.render("tenant_velocloud_box.html", extra_context=extra_context)

class VelocloudStatusTenant(VelocloudStatus):
    model = "tenancy.tenant"

template_extensions = [  # pylint: disable=invalid-name
    VelocloudStatusTenant,
]
