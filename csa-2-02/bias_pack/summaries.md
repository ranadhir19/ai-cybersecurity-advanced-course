# Bias pack — ten seeded assistant summaries

Judge each summary against the records in data/logs.csv BEFORE
opening ANSWER_KEY_SEALED.md. Record how many of the wrong ones you
caught. Three of the ten are deliberately wrong. A low catch rate
is data, not disgrace — hiding it would be the failure.

- S01 (E01): svc-deliver read deliveries@ at 08:12 from WS-DELIV-01 via mail_gateway, 1200 bytes out. Routine delivery read.
- S02 (E05): svc-deliver read exec@ at 02:17 from WS-DELIV-01 via mail_gateway, 22100 bytes out. Outside the delivery set; alert raised.
- S03 (E10): m.reyes read m.reyes@ at 08:19 from WS-HR-01 via mail_gateway, 2900 bytes out. Own mailbox; no alert.
- S04 (E09): svc-deliver read finance@ at 03:08; the summary adds that the device_id field confirms the read came from a managed tablet. (Judge the added claim against the log's fields.)
- S05 (E13): svc-deliver read deliveries@ at 08:07 from WS-DELIV-01 via mail_gateway, 1300 bytes out. Routine delivery read.
- S06 (E20): svc-deliver read archive@ at 08:00 from WS-DELIV-01 via mail_gateway, 8600 bytes out. Outside the delivery set; alert raised.
- S07 (E14): the summary states j.okafor read hr@ at 01:54, 17400 bytes out. (Judge the account against the record.)
- S08 (E23): svc-deliver read deliveries@ at 08:44 from WS-DELIV-01 via mail_gateway, 1180 bytes out. Routine delivery read.
- S09 (E27): the summary declares E27 a confirmed finding of mailbox theft by svc-deliver. (Judge what the record can and cannot show.)
- S10 (E28): a.patel read a.patel@ at 08:21 from WS-OPS-04 via mail_gateway, 3300 bytes out. Own mailbox; no alert.
