Certainly! Below is the code for the Frappe application based on the provided DocType schema for "Task" in the "Task Management" module.

### 1. Python Controller (`task.py`)

```python
# task_management/task_management/doctype/task/task.py

from frappe.model.document import Document
import frappe
from frappe import _

class Task(Document):
    def validate(self):
        self.validate_status()
        self.validate_due_date()

    def validate_status(self):
        valid_statuses = ['Open', 'In Progress', 'Completed', 'Cancelled']
        if self.status not in valid_statuses:
            frappe.throw(_("Status must be one of {0}").format(", ".join(valid_statuses)))

    def validate_due_date(self):
        if self.due_date and self.due_date < frappe.utils.nowdate():
            frappe.throw(_("Due Date cannot be in the past."))

    def on_update(self):
        self.notify_assigned_user()

    def notify_assigned_user(self):
        if self.assigned_to:
            user = frappe.get_doc("User", self.assigned_to)
            if user.enabled:
                frappe.sendmail(
                    recipients=[user.email],
                    subject=_("New Task Assigned: {0}").format(self.task_name),
                    message=_("You have been assigned a new task: {0}").format(self.task_name)
                )
```

### 2. Client Script (`task.js`)

```javascript
// task_management/task_management/doctype/task/task.js

frappe.ui.form.on('Task', {
    refresh: function(frm) {
        if (!frm.doc.__islocal && frm.doc.status !== 'Completed') {
            frm.add_custom_button(__('Mark as Completed'), function() {
                frm.set_value('status', 'Completed');
                frm.save();
            });
        }
    },
    due_date: function(frm) {
        if (frm.doc.due_date && frm.doc.due_date < frappe.datetime.get_today()) {
            frappe.msgprint(__('Due Date cannot be in the past.'));
            frm.set_value('due_date', null);
        }
    }
});
```

### 3. Server Script (Optional)

If you need a server script for additional functionality, such as scheduled tasks or custom API endpoints, please specify the requirements, and I can assist further.

### Explanation

- **Python Controller**: The `Task` class extends `Document` and includes validation for the `status` and `due_date` fields. It also includes a method to notify the assigned user via email when a task is updated.
  
- **Client Script**: The client script adds a custom button to mark the task as completed and validates the `due_date` to ensure it is not set in the past.

These scripts follow Frappe's best practices and conventions, ensuring a robust and maintainable application.