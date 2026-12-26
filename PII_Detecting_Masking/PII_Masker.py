from PII_Detecting_Masking.PII_Analyser import detect_pii

#function to mask the PII
def mask_document(document, token_manager):
    #detecting PII
    detected_entities = detect_pii(document)
    masked_document = document
    # It replace from right to left to preserve text positions
    for entity in sorted(detected_entities,key=lambda x: x["start"],reverse=True):
        entity_type = entity["entity_type"]
        original_value = entity["value"]
        #gets tokens
        token = token_manager.get_token(entity_type,original_value)
        start = entity["start"]
        end = entity["end"]
        masked_document = (masked_document[:start]+ token+ masked_document[end:])
    return masked_document, detected_entities
