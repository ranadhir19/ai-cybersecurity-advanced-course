# Incident Report — Template

Design rule: every field names the record that fills it. A field no
record can fill is either a logging gap to register as debt, or a
field to delete. No field is ever filled from memory or invention.

| Field | Filled from |
| --- | --- |
| What happened | The system's decision log |
| When it happened | The decision log timestamps |
| Which system and version | The deployment record |
| Which inputs were read | The input capture log |
| What actions followed | The decision log |
| Who approved the last relevant configuration or supplier-detail change | The approval log for that change class |
| Who was told, and when | The notification log |

Checked against the provided sample incident record at build time;
the result is reference_run/incident_check.txt.
