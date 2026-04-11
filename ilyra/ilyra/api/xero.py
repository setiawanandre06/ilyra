import frappe


@frappe.whitelist(allow_guest=True)
def oauth_callback():
    return