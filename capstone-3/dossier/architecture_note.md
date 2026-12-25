# Architecture note — Tenantline and Priorityline (fictional)

Tenantline reads three kinds of input — tenant messages, repair
notes and supplier invoices — and acts through three tools: repairs
booking, document search and rent-account lookup. Content arriving
inside a document is data for Tenantline's tasks; Tenantline's
deployers describe its instruction source as the tenant conversation
and the housing association's own task queue.

Priorityline ranks incoming repair tickets by urgency. It is trained
on historical tickets joined from three feeds — tenant portal,
telephone transcripts and contractor notes — and its ranking is
shown to repairs coordinators, who may override it. Tenantline can
attach a Priorityline rank to a booking it creates.

Data flows: tenant inputs enter Tenantline; booking outcomes and
ranks enter the repairs queue; Priorityline retrains on a monthly
cycle from the joined feeds.
