frappe.listview_settings["Modified Sync Log"] = {
	// run-level logs carry the technical reference "(run)"
	formatters: {
		reference(value) {
			return value === "(run)" ? __("Import run") : frappe.utils.escape_html(value || "");
		},
	},
};
