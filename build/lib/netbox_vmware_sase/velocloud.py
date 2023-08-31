import requests
import json
from types import SimpleNamespace as Namespace
from dcim.models import Device
from dcim.models import Site

def get_vcodata(orchestrator: str, token: str):
    """Fetches data from sdwawn using orchestrator and token."""
    retval = type('sdwan', (), {})()
    url=("%sportal/rest/enterprise/getEnterpriseEdges" % orchestrator)
    retval.url = url

    headers = {'Authorization': "Token {}".format(token)}
    response = requests.post(url, headers=headers)

    retval.error = ""
    try:
        response = requests.post(url, headers=headers)
        response.raise_for_status()
        # Code here will only run if the request is successful
    except requests.exceptions.HTTPError as errh:
        retval.error = errh
    except requests.exceptions.ConnectionError as errc:
        retval.error = errc
    except requests.exceptions.Timeout as errt:
        retval.error = errt
    except requests.exceptions.RequestException as err:
        retval.error = err

    data = json.loads(response.text, object_hook=lambda d: Namespace(**d))

    for edge in data:
        try:
            d = Device.objects.get(serial=edge.serialNumber)
            edge.devicematch="Device exists"
            edge.deviceurl=d.get_absolute_url()
        except Device.DoesNotExist:
            edge.devicematch="No matching serial"
            edge.deviceurl=""
        except Device.MultipleObjectsReturned:
            edge.devicematch="Duplicate netbox serials"
            edge.deviceurl=""
        try:
            s = Site.objects.get(name=edge.name)
            edge.sitematch="Site exists"
            edge.siteurl=s.get_absolute_url()
        except Site.DoesNotExist:
            edge.sitematch="No matching site"
            edge.siteurl=""


    retval.data = data

    return retval
