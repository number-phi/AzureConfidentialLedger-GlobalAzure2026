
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


# Assume we kept the transaction ID from the write step
txn_id = "REPLACE_WITH_TRANSACTION_ID_FROM_WRITE_STEP"

# Read the entry back from the ledger
read_result = client.get_ledger_entry(txn_id)

print("Retrieved entry:")
entry = read_result["entry"]
print(f"Transaction ID: {entry['transactionId']}")
print(f"Collection ID: {entry['collectionId']}")
print("Contents:")
print(json.loads(entry["contents"]))