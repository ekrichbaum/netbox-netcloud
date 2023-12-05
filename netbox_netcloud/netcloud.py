import requests
import json
from types import SimpleNamespace as Namespace
from dcim.models import Device
from dcim.models import Site

# Get the next url, at completion return None
def next_url(resp):
    if resp['meta']['next']:
        url = resp['meta']['next']
    else:
        url = None
    return url

def get_netclouddata(account: str, api_id: str, api_key: str):
    """Fetches data from netcloud."""
    retval = type('netcloud', (), {})()
    url = 'https://www.cradlepointecm.com/api/v2/accounts/?name__in=%s' % account
    headers = {
        'X-CP-API-ID': 'f347d486',
        'X-CP-API-KEY': 'b2862f176b4b5246b1872a2c89ce230e',
        'X-ECM-API-ID': api_id,
        'X-ECM-API-KEY': api_key,
        'Content-Type': 'application/json' 
    }

    # Get account(s)
    device_account_list = ""
    account_ids = set()
    while url:
        req = requests.get(url, headers=headers)
        resp = req.json()
        # Check for Valid response object (or errors value)
        if hasattr(resp, 'errors'):
            retval.error = resp.errors[0]
            device_account_list = []
        else:
            for account in resp['data']:
                account_ids.add(str(account['id']))
            # Get URL for next set of resources
            url = next_url(resp)
            device_account_list = ','.join(account_ids)

    url = 'https://www.cradlepointecm.com/api/v2/routers/?limit=500&account__in=%s' % device_account_list
    # Get routers from list of accounts
    t=""
    while url:
        req = requests.get(url, headers=headers)
        routers_resp = req.json()
        # Get URL for next set of resources
        url = routers_resp['meta']['next']
        if not t:
            data = json.loads(req.text, object_hook=lambda d: Namespace(**d))
            realdata = data.data
            t = req.text
            # the first round
        else:
            datatwo = json.loads(req.text, object_hook=lambda d: Namespace(**d))
            for e in datatwo.data:
                realdata.append(e)

    retval.error = ""
    # Check for Valid response object (or errors value)
    if hasattr(resp, 'errors'):
        retval.error = resp.errors[0]
        retval.devices=[]
    else:
        for device in realdata:
            #
            # copy some fields to more netboxy fields
            device.serial = device.serial_number
            device.device_type = device.full_product_name
            # this will make tables, etc. more standard later
            #
            try:
                d = Device.objects.get(serial=device.serial_number)
                device.devicematch="Device exists"
                device.deviceurl=d.get_absolute_url()
            except Device.DoesNotExist:
                device.devicematch="No matching serial"
                device.deviceurl=""
            except Device.MultipleObjectsReturned:
                device.devicematch="Duplicate netbox serials"
                device.deviceurl=""
        retval.devices = data.data

    return retval
