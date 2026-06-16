\
orders = ["ORD001", "ORD002", "ORD003", "ORD002", "ORD004", "ORD001"]
print("""
Convert list to set
Print unique order IDs
""")

print(f"unique orders:{set(orders)}")

source_events = [
    {"event_id": "E001", "order_id": "O1001", "status": "CREATED"},
    {"event_id": "E002", "order_id": "O1002", "status": "CREATED"},
    {"event_id": "E003", "order_id": "O1003", "status": "PAID"},
    {"event_id": "E002", "order_id": "O1002", "status": "CREATED"},  # duplicate event_id
    {"event_id": "E004", "order_id": "O1004", "status": "FAILED"},
    {"event_id": "E005", "order_id": "O1005", "status": "PAID"},
    {"event_id": "E006", "order_id": "O1006", "status": "CREATED"},
    {"event_id": "E003", "order_id": "O1003", "status": "PAID"},     # duplicate event_id
]

target_loaded_event_ids = {"E001", "E002", "E004"}

print("""
1. Find duplicate event_ids in source_events
2. Find unique source event_ids
3. Find events missing in target
4. Find extra events in target, if any
5. Find only PAID order_ids from source_events
6. Print summary counts
""")

duplicate_event_ids =set()
unique_source_event_ids =set()
paid_order_ids = set()
for i in source_events:
	if i["event_id"] in unique_source_event_ids:
		duplicate_event_ids.add(i["event_id"])
	if i["status"]=="PAID":
		paid_order_ids.add(i["order_id"])
	unique_source_event_ids.add(i["event_id"])
missing_in_target = unique_source_event_ids - target_loaded_event_ids
extra_in_target = target_loaded_event_ids-unique_source_event_ids
print(f"""
Duplicate event IDs: {duplicate_event_ids}
Unique source event IDs: {unique_source_event_ids}
Missing in target: {missing_in_target}
Extra in target: {extra_in_target}
Paid order IDs: {paid_order_ids}
""")
print(f"""
Summary:
source_records = {len(source_events)}
unique_source_events = {len(unique_source_event_ids)}
duplicate_events =  {len(duplicate_event_ids)}
target_loaded_events =  {len(target_loaded_event_ids)}
missing_in_target =  {len(missing_in_target)}
extra_in_target =  {len(extra_in_target)}
""")

