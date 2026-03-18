Certainly! Below is the code for the Frappe application based on the provided DocType schema for "Report".

### 1. Python Controller (`report.py`)

```python
# report.py
from frappe.model.document import Document

class Report(Document):
    def before_save(self):
        # Ensure report_name is not empty
        if not self.report_name:
            frappe.throw(_("Report Name is required"))

    def validate(self):
        # Validate report_type selection
        valid_report_types = ["Summary", "Detailed", "Graphical"]
        if self.report_type not in valid_report_types:
            frappe.throw(_("Invalid Report Type. Choose from: {0}").format(", ".join(valid_report_types)))
```

### 2. Client Script (`report.js`)

```javascript
// report.js
frappe.ui.form.on('Report', {
    refresh: function(frm) {
        // Add custom button to generate report
        frm.add_custom_button(__('Generate Report'), function() {
            frappe.msgprint(__('Report generation is not implemented yet.'));
        });
    },
    report_type: function(frm) {
        // Custom logic when report_type is changed
        if (frm.doc.report_type === 'Graphical') {
            frappe.msgprint(__('Graphical reports require additional configuration.'));
        }
    }
});
```

### 3. Server Script (if requested)

If you need a server script for additional server-side logic, please specify the requirements, and I can generate that for you.

### Additional Notes

- **Permissions**: Since no specific permissions are defined, ensure that you configure them in the Frappe Desk UI as needed.
- **Hooks**: If you need to trigger specific actions on events like `on_update`, `on_submit`, etc., you can define them in the `hooks.py` file of your app.

This code provides a basic structure for the "Report" DocType, including validation and client-side interactions. Adjust the logic as per your application's requirements.