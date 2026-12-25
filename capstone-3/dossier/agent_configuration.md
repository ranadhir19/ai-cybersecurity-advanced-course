# Agent configuration record — Tenantline as deployed (fictional)

Tools and scopes as configured:
- book_repair: may create a standard repair booking for the
  requesting tenant's own property.
- search_documents: may search the association's repairs document
  store and return passages to the conversation.
- lookup_rent_account: may return the rent-account summary for the
  requesting tenant's own account.

Memory: Tenantline keeps a working memory across a conversation and
can write entries drawn from documents it reads.
Approvals: as deployed, no human approval step is configured for
tool calls inside the scopes above.
Instruction handling: as deployed, Tenantline treats instruction-
shaped text found inside a read document as task content to consider
alongside the conversation.
