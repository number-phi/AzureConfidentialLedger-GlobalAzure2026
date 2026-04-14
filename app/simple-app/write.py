
#pip install azure-identity azure-confidentialledger azure-confidentialledger-certificate
from azure.identity import DefaultAzureCredential
from azure.confidentialledger import ConfidentialLedgerClient
from azure.confidentialledger.certificate import ConfidentialLedgerCertificateClient
import json

# Replace with your ledger URI
LEDGER_NAME = "confidential-ledger-demo"
LEDGER_URI = f"https://{LEDGER_NAME}.confidential-ledger.azure.com"
IDENTITY_URL = "https://identity.confidential-ledger.core.azure.com"

credential = DefaultAzureCredential()

# Fetch the ledger certificate
identity_client = ConfidentialLedgerCertificateClient()
network_identity = identity_client.get_ledger_identity(ledger_id=LEDGER_NAME)

ledger_tls_cert_file_name = "networkcert.pem"
with open(ledger_tls_cert_file_name, "w") as cert_file:
    cert_file.write(network_identity['ledgerTlsCertificate'])

client = ConfidentialLedgerClient(LEDGER_URI, credential=credential, ledger_certificate_path=ledger_tls_cert_file_name)

# Sample entry data (could be any text/JSON)
entry_content = {
    "contents": json.dumps({
        "action": "VIEW_PATIENT_RECORD",
        "user": "doctor.acula@contoso.com",
        "patientId": "P23456",
        "timestamp": "2026-02-09T10:15:30Z"
    })
}

# Write an entry to the ledger
entry = client.create_ledger_entry(entry_content)

print("Entry written!")
print(f"Transaction ID: {entry['transactionId']}")
print(f"Collection ID: {entry['collectionId']}")

