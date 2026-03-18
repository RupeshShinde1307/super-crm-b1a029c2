Certainly! Below is the code for the Frappe application based on the provided DocType schema for "Lead" in the "Lead Management" module.

### 1. Python Controller (`lead.py`)

```python
# lead_management/lead_management/doctype/lead/lead.py

from frappe.model.document import Document

class Lead(Document):
    def before_save(self):
        self.validate_lead_name()

    def validate_lead_name(self):
        if not self.lead_name:
            frappe.throw(_("Lead Name is required"))

    def on_update(self):
        frappe.msgprint(_("Lead {0} has been updated").format(self.name))
```

### 2. Client Script (`lead.js`)

```javascript
// lead_management/lead_management/doctype/lead/lead.js

frappe.ui.form.on('Lead', {
    refresh: function(frm) {
        if (!frm.doc.__islocal) {
            frm.add_custom_button(__('Create Opportunity'), function() {
                frappe.new_doc('Opportunity', {
                    lead: frm.doc.name,
                    lead_name: frm.doc.lead_name,
                    contact_details: frm.doc.contact_details
                });
            }, __('Create'));
        }
    },
    stage: function(frm) {
        if (frm.doc.stage === 'Closed') {
            frappe.msgprint(__('This lead is closed.'));
        }
    }
});
```

### 3. Server Script (Optional)

If you need a server script for specific server-side logic, you can create one. Here's an example of a server script that runs on document update:

```python
# Server Script: lead_update_script

# Script Type: Document Event
# Reference Doctype: Lead
# Event: Before Save

if doc.stage == 'Closed':
    frappe.msgprint(_("Lead {0} is closed.").format(doc.name))
```

### Explanation

- **Python Controller (`lead.py`)**: This file contains the server-side logic for the Lead DocType. It includes a validation to ensure the lead name is provided and a message when the lead is updated.
  
- **Client Script (`lead.js`)**: This script adds a custom button to create an Opportunity from a Lead and displays a message when the stage is set to 'Closed'.

- **Server Script**: This optional script can be used to execute server-side logic when certain events occur, such as before saving the document.

Make sure to place these files in the appropriate directories within your Frappe app structure. Adjust the logic as needed to fit your specific requirements.