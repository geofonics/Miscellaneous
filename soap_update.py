import requests
import datetime
import xml.etree.ElementTree as ET
# Salesforce login credentials
USERNAME = "qricart@usa312demo.org"
PASSWORD = "@Salesforce1"
SECURITY_TOKEN = "iDMLiWq61U2yPiaEQewTmfSCb"
LOGIN_URL = "https://login.salesforce.com/services/Soap/u/60.0"
# Login SOAP request
login_soap_body = f"""<?xml version="1.0" encoding="utf-8" ?>
<env:Envelope xmlns:xsd="http://www.w3.org/2001/XMLSchema"
              xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
              xmlns:env="http://schemas.xmlsoap.org/soap/envelope/">
  <env:Body>
    <n1:login xmlns:n1="urn:partner.soap.sforce.com">
      <n1:username>{USERNAME}</n1:username>
      <n1:password>{PASSWORD}{SECURITY_TOKEN}</n1:password>
    </n1:login>
  </env:Body>
</env:Envelope>"""
headers = {
    "Content-Type": "text/xml; charset=UTF-8",
    "SOAPAction": "login"
}
# Step 1: Login
response = requests.post(LOGIN_URL, data=login_soap_body, headers=headers)
if response.status_code != 200:
    raise Exception(f"Login failed: {response.text}")
tree = ET.fromstring(response.text)
session_id = tree.find(".//{urn:partner.soap.sforce.com}sessionId").text
server_url = tree.find(".//{urn:partner.soap.sforce.com}serverUrl").text
print(":white_check_mark: Logged in successfully")
# Step 2: Prepare Update
account_id = "001PU00000uFnoCYAS"
timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
new_name = f"test {timestamp}"
update_soap_body = f"""<?xml version="1.0" encoding="utf-8" ?>
<env:Envelope xmlns:xsd="http://www.w3.org/2001/XMLSchema"
              xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
              xmlns:env="http://schemas.xmlsoap.org/soap/envelope/">
  <env:Header>
    <n1:SessionHeader xmlns:n1="urn:partner.soap.sforce.com">
      <n1:sessionId>{session_id}</n1:sessionId>
    </n1:SessionHeader>
  </env:Header>
  <env:Body>
    <n1:update xmlns:n1="urn:partner.soap.sforce.com">
      <n1:sObjects xsi:type="sf:Account" xmlns:sf="urn:sobject.partner.soap.sforce.com">
        <sf:Id>{account_id}</sf:Id>
        <sf:Name>{new_name}</sf:Name>
      </n1:sObjects>
    </n1:update>
  </env:Body>
</env:Envelope>"""
headers_update = {
    "Content-Type": "text/xml; charset=UTF-8",
    "SOAPAction": "update"
}
# Step 3: Send Update
update_response = requests.post(server_url, data=update_soap_body, headers=headers_update)
# Log based on status code
timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
if update_response.status_code == 200:
    log_file = "success_logs.txt"
    with open(log_file, "a") as file:
        file.write(f"Timestamp: {timestamp}\n")
        file.write(f"Status Code: {update_response.status_code}\n")
        file.write(f"Response Headers: {update_response.headers}\n\n")
    print(":white_check_mark: Update executed successfully.")
    print(f":floppy_disk: Logged to {log_file}")
else:
    log_file = "fail_logs.txt"
    with open(log_file, "a") as file:
        file.write(f"Timestamp: {timestamp}\n")
        file.write(f"Status Code: {update_response.status_code}\n")
        file.write(f"Request Headers: {update_response.request.headers}\n\n")
    raise Exception(f"Update failed with status code {update_response.status_code}: {update_response.text}")
print(update_response.text)