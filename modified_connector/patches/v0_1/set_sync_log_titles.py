import frappe


def execute():
	"""Give existing Sync Log rows the readable title that new rows get on insert."""
	from modified_connector.modified_connector.doctype.modified_sync_log.modified_sync_log import log_title

	frappe.reload_doc("modified_connector", "doctype", "modified_sync_log")
	for row in frappe.get_all(
		"Modified Sync Log", filters={"title": ["is", "not set"]}, fields=["name", "operation", "reference"]
	):
		frappe.db.set_value(
			"Modified Sync Log",
			row.name,
			"title",
			log_title(row.operation, row.reference),
			update_modified=False,
		)
