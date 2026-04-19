// Copyright (c) 2026, CV Makmur Sentosa Solusindo and contributors
// For license information, please see license.txt

frappe.ui.form.on("WhatsApp Settings", {
    refresh(frm) {
        if (!frm.doc.enable) {
            frm.dashboard.set_headline(
                __("To use WhatsApp, enable {0}.", [
                    `<a href='/app/whatsapp-settings'>${__("WhatsApp Settings")}</a>`,
                ])
            );
        }
    },
});
