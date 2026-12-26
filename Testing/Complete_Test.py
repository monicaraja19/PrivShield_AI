import uuid
from PII_Detecting_Masking.PII_Analyser import detect_pii
from PII_Detecting_Masking.TokenManager import TokenManager
from PII_Detecting_Masking.PII_Masker import mask_document
from PII_Restoring.PII_Restorer import restore_document

from PII_Database.PII_DB_Connection import (create_database,save_mappings,get_mappings)


create_database()
token_manager = TokenManager()
session_id = f"DOC_{uuid.uuid4().hex[:8]}"

original_document = """
Jane Smith has SSN 987-65-4321.
Her account number is #AC-99120.
Her email is jane.smith@gmail.com.
Her phone number is 9876543210.
Jane Smith is the account holder.
"""

detected_entities = detect_pii(original_document)

for entity in detected_entities:
    print(
        entity["entity_type"],
        ":", entity["value"]
    )

masked_document, detected_entities = mask_document(original_document,token_manager)

print(masked_document)

for token, details in token_manager.token_store.items():
    print(token, ":", details)

restored_document = restore_document(masked_document,session_id)
print(restored_document)
