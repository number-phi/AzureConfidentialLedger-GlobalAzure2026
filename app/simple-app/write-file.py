import json
import hashlib
import os
import argparse

from azure.identity import DefaultAzureCredential
from azure.confidentialledger import ConfidentialLedgerClient
from azure.confidentialledger.certificate import ConfidentialLedgerCertificateClient

# Replace with your ledger URI
LEDGER_NAME = "confidential-ledger-demo"
LEDGER_URI = f"https://{LEDGER_NAME}.confidential-ledger.azure.com"
IDENTITY_URL = "https://identity.confidential-ledger.core.azure.com"

credential = DefaultAzureCredential()

identity_client = ConfidentialLedgerCertificateClient(IDENTITY_URL)
network_identity = identity_client.get_ledger_identity(ledger_id=LEDGER_NAME)

ledger_tls_cert_file_name = "networkcert.pem"
with open(ledger_tls_cert_file_name, "w") as cert_file:
    cert_file.write(network_identity['ledgerTlsCertificate'])

ledger_client = ConfidentialLedgerClient(LEDGER_URI, credential=credential, ledger_certificate_path=ledger_tls_cert_file_name)

def compute_sha256(file_path):
    sha256_hash = hashlib.sha256()
    with open(file_path, "rb") as f:
        for byte_block in iter(lambda: f.read(4096), b""):
            sha256_hash.update(byte_block)
    return sha256_hash.hexdigest()

def main(file_path):
    if not os.path.isfile(file_path):
        print(f"File {file_path} does not exist.")
        return

    file_hash = compute_sha256(file_path)
    file_name = os.path.basename(file_path)

    print(f"Computed SHA-256 hash for {file_name}: {file_hash}")

    create_entry_poller = ledger_client.begin_create_ledger_entry({
        "contents": json.dumps({
            "fileName": file_name,
            "fileHash": file_hash
        })
    })

    create_entry_result = create_entry_poller.result()

    get_receipt_poller = ledger_client.begin_get_receipt(create_entry_result["transactionId"])
    get_receipt_result = get_receipt_poller.result()

    with open("receipt.json", "w") as receipt_file:
        receipt_file.write(json.dumps(get_receipt_result, sort_keys=True, indent=4))

    print("Entry written!")
    print(f"Transaction ID: {create_entry_result['transactionId']}")
    print(f"Collection ID: {create_entry_result['collectionId']}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Write a file hash to Azure Confidential Ledger")
    parser.add_argument("file_path", help="Path to the file to be hashed and written to the ledger")
    args = parser.parse_args()

    main(args.file_path)