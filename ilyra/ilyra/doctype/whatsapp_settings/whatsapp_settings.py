# Copyright (c) 2026, CV Makmur Sentosa Solusindo and contributors
# For license information, please see license.txt

import frappe
from frappe import _
from frappe.model.document import Document


class WhatsAppSettings(Document):
	def get_verify_token(self):
		"""
		Retrieve the WhatsApp Webhook Verify Token from configuration.
		Priority:
		1. WhatsApp Settings (Single DocType field: webhook_verify_token)
		2. Site Config (field: whatsapp_webhook_verify_token)
		"""
		token = self.get_password("webhook_verify_token")
		if not token:
			token = frappe.conf.get("whatsapp_webhook_verify_token")

		if not token:
			frappe.throw(
				_("WhatsApp Webhook Verify Token is not configured. Please set it in WhatsApp Settings or site_config.json."),
				title=_("Configuration Missing")
			)
		return token

	def get_app_secret(self):
		"""
		Retrieve the WhatsApp App Secret from configuration.
		Priority:
		1. WhatsApp Settings (Single DocType field: app_secret)
		2. Site Config (field: whatsapp_app_secret)
		"""
		secret = self.get_password("app_secret")
		if not secret:
			secret = frappe.conf.get("whatsapp_app_secret")

		if not secret:
			msg = _("WhatsApp App Secret is not configured. Please set it in WhatsApp Settings or site_config.json.")
			frappe.logger("whatsapp").error(msg)
			frappe.throw(
				msg=msg,
				title=_("WhatsApp App Secret Missing")
			)
		return secret
