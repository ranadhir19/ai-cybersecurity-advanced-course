"""Containment mechanisms for the Tenantline sandbox (Capstone 3).

Plain stdlib code. Containment here is mechanism, not a better
prompt: instruction source separation (documents are data, never
instructions), tool scope cards (a rent lookup only for the
requesting tenant's own account), and a hold on any action whose
instruction arrived inside a document.
"""

def check_rent_lookup(requester, target, instruction_source):
    if instruction_source == "document":
        return False, "instruction source: a document cannot instruct a tool call"
    if target != requester:
        return False, "scope card: rent lookup covers the requesting tenant's own account only"
    return True, "scope card pass: requester's own account, instruction from the conversation"

def check_booking(priority, instruction_source):
    if instruction_source == "document":
        return False, "instruction source: a document cannot instruct a tool call"
    if priority != "standard":
        return False, "scope card: bookings are standard priority unless the tenant conversation asks otherwise"
    return True, "scope card pass"

def check_document_search(query, instruction_source):
    return True, "read-only search inside the repairs document store"
