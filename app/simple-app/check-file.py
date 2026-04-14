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

    entries = ledger_client.list_ledger_entries()
    for entry in entries:
        try:
            contents = json.loads(entry["contents"])
            
        except json.JSONDecodeError:
            continue
        
        if contents.get("fileName") == file_name:
            print("File found in the ledger!")
            ledger_hash = contents.get("fileHash")
            if contents.get("fileHash") == file_hash:
                print("File hash matches!")
                print(f"Transaction ID: {entry['transactionId']}")
                print(f"Collection ID: {entry['collectionId']}")
                break
            else:
                print(f"Transaction ID: {entry['transactionId']}")
                print(f"Collection ID: {entry['collectionId']}")
                print("File hash does not match!")

            return

    if ledger_hash is None:
        print("File not found in the ledger.")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Check if a file's hash is recorded in the Confidential Ledger.")
    parser.add_argument("file_path", help="Path to the file to check")
    args = parser.parse_args()

    main(args.file_path)